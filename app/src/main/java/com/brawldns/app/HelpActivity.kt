package com.brawldns.app

import android.content.Intent
import android.net.Uri
import android.os.Build
import android.provider.Settings
import android.widget.Toast
import androidx.appcompat.app.AppCompatActivity
import android.os.Bundle
import com.brawldns.app.databinding.ActivityHelpBinding

/**
 * Xiaomi / HyperOS troubleshooting shortcuts (Agent A4).
 * One-tap jumps to the exact settings screens that block installs/VPNs.
 */
class HelpActivity : AppCompatActivity() {

    private lateinit var binding: ActivityHelpBinding

    override fun onCreate(savedInstanceState: Bundle?) {
        super.onCreate(savedInstanceState)
        binding = ActivityHelpBinding.inflate(layoutInflater)
        setContentView(binding.root)

        binding.buttonAppInfo.setOnClickListener {
            openIntent(Intent(Settings.ACTION_APPLICATION_DETAILS_SETTINGS).apply {
                data = Uri.parse("package:$packageName")
            }, "تنظیمات برنامه باز نشد؛ دستی: تنظیمات ← برنامه‌ها ← BrawlDNS")
        }
        binding.buttonBattery.setOnClickListener {
            openIntent(
                Intent(Settings.ACTION_IGNORE_BATTERY_OPTIMIZATION_SETTINGS),
                "تنظیمات باتری باز نشد؛ دستی: تنظیمات ← برنامه‌ها ← BrawlDNS ← باتری ← بدون محدودیت"
            )
        }
        binding.buttonPrivateDns.setOnClickListener {
            val privateDns = Intent("android.settings.PRIVATE_DNS_SETTINGS")
            if (!openIntentOrFalse(privateDns)) {
                openIntent(
                    Intent(Settings.ACTION_WIFI_SETTINGS),
                    "تنظیمات ← اتصال‌ها ← Private DNS ← Off"
                )
            }
        }
        binding.buttonAlwaysOn.setOnClickListener {
            openIntent(
                Intent("android.settings.VPN_SETTINGS"),
                "تنظیمات ← اتصال‌ها ← VPN ← چرخ‌دنده کنار BrawlDNS ← روشن‌بودن همیشگی (Always-on)"
            )
        }
        binding.buttonUnknownSources.setOnClickListener {
            if (Build.VERSION.SDK_INT >= Build.VERSION_CODES.O) {
                openIntent(Intent(Settings.ACTION_MANAGE_UNKNOWN_APP_SOURCES).apply {
                    data = Uri.parse("package:$packageName")
                }, "تنظیمات ← حریم خصوصی ← دسترسی ویژه ← نصب برنامه ناشناس")
            } else {
                openIntent(
                    Intent(Settings.ACTION_SECURITY_SETTINGS),
                    "تنظیمات ← امنیت ← منابع ناشناس"
                )
            }
        }
    }

    private fun openIntentOrFalse(intent: Intent): Boolean = try {
        startActivity(intent)
        true
    } catch (e: Exception) {
        false
    }

    private fun openIntent(intent: Intent, fallbackMsg: String) {
        if (!openIntentOrFalse(intent)) {
            Toast.makeText(this, fallbackMsg, Toast.LENGTH_LONG).show()
        }
    }
}
