package com.brawldns.app

import android.Manifest
import android.content.Intent
import android.content.pm.PackageManager
import android.net.VpnService
import android.os.Build
import android.os.Bundle
import android.widget.ArrayAdapter
import android.widget.Button
import android.widget.Spinner
import android.widget.TextView
import androidx.appcompat.app.AppCompatActivity
import androidx.core.content.ContextCompat
import com.brawldns.app.databinding.ActivityMainBinding

data class DnsPreset(val name: String, val ip: String)

class MainActivity : AppCompatActivity() {

    private lateinit var binding: ActivityMainBinding
    private val presets = listOf(
        DnsPreset("شکن Shecan (۱۷۸.۲۲.۱۲۲.۱۰۰)", "178.22.122.100"),
        DnsPreset("الکترو Electro (۷۸.۱۵۷.۴۲.۱۰۰)", "78.157.42.100"),
        DnsPreset("بگذر Begzar (۱۸۵.۵۵.۲۲۶.۲۶)", "185.55.226.26"),
        DnsPreset("رادار Radar (۱۰.۲۰۲.۱۰.۲۰۲)", "10.202.10.202"),
        DnsPreset("Cloudflare (۱.۱.۱.۱)", "1.1.1.1"),
        DnsPreset("Google (۸.۸.۸.۸)", "8.8.8.8"),
        DnsPreset("Quad9 (۹.۹.۹.۹)", "9.9.9.9")
    )
    private var active = false

    override fun onCreate(savedInstanceState: Bundle?) {
        super.onCreate(savedInstanceState)
        binding = ActivityMainBinding.inflate(layoutInflater)
        setContentView(binding.root)

        val adapter = ArrayAdapter(
            this,
            android.R.layout.simple_spinner_item,
            presets.map { it.name }
        )
        adapter.setDropDownViewResource(android.R.layout.simple_spinner_dropdown_item)
        binding.spinnerDns.adapter = adapter

        binding.buttonToggle.setOnClickListener { toggle() }

        if (Build.VERSION.SDK_INT >= Build.VERSION_CODES.TIRAMISU) {
            if (checkSelfPermission(Manifest.permission.POST_NOTIFICATIONS) != PackageManager.PERMISSION_GRANTED) {
                requestPermissions(arrayOf(Manifest.permission.POST_NOTIFICATIONS), 1)
            }
        }
        updateUi("خاموش")
    }

    private fun toggle() {
        if (active) {
            // Stop the VPN service
            startService(Intent(this, DnsVpnService::class.java).apply {
                action = DnsVpnService.ACTION_STOP
            })
            active = false
            updateUi("خاموش")
            return
        }
        // On first run Android asks the user to approve the VPN connection
        val prepare = VpnService.prepare(this)
        if (prepare != null) {
            startActivityForResult(prepare, 0)
        } else {
            launchVpn()
        }
    }

    @Deprecated("Deprecated in Java")
    override fun onActivityResult(requestCode: Int, resultCode: Int, data: Intent?) {
        super.onActivityResult(requestCode, resultCode, data)
        if (resultCode == RESULT_OK) launchVpn()
    }

    private fun launchVpn() {
        val preset = presets[binding.spinnerDns.selectedItemPosition]
        ContextCompat.startForegroundService(
            this,
            Intent(this, DnsVpnService::class.java).apply {
                putExtra(DnsVpnService.EXTRA_DNS, preset.ip)
            }
        )
        active = true
        updateUi("روشن • ${preset.name}")
    }

    private fun updateUi(status: String) {
        binding.textStatus.text = "وضعیت: $status"
        binding.buttonToggle.text = if (active) "توقف DNS" else "روشن کردن DNS"
    }
}
