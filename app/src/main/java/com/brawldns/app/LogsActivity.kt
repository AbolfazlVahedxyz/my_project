package com.brawldns.app

import android.content.Intent
import android.os.Bundle
import android.os.Handler
import android.os.Looper
import androidx.appcompat.app.AppCompatActivity
import com.brawldns.app.databinding.ActivityLogsBinding

/**
 * Live DNS query log viewer (v26 diagnostics). Every line now shows which
 * transport answered (udp/tcp/doh/dot/cache) with its rcode, failed
 * queries list the per-leg causes (timeout/SERVFAIL/conn-fail/...), and a
 * headline at the top names WHERE the problem is (port-53 blocked, ISP
 * hijack SERVFAILs, no DNS path at all...). One tap shares the complete
 * text report — far easier to diagnose than a screenshot. Auto-refreshes
 * while open so results can be watched live.
 */
class LogsActivity : AppCompatActivity() {

    private lateinit var binding: ActivityLogsBinding
    private val handler = Handler(Looper.getMainLooper())
    private val ticker = object : Runnable {
        override fun run() {
            refresh()
            handler.postDelayed(this, 2500)
        }
    }

    override fun onCreate(savedInstanceState: Bundle?) {
        super.onCreate(savedInstanceState)
        binding = ActivityLogsBinding.inflate(layoutInflater)
        setContentView(binding.root)
        binding.buttonClearLogs.setOnClickListener {
            VpnState.clearLog()
            DiagLog.clear()
            refresh()
        }
        binding.buttonShareDiag.setOnClickListener { shareDiagnostics() }
        refresh()
    }

    override fun onResume() {
        super.onResume()
        refresh()
        handler.removeCallbacks(ticker)
        handler.postDelayed(ticker, 2500)
    }

    override fun onPause() {
        handler.removeCallbacks(ticker)
        super.onPause()
    }

    private fun shareDiagnostics() {
        val intent = Intent(Intent.ACTION_SEND).apply {
            type = "text/plain"
            putExtra(Intent.EXTRA_TEXT, DiagReport.buildFull(this@LogsActivity))
        }
        startActivity(Intent.createChooser(intent, getString(R.string.lag_share_title)))
    }

    private fun refresh() {
        val entries = VpnState.snapshot()
        val s = DiagAnalyzer.analyze(entries)
        binding.textDiagSummary.text = headlineText(s) + "\n" + statsLine(s)
        if (entries.isEmpty()) {
            binding.textLogs.text = getString(R.string.no_logs)
            return
        }
        binding.textLogs.text = entries.joinToString("\n") { DiagReport.formatEntry(it) }
    }

    private fun headlineText(s: DiagAnalyzer.Summary): String = getString(
        when (s.headline) {
            DiagAnalyzer.Headline.NOT_ENOUGH_DATA -> R.string.diag_h_none
            DiagAnalyzer.Headline.HEALTHY -> R.string.diag_h_healthy
            DiagAnalyzer.Headline.HIJACK_SERVFAIL -> R.string.diag_h_hijack
            DiagAnalyzer.Headline.PORT53_BLOCKED -> R.string.diag_h_port53
            DiagAnalyzer.Headline.ALL_TRANSPORTS_DEAD -> R.string.diag_h_alldead
            DiagAnalyzer.Headline.PARTIAL_FAILURES -> R.string.diag_h_partial
        }
    )

    private fun statsLine(s: DiagAnalyzer.Summary): String {
        val wins = listOf("udp", "tcp", "doh", "dot", "cache")
            .joinToString(" ") { "$it=${s.wins[it] ?: 0}" }
        val base = "OK ${s.okCount} · FAIL ${s.total - s.okCount} · blocked ${s.blockedCount} · via $wins"
        val topFail = s.failOutcomes.entries.maxByOrNull { it.value }
        return if (topFail != null) "$base · top-fail ${topFail.key} ×${topFail.value}" else base
    }
}
