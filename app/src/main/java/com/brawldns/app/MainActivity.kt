package com.brawldns.app

import android.Manifest
import android.content.Intent
import android.content.pm.PackageManager
import android.content.res.ColorStateList
import android.net.VpnService
import android.os.Build
import android.os.Bundle
import android.os.Handler
import android.os.Looper
import android.widget.Toast
import androidx.activity.result.contract.ActivityResultContracts
import androidx.appcompat.app.AlertDialog
import androidx.appcompat.app.AppCompatActivity
import androidx.core.content.ContextCompat
import com.brawldns.app.databinding.ActivityMainBinding
import java.util.concurrent.Executors
import java.util.concurrent.atomic.AtomicInteger

/**
 * BrawlDNS v20 home screen: ONE big ON/OFF button. Everything else —
 * fastest-DNS benchmarking, BOOST mode, the traffic-verified WARP tunnel
 * with automatic direct fallback, route optimization — runs automatically
 * in the background service. Advanced options (relay server, game/route
 * pickers, lag report) live on the Boost screen behind the small footer
 * link; logs, excluded-apps and help stay one tap away at the bottom.
 */
class MainActivity : AppCompatActivity() {

    private lateinit var binding: ActivityMainBinding
    private val benchmarkPool = Executors.newFixedThreadPool(32)
    private val latencyById = HashMap<String, Long?>()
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

        binding.buttonToggle.setOnClickListener { toggle() }
        binding.buttonBoost.setOnClickListener {
            startActivity(Intent(this, BoostActivity::class.java))
        }
        binding.buttonLogs.setOnClickListener {
            startActivity(Intent(this, LogsActivity::class.java))
        }
        binding.buttonHelp.setOnClickListener {
            startActivity(Intent(this, HelpActivity::class.java))
        }
        binding.buttonExcluded.setOnClickListener { showExcludedAppsDialog() }

        if (Build.VERSION.SDK_INT >= Build.VERSION_CODES.TIRAMISU &&
            checkSelfPermission(Manifest.permission.POST_NOTIFICATIONS) !=
            PackageManager.PERMISSION_GRANTED
        ) {
            requestPermissions(arrayOf(Manifest.permission.POST_NOTIFICATIONS), 1)
        }

        updateExcludedButton()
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

    // ---------------------------------------------------------------- toggle

    private fun toggle() {
        if (VpnState.starting && !VpnState.isRunning) {
            // v24: tap again while connecting cancels the pending start
            // (WARP registration can take seconds on filtered networks).
            startService(Intent(this, DnsVpnService::class.java).apply {
                action = DnsVpnService.ACTION_STOP
            })
            VpnState.onStopped()
            refreshToggleUi()
            refreshStats()
            return
        }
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
        // Fully automatic: BOOST (and traffic-verified WARP when enabled in
        // prefs) starts with the same extras the Boost screen sends.
        Prefs.setBoostEnabled(this, true)
        // v11 auto-best: benchmark all presets in the background first,
        // then connect to the fastest responder.
        if (Prefs.isAutoBestEnabled(this)) {
            binding.buttonToggle.isEnabled = false
            binding.buttonToggle.text = "در حال یافتن سریع‌ترین سرور…"
            // v23 failsafe: proceed exactly once — via the benchmark
            // callback normally, or after 6s if that callback is ever lost
            // (activity recreated mid-benchmark), so the big button can
            // never stay stuck disabled.
            val proceeded = java.util.concurrent.atomic.AtomicBoolean(false)
            fun proceedOnce() {
                if (isDestroyed || isFinishing) return
                if (proceeded.compareAndSet(false, true)) {
                    binding.buttonToggle.isEnabled = true
                    pickFastestInternal()
                    proceedToVpn()
                }
            }
            benchmarkAll { proceedOnce() }
            handler.postDelayed({ proceedOnce() }, 6000)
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
            putExtra(DnsVpnService.EXTRA_BOOST, true)
            putExtra(DnsVpnService.EXTRA_BOOST_GAME, Prefs.getBoostGameId(this@MainActivity))
            putExtra(DnsVpnService.EXTRA_WARP, Prefs.isWarpEnabled(this@MainActivity))
        }
        VpnState.setStarting(true)
        try {
            ContextCompat.startForegroundService(this, intent)
        } catch (e: Exception) {
            Toast.makeText(this, "خطا در روشن کردن: ${e.message}", Toast.LENGTH_LONG).show()
            VpnState.onStopped()
            VpnState.setLastError("خطا در روشن کردن: ${e.message}")
            return
        }
        refreshToggleUi()
        if (restart) {
            Toast.makeText(this, "تنظیمات جدید اعمال شد: ${preset.label}", Toast.LENGTH_SHORT).show()
        }
    }

    // ------------------------------------------------------------- benchmark

    /**
     * Benchmark every preset in the background. [onDone] (UI thread) runs
     * when all probes finished — used by the auto-best connect flow.
     */
    private fun benchmarkAll(onDone: (() -> Unit)? = null) {
        if (onDone == null) {
            Toast.makeText(this, "در حال تست سرعت سرورها…", Toast.LENGTH_SHORT).show()
        }
        val remaining = AtomicInteger(DnsPresets.ALL.size)
        for (preset in DnsPresets.ALL) {
            benchmarkPool.execute {
                // v25.1: race UDP and DoH probes in parallel so a dead
                // transport costs one timeout, not two stacked timeouts.
                val udpMs = java.util.concurrent.atomic.AtomicReference<Long?>()
                val dohMs = java.util.concurrent.atomic.AtomicReference<Long?>()
                val udpThread = Thread {
                    udpMs.set(
                        try {
                            DnsBenchmark.pingBestOf(preset.ip, preset.secondaryIp, timeoutMs = 2000)
                        } catch (_: Exception) {
                            null
                        }
                    )
                }
                val dohThread = Thread {
                    dohMs.set(
                        try {
                            preset.dohUrl?.let { DnsBenchmark.dohPing(it, 2000) }
                        } catch (_: Exception) {
                            null
                        }
                    )
                }
                udpThread.start(); dohThread.start()
                udpThread.join(5000); dohThread.join(5000)
                val ms = listOfNotNull(udpMs.get(), dohMs.get()).minOrNull()
                runOnUiThread {
                    latencyById[preset.id] = ms
                    DiagLog.e("BENCH", "${preset.id} udp=${udpMs.get() ?: -1} doh=${dohMs.get() ?: -1}")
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
        val answered = latencyById.entries.filter { it.value != null }
        // v21: inside Iran, foreign resolvers can answer example.com fast
        // (ISP-hijacked) yet never open the game. Prefer the fastest
        // answering Iranian anti-sanction resolver; only fall back to any
        // answering resolver when no Iranian one responded at all.
        val iranian = answered.filter { it.key in DnsPresets.IRANIAN_IDS }
        val best = (iranian.ifEmpty { answered })
            .minByOrNull { it.value!! } ?: return false
        DiagLog.e("BENCH", "chosen=${best.key} ms=${best.value} iranian=${best.key in DnsPresets.IRANIAN_IDS}")
        Prefs.setPresetId(this, best.key)
        // A benchmark win clears any custom override so the choice is obvious.
        Prefs.setCustomIp(this, "")
        Toast.makeText(
            this,
            "سریع‌ترین: ${DnsPresets.byId(best.key)?.name} (${best.value} ms)",
            Toast.LENGTH_LONG
        ).show()
        return true
    }

    // ---------------------------------------------------------------- status

    private fun refreshToggleUi() {
        binding.buttonToggle.isEnabled = true
        val on = VpnState.isRunning
        val connecting = !on && VpnState.starting
        binding.buttonToggle.text = when {
            on -> getString(R.string.big_on)
            connecting -> getString(R.string.connecting)
            else -> getString(R.string.big_off)
        }
        binding.buttonToggle.backgroundTintList = ColorStateList.valueOf(
            ContextCompat.getColor(
                this,
                when {
                    on -> R.color.bd_cyan
                    connecting -> R.color.bd_cyan_dark
                    else -> R.color.bd_card_dark
                }
            )
        )
        binding.buttonToggle.setTextColor(
            ContextCompat.getColor(
                this,
                when {
                    on -> R.color.bd_navy
                    connecting -> R.color.bd_text_on_dark
                    else -> R.color.bd_cyan
                }
            )
        )
        binding.textToggleHint.text = getString(
            when {
                on -> R.string.main_hint_on
                connecting -> R.string.main_hint_connecting
                else -> R.string.main_hint_off
            }
        )
        binding.textStatus.text = when {
            on -> "${getString(R.string.status_on)} • ${VpnState.activeServerLabel}"
            connecting -> getString(R.string.status_connecting)
            else -> getString(R.string.status_off)
        }
        binding.textStatus.setTextColor(
            ContextCompat.getColor(
                this,
                when {
                    on -> R.color.bd_green
                    connecting -> R.color.bd_cyan
                    else -> R.color.bd_red
                }
            )
        )
    }

    private fun refreshStats() {
        binding.textDiag.text = diagText()
        if (VpnState.isRunning || VpnState.starting) refreshToggleUi()
    }

    /** One-line background status: WARP verified / WARP fallback / direct DNS. */
    private fun diagText(): String {
        if (!VpnState.isRunning) {
            if (VpnState.lastError.isNotBlank()) return VpnState.lastError
            if (VpnState.starting) return getString(R.string.status_connecting)
            if (!Prefs.isAutoBestEnabled(this)) {
                return "DNS دستی: ${Prefs.effectivePreset(this)?.label ?: "-"}"
            }
            return if (Prefs.isWarpEnabled(this)) {
                "حالت خودکار: اول WARP — اگر مسیر خراب باشد، مستقیم ادامه می‌دهد"
            } else {
                "حالت خودکار: مسیر مستقیم با بهترین DNS"
            }
        }
        if (VpnState.warpFallback) {
            return "WARP در دسترس نبود — مسیر مستقیم فعال است • ${VpnState.activeServerLabel}"
        }
        if (VpnState.warpMode) {
            return if (VpnState.warpHealthy) {
                "WARP فعال • ترافیک تأییدشده • ${VpnState.warpEndpoint}"
            } else {
                "WARP در حال بررسی مسیر…"
            }
        }
        val probe = if (VpnState.lastProbeOk) " • پاسخ ${VpnState.lastProbeMs}ms" else ""
        return "مسیر مستقیم • ${VpnState.activeServerLabel}$probe"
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
}
