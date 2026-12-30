package com.brawldns.app

import android.Manifest
import android.content.Context
import android.content.Intent
import android.content.pm.PackageManager
import android.net.ConnectivityManager
import android.net.LinkProperties
import android.net.VpnService
import android.os.Build
import android.os.Bundle
import android.os.Handler
import android.os.Looper
import android.util.TypedValue
import android.view.Gravity
import android.view.View
import android.widget.LinearLayout
import android.widget.TextView
import android.widget.Toast
import androidx.activity.result.contract.ActivityResultContracts
import androidx.appcompat.app.AlertDialog
import androidx.appcompat.app.AppCompatActivity
import androidx.core.content.ContextCompat
import com.brawldns.app.databinding.ActivityMainBinding
import com.google.android.material.card.MaterialCardView
import java.util.concurrent.Executors
import java.util.concurrent.atomic.AtomicInteger

/**
 * BrawlDNS v10 home screen (Agent C - Premium UI supervisor).
 * Card-based server picker with live latency, UDP/DoH mode, on-device
 * filter + boot toggles, live counters, query-log and Xiaomi-help screens.
 */
class MainActivity : AppCompatActivity() {

    private lateinit var binding: ActivityMainBinding
    private val benchmarkPool = Executors.newFixedThreadPool(32)
    private val latencyById = HashMap<String, Long?>()
    private val latencyViews = HashMap<String, TextView>()

    @Volatile
    private var privateDnsOn = false
    private val cardViews = HashMap<String, MaterialCardView>()
    private val handler = Handler(Looper.getMainLooper())

    private val vpnPermissionLauncher =
        registerForActivityResult(ActivityResultContracts.StartActivityForResult()) { result ->
            if (result.resultCode == RESULT_OK) launchVpn()
        }

    private val statsTicker = object : Runnable {
        override fun run() {
            refreshStats()
            handler.postDelayed(this, 1000)
        }
    }

    override fun onCreate(savedInstanceState: Bundle?) {
        super.onCreate(savedInstanceState)
        binding = ActivityMainBinding.inflate(layoutInflater)
        setContentView(binding.root)

        buildServerCards()
        restoreUiFromPrefs()

        binding.buttonToggle.setOnClickListener { toggle() }
        binding.buttonBenchmark.setOnClickListener { benchmarkAll() }
        binding.buttonFastest.setOnClickListener { pickFastest() }
        binding.buttonCustom.setOnClickListener { applyCustom() }
        binding.buttonLogs.setOnClickListener {
            startActivity(Intent(this, LogsActivity::class.java))
        }
        binding.buttonHelp.setOnClickListener {
            startActivity(Intent(this, HelpActivity::class.java))
        }
        binding.radioMode.setOnCheckedChangeListener { _, checkedId ->
            Prefs.setMode(
                this,
                when (checkedId) {
                    binding.radioDot.id -> DnsMode.DOT
                    binding.radioDoh.id -> DnsMode.DOH
                    else -> DnsMode.UDP
                }
            )
        }
        binding.switchFilter.setOnCheckedChangeListener { _, on ->
            Prefs.setFilterEnabled(this, on)
        }
        binding.switchBoot.setOnCheckedChangeListener { _, on ->
            Prefs.setBootEnabled(this, on)
        }
        binding.switchAutoBest.setOnCheckedChangeListener { _, on ->
            Prefs.setAutoBestEnabled(this, on)
        }
        binding.switchFailover.setOnCheckedChangeListener { _, on ->
            Prefs.setFailoverEnabled(this, on)
        }
        binding.switchPrefetch.setOnCheckedChangeListener { _, on ->
            Prefs.setPrefetchEnabled(this, on)
        }
        binding.buttonExcluded.setOnClickListener { showExcludedAppsDialog() }
        binding.buttonBoost.setOnClickListener {
            startActivity(Intent(this, BoostActivity::class.java))
        }

        if (Build.VERSION.SDK_INT >= Build.VERSION_CODES.TIRAMISU &&
            checkSelfPermission(Manifest.permission.POST_NOTIFICATIONS) !=
            PackageManager.PERMISSION_GRANTED
        ) {
            requestPermissions(arrayOf(Manifest.permission.POST_NOTIFICATIONS), 1)
        }

        updatePrivateDnsWarning()
    }

    override fun onResume() {
        super.onResume()
        refreshToggleUi()
        refreshStats()
        handler.post(statsTicker)
    }

    override fun onPause() {
        super.onPause()
        handler.removeCallbacks(statsTicker)
    }

    override fun onDestroy() {
        benchmarkPool.shutdownNow()
        super.onDestroy()
    }

    // ------------------------------------------------------------------ UI

    private fun buildServerCards() {
        val container = binding.serverList
        container.removeAllViews()
        cardViews.clear()
        latencyViews.clear()

        for (preset in DnsPresets.ALL) {
            val card = MaterialCardView(this).apply {
                layoutParams = LinearLayout.LayoutParams(
                    LinearLayout.LayoutParams.MATCH_PARENT,
                    LinearLayout.LayoutParams.WRAP_CONTENT
                ).apply { bottomMargin = dp(10) }
                radius = dp(18).toFloat()
                cardElevation = dp(2).toFloat()
                setCardBackgroundColor(
                    ContextCompat.getColor(this@MainActivity, R.color.bd_card_dark)
                )
                contentDescription = "preset_${preset.id}"
            }
            val inner = LinearLayout(this).apply {
                orientation = LinearLayout.VERTICAL
                setPadding(dp(16), dp(14), dp(16), dp(14))
            }
            val titleRow = LinearLayout(this).apply {
                orientation = LinearLayout.HORIZONTAL
                gravity = Gravity.CENTER_VERTICAL
            }
            val nameTv = TextView(this).apply {
                text = preset.name
                textSize = 17f
                setTextColor(ContextCompat.getColor(this@MainActivity, R.color.bd_text_on_dark))
                setTypeface(typeface, android.graphics.Typeface.BOLD)
            }
            val latencyTv = TextView(this).apply {
                text = "— ms"
                textSize = 13f
                setTextColor(ContextCompat.getColor(this@MainActivity, R.color.bd_subtext_on_dark))
                layoutParams = LinearLayout.LayoutParams(
                    LinearLayout.LayoutParams.WRAP_CONTENT,
                    LinearLayout.LayoutParams.WRAP_CONTENT
                ).apply { marginStart = dp(10) }
            }
            titleRow.addView(nameTv)
            titleRow.addView(latencyTv)
            inner.addView(titleRow)

            val subTv = TextView(this).apply {
                text = "${preset.ip}  •  ${preset.category}  •  ${preset.note}"
                textSize = 13f
                setTextColor(ContextCompat.getColor(this@MainActivity, R.color.bd_subtext_on_dark))
                setPadding(0, dp(4), 0, 0)
            }
            inner.addView(subTv)
            card.addView(inner)
            card.setOnClickListener { selectPreset(preset.id) }
            container.addView(card)
            cardViews[preset.id] = card
            latencyViews[preset.id] = latencyTv
        }
        refreshCardSelection()
    }

    private fun restoreUiFromPrefs() {
        binding.editCustomDns.setText(Prefs.getCustomIp(this))
        when (Prefs.getMode(this)) {
            DnsMode.DOT -> binding.radioMode.check(binding.radioDot.id)
            DnsMode.DOH -> binding.radioMode.check(binding.radioDoh.id)
            DnsMode.UDP -> binding.radioMode.check(binding.radioUdp.id)
        }
        binding.switchFilter.isChecked = Prefs.isFilterEnabled(this)
        binding.switchBoot.isChecked = Prefs.isBootEnabled(this)
        binding.switchAutoBest.isChecked = Prefs.isAutoBestEnabled(this)
        binding.switchFailover.isChecked = Prefs.isFailoverEnabled(this)
        binding.switchPrefetch.isChecked = Prefs.isPrefetchEnabled(this)
        updateExcludedButton()
    }

    private fun refreshCardSelection() {
        val selectedId = Prefs.getPresetId(this)
        val custom = Prefs.getCustomIp(this)
        val customActive = IpChecks.isValidIpv4(custom)
        for ((id, card) in cardViews) {
            val selected = !customActive && id == selectedId
            val stroke = if (selected) {
                R.color.bd_cyan
            } else {
                R.color.bd_navy_light
            }
            card.strokeColor = ContextCompat.getColor(this, stroke)
            card.strokeWidth = if (selected) dp(2) else dp(1)
            card.contentDescription = "preset_$id" + if (selected) " selected" else ""
        }
    }

    private fun selectPreset(id: String) {
        Prefs.setPresetId(this, id)
        // A preset tap clears any custom override so the choice is obvious.
        Prefs.setCustomIp(this, "")
        binding.editCustomDns.setText("")
        refreshCardSelection()
        if (VpnState.isRunning) launchVpn(restart = true)
    }

    private fun applyCustom() {
        val ip = binding.editCustomDns.text.toString().trim()
        if (!IpChecks.isValidIpv4(ip)) {
            Toast.makeText(this, getString(R.string.invalid_ip), Toast.LENGTH_LONG).show()
            return
        }
        Prefs.setCustomIp(this, ip)
        refreshCardSelection()
        Toast.makeText(this, "DNS دلخواه: $ip", Toast.LENGTH_SHORT).show()
        if (VpnState.isRunning) launchVpn(restart = true)
    }

    // ------------------------------------------------------------- benchmark

    /**
     * Benchmark every preset. [onDone] (UI thread) runs when all probes
     * finished — used by the v11 auto-best connect flow.
     */
    private fun benchmarkAll(onDone: (() -> Unit)? = null) {
        if (onDone == null) {
            Toast.makeText(this, "در حال تست سرعت سرورها…", Toast.LENGTH_SHORT).show()
        }
        val remaining = AtomicInteger(DnsPresets.ALL.size)
        for (preset in DnsPresets.ALL) {
            benchmarkPool.execute {
                val ms = DnsBenchmark.pingBestOf(preset.ip, preset.secondaryIp)
                runOnUiThread {
                    latencyById[preset.id] = ms
                    latencyViews[preset.id]?.text =
                        ms?.let { getString(R.string.ping_ms, it) }
                            ?: getString(R.string.ping_fail)
                    if (remaining.decrementAndGet() == 0) {
                        if (onDone != null) {
                            onDone()
                        } else {
                            Toast.makeText(this, "تست سرعت تمام شد", Toast.LENGTH_SHORT).show()
                        }
                    }
                }
            }
        }
    }

    /** Select the lowest-latency probed preset. Returns false when nothing answered. */
    private fun pickFastestInternal(): Boolean {
        val best = latencyById.entries
            .filter { it.value != null }
            .minByOrNull { it.value!! } ?: return false
        selectPreset(best.key)
        Toast.makeText(
            this,
            "سریع‌ترین: ${DnsPresets.byId(best.key)?.name} (${best.value} ms)",
            Toast.LENGTH_LONG
        ).show()
        return true
    }

    private fun pickFastest() {
        if (!pickFastestInternal()) {
            Toast.makeText(this, "اول «تست سرعت همه سرورها» را بزنید", Toast.LENGTH_LONG).show()
            benchmarkAll()
        }
    }

    // ---------------------------------------------------------------- toggle

    private fun toggle() {
        if (VpnState.isRunning) {
            startService(Intent(this, DnsVpnService::class.java).apply {
                action = DnsVpnService.ACTION_STOP
            })
            Prefs.setBoostEnabled(this, false)
            VpnState.onStopped()
            refreshToggleUi()
            refreshStats()
            return
        }
        // v11 auto-best: benchmark first, connect to the fastest responder.
        if (Prefs.isAutoBestEnabled(this)) {
            binding.buttonToggle.isEnabled = false
            binding.buttonToggle.text = "در حال یافتن سریع‌ترین سرور…"
            benchmarkAll {
                binding.buttonToggle.isEnabled = true
                pickFastestInternal()
                proceedToVpn()
            }
        } else {
            proceedToVpn()
        }
    }

    private fun proceedToVpn() {
        val prepare = VpnService.prepare(this)
        if (prepare != null) {
            vpnPermissionLauncher.launch(prepare)
        } else {
            launchVpn()
        }
        refreshToggleUi()
    }

    private fun launchVpn(restart: Boolean = false) {
        val preset = Prefs.effectivePreset(this) ?: DnsPresets.ALL[0]
        val intent = Intent(this, DnsVpnService::class.java).apply {
            putExtra(DnsVpnService.EXTRA_DNS, preset.ip)
            putExtra(DnsVpnService.EXTRA_LABEL, preset.label)
            putExtra(DnsVpnService.EXTRA_DOH_URL, preset.dohUrl)
            putExtra(DnsVpnService.EXTRA_DOT_HOST, preset.dotHost)
            putExtra(DnsVpnService.EXTRA_MODE, Prefs.getMode(this@MainActivity).name)
            putExtra(DnsVpnService.EXTRA_FILTER, Prefs.isFilterEnabled(this@MainActivity))
        }
        try {
            ContextCompat.startForegroundService(this, intent)
        } catch (e: Exception) {
            Toast.makeText(this, "خطا در روشن کردن DNS: ${e.message}", Toast.LENGTH_LONG).show()
            return
        }
        refreshToggleUi()
        if (restart) {
            Toast.makeText(this, "سرور جدید اعمال شد: ${preset.label}", Toast.LENGTH_SHORT).show()
        }
    }

    // ---------------------------------------------------------------- status

    private fun refreshToggleUi() {
        val on = VpnState.isRunning
        binding.buttonToggle.text = getString(if (on) R.string.turn_off else R.string.turn_on)
        binding.textStatus.text = if (on) {
            "${getString(R.string.status_on)} • ${VpnState.activeServerLabel}"
        } else {
            getString(R.string.status_off)
        }
        binding.textStatus.setTextColor(
            ContextCompat.getColor(this, if (on) R.color.bd_green else R.color.bd_red)
        )
    }

    private fun refreshStats() {
        binding.textQueries.text = VpnState.queryCount.get().toString()
        binding.textBlocked.text = VpnState.blockedCount.get().toString()
        val sec = VpnState.uptimeMs() / 1000
        binding.textUptime.text = "%02d:%02d".format(sec / 60, sec % 60)
        binding.textDiag.text = diagText()
        if (VpnState.isRunning) refreshToggleUi()
    }

    /** v11 network diagnostics line (Agent C6): tunnel, Private-DNS, upstream probe. */
    private fun diagText(): String {
        val vpn = if (VpnState.isRunning) {
            "VPN روشن • ${VpnState.activeServerLabel}"
        } else {
            "VPN خاموش"
        }
        val priv = if (privateDnsOn) "Private DNS روشن (تداخل!)" else "Private DNS خاموش"
        val probe = when {
            VpnState.lastProbeOk -> "پاسخ سرور: ${VpnState.lastProbeMs}ms"
            VpnState.isRunning -> "پاسخ سرور: در انتظار پروب…"
            else -> "پاسخ سرور: —"
        }
        return "وضعیت شبکه: $vpn\n$priv • $probe"
    }

    // ------------------------------------------------------- excluded apps (v11)

    private fun updateExcludedButton() {
        val n = Prefs.getExcludedPackages(this).size
        binding.buttonExcluded.text = if (n == 0) {
            getString(R.string.excluded_apps)
        } else {
            "${getString(R.string.excluded_apps)} ($n)"
        }
    }

    private fun showExcludedAppsDialog() {
        val apps = ExcludedApps.ALL
        val current = Prefs.getExcludedPackages(this)
        val checked = BooleanArray(apps.size) { current.contains(apps[it].packageName) }
        AlertDialog.Builder(this)
            .setTitle(R.string.excluded_apps)
            .setMultiChoiceItems(apps.map { it.displayName }.toTypedArray(), checked) { _, which, isChecked ->
                checked[which] = isChecked
            }
            .setPositiveButton("OK") { _, _ ->
                val selected = apps.filterIndexed { i, _ -> checked[i] }.map { it.packageName }.toSet()
                Prefs.setExcludedPackages(this, selected)
                updateExcludedButton()
                Toast.makeText(this, "استثنای برنامه‌ها ذخیره شد (${selected.size} برنامه)", Toast.LENGTH_SHORT).show()
                if (VpnState.isRunning) launchVpn(restart = true)
            }
            .setNegativeButton("لغو", null)
            .show()
    }

    @Suppress("DEPRECATION")
    private fun updatePrivateDnsWarning() {
        var warn = false
        try {
            if (Build.VERSION.SDK_INT >= Build.VERSION_CODES.P) {
                val cm = getSystemService(Context.CONNECTIVITY_SERVICE) as ConnectivityManager
                val network = cm.activeNetwork
                val props: LinkProperties? = network?.let { cm.getLinkProperties(it) }
                warn = !props?.privateDnsServerName.isNullOrBlank()
            }
        } catch (_: Exception) {
        }
        privateDnsOn = warn
        binding.textPrivateDnsWarn.visibility = if (warn) View.VISIBLE else View.GONE
    }

    private fun dp(v: Int): Int =
        TypedValue.applyDimension(
            TypedValue.COMPLEX_UNIT_DIP, v.toFloat(), resources.displayMetrics
        ).toInt()
}
