package com.brawldns.app

import android.content.Intent
import android.graphics.Typeface
import android.net.VpnService
import android.os.Bundle
import android.os.Handler
import android.os.Looper
import android.util.TypedValue
import android.widget.TextView
import android.widget.Toast
import androidx.activity.result.contract.ActivityResultContracts
import androidx.appcompat.app.AppCompatActivity
import androidx.core.content.ContextCompat
import com.brawldns.app.databinding.ActivityBoostBinding

/**
 * v12 Game Boost screen (Agent C4): pick a game + a server route, tap BOOST.
 *
 * The boost itself is not magic routing: [DnsVpnService] steers the selected
 * game's DNS answers to the fastest reachable endpoint IP (probed live from
 * this device) and pre-warms those resolutions at connect, so the game opens
 * and connects immediately. The on-screen note states honestly that in-match
 * ping depends on the ISP route to the game server.
 */
class BoostActivity : AppCompatActivity() {

    private lateinit var binding: ActivityBoostBinding
    private val handler = Handler(Looper.getMainLooper())
    private val gameRows = HashMap<String, TextView>()
    private val routeRows = HashMap<String, TextView>()

    private val vpnPermissionLauncher =
        registerForActivityResult(ActivityResultContracts.StartActivityForResult()) { result ->
            if (result.resultCode == RESULT_OK) launchBoostVpn()
        }

    private val ticker = object : Runnable {
        override fun run() {
            refreshStatus()
            handler.postDelayed(this, 1000)
        }
    }

    override fun onCreate(savedInstanceState: Bundle?) {
        super.onCreate(savedInstanceState)
        binding = ActivityBoostBinding.inflate(layoutInflater)
        setContentView(binding.root)
        buildGameRows()
        buildRouteRows()
        binding.buttonBoost.setOnClickListener { toggleBoost() }
        binding.buttonLaunchGame.setOnClickListener { launchSelectedGame() }
        binding.buttonShareLag.setOnClickListener { shareLagReport() }
        initDnsAutoSwitch()
        initRelayFromPrefs()
        binding.switchRelay.setOnCheckedChangeListener { _, on -> onRelayToggled(on) }
        initWarpFromPrefs()
        binding.switchWarp.setOnCheckedChangeListener { _, on -> onWarpToggled(on) }
    }

    /** v23: auto-best switch for the DNS route list (manual pick turns it off). */
    private fun initDnsAutoSwitch() {
        val sw = binding.switchDnsAuto
        sw.isChecked = Prefs.isAutoBestEnabled(this)
        sw.setOnCheckedChangeListener { _, on ->
            Prefs.setAutoBestEnabled(this, on)
            refreshAll()
        }
    }

    /** v17 relay config: fields + switch from Prefs (intent extras win, for deep links/tests). */
    private fun initRelayFromPrefs() {
        val i = intent
        if (i != null && i.hasExtra("relay_host")) {
            if (i.getBooleanExtra("relay_on", false)) Prefs.setRelayEnabled(this, true)
            i.getStringExtra("relay_host")?.let { Prefs.setRelayHost(this, it) }
            i.getIntExtra("relay_port", 0).takeIf { it > 0 }?.let { Prefs.setRelayPort(this, it) }
            i.getStringExtra("relay_token")?.let { Prefs.setRelayToken(this, it) }
        }
        binding.editRelayHost.setText(Prefs.getRelayHost(this))
        binding.editRelayPort.setText(Prefs.getRelayPort(this).toString())
        binding.editRelayToken.setText(Prefs.getRelayToken(this))
        binding.switchRelay.isChecked = Prefs.isRelayEnabled(this)
    }

    private fun saveRelayFields(on: Boolean) {
        Prefs.setRelayEnabled(this, on)
        Prefs.setRelayHost(this, binding.editRelayHost.text?.toString() ?: "")
        binding.editRelayPort.text?.toString()?.toIntOrNull()?.let { Prefs.setRelayPort(this, it) }
        Prefs.setRelayToken(this, binding.editRelayToken.text?.toString() ?: "")
    }

    private fun onRelayToggled(on: Boolean) {
        saveRelayFields(on)
        // Relay routes are baked at TUN establish: restart to apply.
        if (VpnState.isRunning) launchBoostVpn()
        refreshAll()
    }

    /** v18 WARP switch from Prefs (intent extra `warp_on` wins, for tests/deep links). */
    private fun initWarpFromPrefs() {
        val i = intent
        if (i != null && i.hasExtra("warp_on")) {
            Prefs.setWarpEnabled(this, i.getBooleanExtra("warp_on", true))
        }
        binding.switchWarp.isChecked = Prefs.isWarpEnabled(this)
    }

    private fun onWarpToggled(on: Boolean) {
        Prefs.setWarpEnabled(this, on)
        // Tunnel mode is chosen at service start: restart (service downs
        // any live WARP tunnel first, then starts the requested mode).
        if (VpnState.isRunning) launchBoostVpn()
        refreshAll()
    }

    override fun onResume() {
        super.onResume()
        refreshAll()
        handler.post(ticker)
    }

    override fun onPause() {
        handler.removeCallbacks(ticker)
        saveRelayFields(binding.switchRelay.isChecked)
        Prefs.setWarpEnabled(this, binding.switchWarp.isChecked)
        super.onPause()
    }

    private fun dp(v: Int): Int =
        TypedValue.applyDimension(TypedValue.COMPLEX_UNIT_DIP, v.toFloat(), resources.displayMetrics).toInt()

    private fun buildGameRows() {
        binding.gameList.removeAllViews()
        gameRows.clear()
        for (game in GameCatalog.ALL) {
            val label = if (isInstalled(game.packageName)) {
                game.displayName
            } else {
                "${game.displayName} • ${getString(R.string.boost_not_installed)}"
            }
            val row = TextView(this).apply {
                text = label
                textSize = 16f
                setTextColor(ContextCompat.getColor(this@BoostActivity, R.color.bd_text_on_dark))
                setPadding(dp(12), dp(12), dp(12), dp(12))
                setOnClickListener {
                    Prefs.setBoostGameId(this@BoostActivity, game.id)
                    refreshAll()
                }
            }
            gameRows[game.id] = row
            binding.gameList.addView(row)
        }
    }

    private fun buildRouteRows() {
        binding.routeList.removeAllViews()
        routeRows.clear()
        for (preset in DnsPresets.ALL) {
            val row = TextView(this).apply {
                text = "${preset.label} • ${preset.ip}"
                textSize = 15f
                setTextColor(ContextCompat.getColor(this@BoostActivity, R.color.bd_text_on_dark))
                setPadding(dp(12), dp(12), dp(12), dp(12))
                setOnClickListener { selectRoute(preset) }
            }
            routeRows[preset.id] = row
            binding.routeList.addView(row)
        }
    }

    private fun isInstalled(pkg: String): Boolean = try {
        packageManager.getPackageInfo(pkg, 0)
        true
    } catch (e: Exception) {
        false
    }

    private fun selectRoute(preset: DnsPreset) {
        Prefs.setPresetId(this, preset.id)
        Prefs.setCustomIp(this, "")
        // v23: a manual DNS pick must stick — the home-screen auto-best
        // would otherwise override it on the next ON.
        Prefs.setAutoBestEnabled(this, false)
        if (binding.switchDnsAuto.isChecked) binding.switchDnsAuto.isChecked = false
        if (VpnState.isRunning) {
            launchBoostVpn()
        }
        refreshAll()
    }

    private fun toggleBoost() {
        if (VpnState.starting && !VpnState.isRunning) {
            startService(Intent(this, DnsVpnService::class.java).apply {
                action = DnsVpnService.ACTION_STOP
            })
            VpnState.onStopped()
            refreshAll()
            return
        }
        if (VpnState.isRunning) {
            Prefs.setBoostEnabled(this, false)
            startService(Intent(this, DnsVpnService::class.java).apply {
                action = DnsVpnService.ACTION_STOP
            })
            VpnState.onStopped()
        } else {
            Prefs.setBoostEnabled(this, true)
            val prepare = VpnService.prepare(this)
            if (prepare != null) {
                vpnPermissionLauncher.launch(prepare)
            } else {
                launchBoostVpn()
            }
        }
        refreshAll()
    }

    private fun launchBoostVpn() {
        val preset = Prefs.effectivePreset(this) ?: DnsPresets.ALL[0]
        val intent = Intent(this, DnsVpnService::class.java).apply {
            putExtra(DnsVpnService.EXTRA_DNS, preset.ip)
            putExtra(DnsVpnService.EXTRA_LABEL, preset.label)
            putExtra(DnsVpnService.EXTRA_DOH_URL, preset.dohUrl)
            putExtra(DnsVpnService.EXTRA_DOT_HOST, preset.dotHost)
            putExtra(DnsVpnService.EXTRA_MODE, Prefs.getMode(this@BoostActivity).name)
            putExtra(DnsVpnService.EXTRA_FILTER, Prefs.isFilterEnabled(this@BoostActivity))
            putExtra(DnsVpnService.EXTRA_BOOST, true)
            putExtra(DnsVpnService.EXTRA_BOOST_GAME, Prefs.getBoostGameId(this@BoostActivity))
            putExtra(DnsVpnService.EXTRA_WARP, Prefs.isWarpEnabled(this@BoostActivity))
        }
        VpnState.setStarting(true)
        try {
            ContextCompat.startForegroundService(this, intent)
        } catch (e: Exception) {
            VpnState.onStopped()
            Toast.makeText(this, "Boost: ${e.message}", Toast.LENGTH_LONG).show()
            return
        }
        refreshAll()
    }

    private fun launchSelectedGame() {
        val game = GameCatalog.byId(Prefs.getBoostGameId(this)) ?: return
        val launch = packageManager.getLaunchIntentForPackage(game.packageName)
        if (launch == null) {
            Toast.makeText(this, getString(R.string.boost_not_installed), Toast.LENGTH_LONG).show()
            return
        }
        startActivity(launch)
    }

    private fun refreshAll() {
        val selectedGame = Prefs.getBoostGameId(this)
        for ((id, row) in gameRows) {
            val on = id == selectedGame
            row.typeface = if (on) Typeface.DEFAULT_BOLD else Typeface.DEFAULT
            row.setBackgroundColor(if (on) 0x3322D3EE else 0x00000000)
        }
        val currentRoute = Prefs.effectivePreset(this)?.id ?: ""
        for ((id, row) in routeRows) {
            val on = id == currentRoute
            row.typeface = if (on) Typeface.DEFAULT_BOLD else Typeface.DEFAULT
            row.setBackgroundColor(if (on) 0x3322D3EE else 0x00000000)
        }
        val autoDns = Prefs.isAutoBestEnabled(this)
        if (binding.switchDnsAuto.isChecked != autoDns) {
            binding.switchDnsAuto.isChecked = autoDns
        }
        binding.textDnsManual.text = getString(
            if (autoDns) R.string.dns_auto_mode else R.string.dns_manual_mode
        )
        refreshStatus()
    }

    private fun refreshStatus() {
        val on = VpnState.isRunning
        val connecting = !on && VpnState.starting
        binding.buttonBoost.text = when {
            on -> getString(R.string.boost_button_stop)
            connecting -> getString(R.string.connecting)
            else -> getString(R.string.boost_button)
        }
        binding.textBoostStatus.text = if (connecting) {
            getString(R.string.status_connecting)
        } else if (on) {
            val ip = VpnState.boostEndpointIp
            val ms = VpnState.boostEndpointMs
            if (ip.isNotEmpty() && ms >= 0) {
                getString(R.string.boost_status_on, ip, ms)
            } else {
                getString(R.string.boost_status_on_wait)
            }
        } else {
            getString(R.string.boost_status_off)
        }
        refreshRouteOptimizer()
        refreshRelayStatus()
        refreshWarpStatus()
        refreshLagSummary()
    }

    /** v16: live RouteOptimizer proof — chosen endpoint vs the plain-DNS default. */
    private fun refreshRouteOptimizer() {
        val ip = VpnState.optBestIp
        val ms = VpnState.optBestMs
        binding.textRouteOptimizer.text = when {
            ip.isEmpty() || ms < 0 -> getString(R.string.route_opt_measuring)
            VpnState.optBaselineMs >= 0 -> getString(
                R.string.route_opt_status, ip, ms, VpnState.optBaselineMs, VpnState.optCandidates
            )
            else -> getString(R.string.route_opt_status_nobase, ip, ms, VpnState.optCandidates)
        }
    }

    /** v17: relay path proof line (relay RTT + relay->game vs best direct). */
    private fun refreshRelayStatus() {
        val enabled = Prefs.isRelayEnabled(this)
        binding.textRelayStatus.text = when {
            !enabled -> getString(R.string.relay_status_off)
            VpnState.relayHealthy && VpnState.relayPathMs >= 0 ->
                if (VpnState.optBestMs >= 0) {
                    getString(
                        R.string.relay_status_on,
                        VpnState.relayPathMs, VpnState.relayPingMs, VpnState.optBestMs
                    )
                } else {
                    getString(
                        R.string.relay_status_on_nodirect,
                        VpnState.relayPathMs, VpnState.relayPingMs
                    )
                }
            VpnState.relayPingMs == -2L -> getString(R.string.relay_status_down)
            else -> getString(R.string.relay_status_measuring)
        }
        binding.textRelayStatus.setTextColor(
            ContextCompat.getColor(
                this,
                when {
                    enabled && VpnState.relayHealthy -> R.color.bd_green
                    enabled && VpnState.relayPingMs == -2L -> R.color.bd_red
                    else -> R.color.bd_text_on_dark
                }
            )
        )
    }

    /** v18: WARP tunnel proof line (handshake age + traffic counters). */
    private fun refreshWarpStatus() {
        val enabled = Prefs.isWarpEnabled(this)
        val running = VpnState.isRunning
        fun mb(bytes: Long): String =
            String.format(java.util.Locale.US, "%.1f MB", bytes / 1_000_000.0)
        binding.textWarpStatus.text = when {
            !enabled -> getString(R.string.warp_status_off)
            VpnState.warpMode && VpnState.warpHealthy -> getString(
                R.string.warp_status_on,
                VpnState.warpHandshakeAgeSec, mb(VpnState.warpRxBytes), mb(VpnState.warpTxBytes)
            )
            VpnState.warpMode -> getString(R.string.warp_status_down)
            running && VpnState.warpFallback -> getString(R.string.warp_status_fallback)
            running -> getString(R.string.warp_status_connecting)
            else -> getString(R.string.warp_status_ready)
        }
        binding.textWarpStatus.setTextColor(
            ContextCompat.getColor(
                this,
                when {
                    enabled && VpnState.warpMode && VpnState.warpHealthy -> R.color.bd_green
                    enabled && VpnState.warpMode -> R.color.bd_red
                    enabled && running && VpnState.warpFallback -> R.color.bd_gold
                    else -> R.color.bd_text_on_dark
                }
            )
        )
    }

    private fun refreshLagSummary() {
        val stats = LagSession.probeStats()
        val dnsAvg = LagSession.avgQueryMs()
        val queryCount = LagSession.queryCount.get()
        val queryFail = LagSession.queryFailCount.get()
        val text = when {
            stats.count > 0 && stats.avgMs >= 0 && dnsAvg >= 0 -> getString(
                R.string.lag_live,
                stats.count,
                stats.lost,
                stats.avgMs,
                stats.minMs,
                stats.maxMs,
                stats.jitterMs,
                dnsAvg,
                queryFail
            )
            stats.count > 0 && stats.avgMs >= 0 -> getString(
                R.string.lag_live_nodns,
                stats.count,
                stats.lost,
                stats.avgMs,
                stats.minMs,
                stats.maxMs,
                stats.jitterMs
            )
            stats.count > 0 -> getString(R.string.lag_live_lost, stats.count, stats.lost)
            dnsAvg >= 0 -> getString(R.string.lag_live_dns, queryCount, dnsAvg, queryFail)
            !LagSession.active && LagSession.hasSavedData(this) ->
                getString(R.string.lag_live_saved)
            else -> getString(R.string.lag_live_empty)
        }
        binding.textLagSummary.text = text
        refreshLagVerdict(stats, queryCount, queryFail, dnsAvg)
    }

    /** v15 lag doctor: one evidence-based verdict + what to do about it. */
    private fun refreshLagVerdict(
        stats: LagSession.ProbeStats,
        queryCount: Long,
        queryFail: Long,
        dnsAvg: Long
    ) {
        val colo = VpnState.egressColo.ifEmpty { null }
        val dx = LagDiagnosis.diagnose(
            stats, queryCount, queryFail, dnsAvg, colo,
            LagSession.udpWins(), LagSession.encryptedWins(), LagSession.servfailAnswers()
        )
        binding.textLagVerdict.text = when (dx.verdict) {
            LagDiagnosis.Verdict.INSUFFICIENT_DATA -> getString(R.string.lag_dx_insufficient)
            LagDiagnosis.Verdict.DNS_FAILING -> getString(R.string.lag_dx_dns_failing)
            LagDiagnosis.Verdict.DNS_SLOW -> getString(R.string.lag_dx_dns_slow, dnsAvg)
            LagDiagnosis.Verdict.PORT53_BLOCKED -> getString(R.string.lag_dx_port53)
            LagDiagnosis.Verdict.NO_DNS_PATH -> getString(R.string.lag_dx_nodns)
            LagDiagnosis.Verdict.ROUTE_FAR -> getString(
                R.string.lag_dx_route_far,
                colo ?: "?",
                VpnState.egressLoc.ifEmpty { "?" }
            )
            LagDiagnosis.Verdict.LINK_UNSTABLE -> getString(
                R.string.lag_dx_unstable, stats.jitterMs, stats.lost, stats.count
            )
            LagDiagnosis.Verdict.ROUTE_CONGESTED -> getString(R.string.lag_dx_congested, stats.avgMs)
            LagDiagnosis.Verdict.HEALTHY -> getString(R.string.lag_dx_healthy)
        }
        binding.textLagVerdict.setTextColor(
            ContextCompat.getColor(
                this,
                when (dx.verdict) {
                    LagDiagnosis.Verdict.HEALTHY -> R.color.bd_green
                    LagDiagnosis.Verdict.INSUFFICIENT_DATA -> R.color.bd_subtext_on_dark
                    else -> R.color.bd_gold
                }
            )
        )
    }

    private fun shareLagReport() {
        if (!LagSession.hasData() && !LagSession.hasSavedData(this)) {
            Toast.makeText(this, getString(R.string.lag_no_data), Toast.LENGTH_LONG).show()
            return
        }
        val report = LagSession.buildReport(this)
        val send = Intent(Intent.ACTION_SEND).apply {
            type = "text/plain"
            putExtra(Intent.EXTRA_SUBJECT, getString(R.string.lag_share_title))
            putExtra(Intent.EXTRA_TEXT, report)
        }
        startActivity(Intent.createChooser(send, getString(R.string.lag_share_title)))
    }
}
