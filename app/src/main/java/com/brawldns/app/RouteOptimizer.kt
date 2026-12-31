package com.brawldns.app

/**
 * v16 continuous game-route optimizer (pure JVM logic, unit-tested).
 *
 * v12 steering picked an endpoint from ONE TCP-connect sample per query and
 * forgot everything. This optimizer instead keeps a rolling reliability
 * picture per candidate endpoint IP across the whole session:
 *
 *  - every probe round updates an EWMA of connect RTT and success counts;
 *  - an endpoint's score is its expected cost including retries:
 *    `ewmaMs * probes / successes` — an endpoint that answers fast but
 *    fails half the time scores worse than a slightly slower solid one;
 *  - the current best only changes when a challenger beats it by a margin
 *    ([HYSTERESIS]) so answers don't flap between IPs minute to minute;
 *  - the first IP the user's own resolver returned is remembered as the
 *    baseline, so the UI can show an honest before/after ("default DNS
 *    would have given X ms; the optimizer picked Y ms").
 *
 * Threading: all public methods synchronize on the optimizer instance;
 * the service calls it from its probe loop and from DNS worker threads.
 */
class RouteOptimizer {

    class Endpoint(val ip: String) {
        var probes: Int = 0
        var successes: Int = 0
        var ewmaMs: Double = 0.0
        var lastMs: Long = -1L
        var lastSeenMs: Long = 0L

        val successRate: Double
            get() = if (probes > 0) successes.toDouble() / probes.toDouble() else 0.0

        /** Expected cost including retries; +Inf until the first success. */
        val score: Double
            get() = if (successes == 0 || ewmaMs <= 0.0) {
                Double.POSITIVE_INFINITY
            } else {
                ewmaMs * probes.toDouble() / successes.toDouble()
            }

        fun record(ms: Long?, nowMs: Long, alpha: Double = ALPHA) {
            probes++
            lastSeenMs = nowMs
            if (ms != null && ms >= 0) {
                successes++
                lastMs = ms
                ewmaMs = if (successes == 1) ms.toDouble() else ewmaMs * (1.0 - alpha) + ms * alpha
            }
        }
    }

    class HostState(val host: String) {
        val endpoints = LinkedHashMap<String, Endpoint>()
        var currentBestIp: String? = null
        var baselineIp: String? = null

        fun endpoint(ip: String): Endpoint = endpoints.getOrPut(ip) { Endpoint(ip) }

        /** Remember the resolver's default pick once (the "before" number). */
        fun noteBaseline(ip: String?) {
            if (baselineIp == null && !ip.isNullOrBlank()) baselineIp = ip
        }

        fun bestEndpoint(): Endpoint? =
            endpoints.values.filter { it.successes > 0 }.minByOrNull { it.score }

        fun baselineEndpoint(): Endpoint? = baselineIp?.let { endpoints[it] }

        /**
         * Current best with anti-flapping hysteresis: switch away from the
         * incumbent only when the challenger is at least [margin] better.
         * Returns null when nothing has ever answered.
         */
        fun pickBest(margin: Double = HYSTERESIS): String? {
            val top = bestEndpoint() ?: return null
            val curIp = currentBestIp
            val cur = curIp?.let { endpoints[it] }
            if (cur != null && cur.successes > 0 && top.ip != cur.ip &&
                top.score >= cur.score * (1.0 - margin)
            ) {
                return cur.ip
            }
            currentBestIp = top.ip
            return top.ip
        }
    }

    private val hosts = HashMap<String, HostState>()

    @Synchronized
    fun stateFor(host: String): HostState =
        hosts.getOrPut(host.lowercase()) { HostState(host.lowercase()) }

    /** Live state or null when the host was never optimized. */
    @Synchronized
    fun peek(host: String): HostState? = hosts[host.lowercase()]

    @Synchronized
    fun record(host: String, ip: String, ms: Long?, nowMs: Long) {
        stateFor(host).endpoint(ip).record(ms, nowMs)
    }

    @Synchronized
    fun bestFor(host: String): String? = peek(host)?.pickBest()

    @Synchronized
    fun clear() = hosts.clear()

    companion object {
        const val ALPHA = 0.4
        const val HYSTERESIS = 0.15

        /** Union of candidate IPs from several resolver answers, order-stable, capped. */
        fun unionCandidates(answers: List<List<String>>, cap: Int = 8): List<String> {
            val seen = LinkedHashSet<String>()
            for (answer in answers) {
                for (ip in answer) {
                    val clean = ip.trim()
                    if (clean.isNotEmpty()) seen.add(clean)
                    if (seen.size >= cap) return seen.toList()
                }
            }
            return seen.toList()
        }

    }
}
