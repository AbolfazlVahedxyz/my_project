package com.brawldns.app

import android.os.Bundle
import androidx.appcompat.app.AppCompatActivity
import com.brawldns.app.databinding.ActivityLogsBinding
import java.text.SimpleDateFormat
import java.util.Date
import java.util.Locale

/** Live DNS query log viewer (Agent C3). Data lives only in memory. */
class LogsActivity : AppCompatActivity() {

    private lateinit var binding: ActivityLogsBinding

    override fun onCreate(savedInstanceState: Bundle?) {
        super.onCreate(savedInstanceState)
        binding = ActivityLogsBinding.inflate(layoutInflater)
        setContentView(binding.root)
        binding.buttonClearLogs.setOnClickListener {
            VpnState.clearLog()
            refresh()
        }
        refresh()
    }

    override fun onResume() {
        super.onResume()
        refresh()
    }

    private fun refresh() {
        val entries = VpnState.snapshot()
        if (entries.isEmpty()) {
            binding.textLogs.text = getString(R.string.no_logs)
            return
        }
        val fmt = SimpleDateFormat("HH:mm:ss", Locale.US)
        val sb = StringBuilder()
        for (e in entries) {
            val status = when {
                e.blocked -> "BLOCKED"
                e.ok -> "OK"
                else -> "FAIL"
            }
            sb.append(fmt.format(Date(e.timeMs)))
                .append("  ")
                .append(VpnState.qtypeName(e.qtype))
                .append("  ")
                .append(if (e.domain.isEmpty()) "(unknown)" else e.domain)
                .append("  [")
                .append(status)
                .append(" ")
                .append(e.latencyMs)
                .append("ms]\n")
        }
        binding.textLogs.text = sb.toString()
    }
}
