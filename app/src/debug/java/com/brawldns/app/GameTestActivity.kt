package com.brawldns.app

import android.app.Activity
import android.content.Intent
import android.net.VpnService
import android.os.Bundle
import androidx.core.content.ContextCompat

/**
 * Debug-only entry point used by scripts/game_emulator_test.sh to drive the
 * VPN service deterministically on emulators where uiautomator is unreliable
 * ("could not get idle state"). Not included in release builds.
 *
 * Extras: action=connect|disconnect, preset=<preset-id>, mode=<DnsMode name>
 */
class GameTestActivity : Activity() {

    override fun onCreate(savedInstanceState: Bundle?) {
        super.onCreate(savedInstanceState)
        when (intent?.getStringExtra("action")) {
            "disconnect" -> {
                startService(Intent(this, DnsVpnService::class.java).apply {
                    action = DnsVpnService.ACTION_STOP
                })
                finish()
            }
            else -> connect(intent?.getStringExtra("preset") ?: "cloudflare",
                intent?.getStringExtra("mode") ?: DnsMode.UDP.name)
        }
    }

    private fun connect(presetId: String, modeName: String) {
        val mode = runCatching { DnsMode.valueOf(modeName) }.getOrDefault(DnsMode.UDP)
        Prefs.setPresetId(this, presetId)
        Prefs.setMode(this, mode)
        Prefs.setAutoBestEnabled(this, false)
        Prefs.setFailoverEnabled(this, false)
        val boost = intent?.getBooleanExtra("boost", false) == true
        Prefs.setBoostEnabled(this, boost)
        val consent = VpnService.prepare(this)
        if (consent != null) {
            startActivityForResult(consent, REQUEST_CONSENT)
        } else {
            startVpn(presetId, mode)
            finish()
        }
    }

    override fun onActivityResult(requestCode: Int, resultCode: Int, data: Intent?) {
        super.onActivityResult(requestCode, resultCode, data)
        if (requestCode == REQUEST_CONSENT && resultCode == RESULT_OK) {
            startVpn(Prefs.getPresetId(this), Prefs.getMode(this))
        }
        finish()
    }

    private fun startVpn(presetId: String, mode: DnsMode) {
        val intent = Intent(this, DnsVpnService::class.java).apply {
            putExtra(DnsVpnService.EXTRA_PRESET_ID, presetId)
            putExtra(DnsVpnService.EXTRA_MODE, mode.name)
            if (Prefs.isBoostEnabled(this@GameTestActivity)) {
                putExtra(DnsVpnService.EXTRA_BOOST, true)
                putExtra(DnsVpnService.EXTRA_BOOST_GAME, Prefs.getBoostGameId(this@GameTestActivity))
            }
        }
        ContextCompat.startForegroundService(this, intent)
    }

    private companion object {
        const val REQUEST_CONSENT = 42
    }
}
