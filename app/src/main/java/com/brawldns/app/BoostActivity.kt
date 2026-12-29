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
    }

    override fun onResume() {
        super.onResume()
        refreshAll()
        handler.post(ticker)
    }

    override fun onPause() {
        handler.removeCallbacks(ticker)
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
                setPadding(dp(8), dp(10), dp(8), dp(10))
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
                setPadding(dp(8), dp(9), dp(8), dp(9))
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
        if (VpnState.isRunning) {
            launchBoostVpn()
        }
        refreshAll()
    }

    private fun toggleBoost() {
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
        }
        try {
            ContextCompat.startForegroundService(this, intent)
        } catch (e: Exception) {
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
            row.setBackgroundColor(if (on) 0x263238 else 0x00000000)
        }
        val currentRoute = Prefs.effectivePreset(this)?.id ?: ""
        for ((id, row) in routeRows) {
            val on = id == currentRoute
            row.typeface = if (on) Typeface.DEFAULT_BOLD else Typeface.DEFAULT
            row.setBackgroundColor(if (on) 0x263238 else 0x00000000)
        }
        refreshStatus()
    }

    private fun refreshStatus() {
        val on = VpnState.isRunning
        binding.buttonBoost.text = getString(if (on) R.string.boost_button_stop else R.string.boost_button)
        binding.textBoostStatus.text = if (on) {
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
    }
}
