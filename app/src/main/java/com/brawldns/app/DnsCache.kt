package com.brawldns.app

/**
 * In-memory DNS cache (Agent B6, v11).
 *
 * Concept from Nebulo/Intra ("customizable in-memory DNS cache"): repeated
 * lookups — games re-resolve lobby/CDN hostnames constantly — are answered
 * locally until the smallest TTL in the answer expires, so matchmaking and
 * login never wait for a slow upstream round-trip. The transaction ID is
 * rewritten per hit because every query has its own.
 *
 * Pure JVM logic (clock injected) so it is unit-testable without Android.
 */
class DnsCache(
    private val maxEntries: Int = 256,
    private val nowMs: () -> Long = { System.currentTimeMillis() }
) {

    private data class Entry(val payload: ByteArray, val expiresAtMs: Long)

    // access-order LinkedHashMap doubles as the LRU eviction queue.
    private val map = LinkedHashMap<String, Entry>(16, 0.75f, true)

    private fun key(name: String, qtype: Int, qclass: Int): String =
        name.trim().trimEnd('.').lowercase() + "|" + qtype + "|" + qclass

    /** Cached answer payload rewritten with [requestId], or null on miss/expiry. */
    @Synchronized
    fun get(name: String, qtype: Int, qclass: Int, requestId: Int): ByteArray? {
        val k = key(name, qtype, qclass)
        val entry = map[k] ?: return null
        if (nowMs() > entry.expiresAtMs) {
            map.remove(k)
            return null
        }
        val out = entry.payload.copyOf()
        out[0] = (requestId ushr 8).toByte()
        out[1] = (requestId and 0xff).toByte()
        return out
    }

    /** Store [payload] for its (capped) minimum answer TTL. No-answer payloads are not cached. */
    @Synchronized
    fun put(name: String, qtype: Int, qclass: Int, payload: ByteArray) {
        val ttlSec = minAnswerTtl(payload) ?: return
        if (ttlSec <= 0) return
        val capped = ttlSec.coerceIn(10, 3600)
        map[key(name, qtype, qclass)] = Entry(payload.copyOf(), nowMs() + capped * 1000L)
        while (map.size > maxEntries) {
            val eldest = map.keys.firstOrNull() ?: break
            map.remove(eldest)
        }
    }

    @Synchronized
    fun clear() = map.clear()

    @Synchronized
    fun size(): Int = map.size

    companion object {
        /** Smallest TTL across all answer RRs, or null when there are no answers. */
        fun minAnswerTtl(payload: ByteArray): Int? {
            val q = DnsPacket.parseQuestion(payload) ?: return null
            if (payload.size < 12) return null
            var offset = q.endOffset
            val ancount = ((payload[6].toInt() and 0xff) shl 8) or (payload[7].toInt() and 0xff)
            var min = Int.MAX_VALUE
            var i = 0
            while (i < ancount) {
                offset = skipName(payload, offset) ?: return if (min == Int.MAX_VALUE) null else min
                if (offset + 10 > payload.size) return if (min == Int.MAX_VALUE) null else min
                val ttl = ((payload[offset + 4].toInt() and 0xff) shl 24) or
                    ((payload[offset + 5].toInt() and 0xff) shl 16) or
                    ((payload[offset + 6].toInt() and 0xff) shl 8) or
                    (payload[offset + 7].toInt() and 0xff)
                val rdlen = ((payload[offset + 8].toInt() and 0xff) shl 8) or
                    (payload[offset + 9].toInt() and 0xff)
                if (ttl in 0..min) min = ttl
                offset += 10 + rdlen
                if (offset > payload.size) return if (min == Int.MAX_VALUE) null else min
                i++
            }
            return if (min == Int.MAX_VALUE) null else min
        }

        /**
         * Offset just past a possibly-compressed NAME at [start] *in the
         * original stream* (that is where the RR fields begin), or null if
         * malformed. We never follow the pointer — for TTL skipping we only
         * need to know where the name ends in this message.
         */
        private fun skipName(p: ByteArray, start: Int): Int? {
            var offset = start
            var steps = 0
            while (true) {
                if (offset >= p.size || ++steps > 128) return null
                val len = p[offset].toInt() and 0xff
                when {
                    len == 0 -> return offset + 1
                    len and 0xC0 == 0xC0 -> return if (offset + 1 < p.size) offset + 2 else null
                    offset + 1 + len > p.size -> return null
                    else -> offset += 1 + len
                }
            }
        }
    }
}
