package com.brawldns.app

import android.content.BroadcastReceiver
import android.content.Context
import android.content.Intent
import android.net.VpnService
import android.util.Log
import androidx.core.content.ContextCompat

/**
 * Optional auto-reconnect after reboot (Agent C5). Only runs when the user
 * enabled "اتصال خودکار بعد از روشن شدن گوشی" and VPN consent was granted
 * before. On Xiaomi it also needs Autostart permission (see Help screen).
 */
class BootReceiver : BroadcastReceiver() {

    override fun onReceive(context: Context, intent: Intent?) {
        if (intent?.action != Intent.ACTION_BOOT_COMPLETED) return
        if (!Prefs.isBootEnabled(context)) return
        if (VpnService.prepare(context) != null) {
            Log.i("BrawlDNS", "Boot reconnect skipped: VPN consent missing")
            return
        }
        val preset = Prefs.effectivePreset(context) ?: DnsPresets.ALL[0]
        val serviceIntent = Intent(context, DnsVpnService::class.java).apply {
            putExtra(DnsVpnService.EXTRA_DNS, preset.ip)
            putExtra(DnsVpnService.EXTRA_LABEL, preset.label)
            putExtra(DnsVpnService.EXTRA_DOH_URL, preset.dohUrl)
            putExtra(DnsVpnService.EXTRA_DOT_HOST, preset.dotHost)
            putExtra(DnsVpnService.EXTRA_MODE, Prefs.getMode(context).name)
            putExtra(DnsVpnService.EXTRA_FILTER, Prefs.isFilterEnabled(context))
        }
        try {
            ContextCompat.startForegroundService(context, serviceIntent)
        } catch (e: Exception) {
            Log.w("BrawlDNS", "Boot reconnect failed (Xiaomi may require Autostart): ${e.message}")
        }
    }
}
