package com.brawldns.app

import android.content.Intent
import android.graphics.drawable.Icon
import android.net.VpnService
import android.os.Build
import android.service.quicksettings.Tile
import android.service.quicksettings.TileService
import androidx.annotation.RequiresApi
import androidx.core.content.ContextCompat

/**
 * Quick Settings tile (Agent C4 - premium apps like Intra/personalDNSfilter
 * ship one). Tapping toggles the DNS tunnel; when Android has not granted
 * VPN consent yet, the tile opens the app (only the app can ask for consent).
 */
@RequiresApi(Build.VERSION_CODES.N)
class DnsTileService : TileService() {

    override fun onStartListening() {
        super.onStartListening()
        refreshTile()
    }

    override fun onClick() {
        super.onClick()
        if (VpnState.isRunning) {
            startService(Intent(this, DnsVpnService::class.java).apply {
                action = DnsVpnService.ACTION_STOP
            })
            VpnState.onStopped()
            refreshTile()
            return
        }
        val prepare = VpnService.prepare(this)
        if (prepare != null) {
            val intent = Intent(this, MainActivity::class.java).apply {
                flags = Intent.FLAG_ACTIVITY_NEW_TASK or Intent.FLAG_ACTIVITY_CLEAR_TOP
            }
            @Suppress("DEPRECATION")
            startActivityAndCollapse(intent)
        } else {
            val preset = Prefs.effectivePreset(this) ?: DnsPresets.ALL[0]
            val intent = Intent(this, DnsVpnService::class.java).apply {
                putExtra(DnsVpnService.EXTRA_DNS, preset.ip)
                putExtra(DnsVpnService.EXTRA_LABEL, preset.label)
                putExtra(DnsVpnService.EXTRA_DOH_URL, preset.dohUrl)
                putExtra(DnsVpnService.EXTRA_DOT_HOST, preset.dotHost)
                putExtra(DnsVpnService.EXTRA_MODE, Prefs.getMode(applicationContext).name)
                putExtra(DnsVpnService.EXTRA_FILTER, Prefs.isFilterEnabled(applicationContext))
            }
            try {
                ContextCompat.startForegroundService(this, intent)
            } catch (_: Exception) {
            }
            refreshTile()
        }
    }

    private fun refreshTile() {
        qsTile?.apply {
            label = "BrawlDNS"
            if (Build.VERSION.SDK_INT >= Build.VERSION_CODES.Q) {
                subtitle = if (VpnState.isRunning) VpnState.activeServerLabel else "خاموش"
            }
            icon = Icon.createWithResource(
                applicationContext,
                R.drawable.ic_notification
            )
            state = if (VpnState.isRunning) Tile.STATE_ACTIVE else Tile.STATE_INACTIVE
            updateTile()
        }
    }
}
