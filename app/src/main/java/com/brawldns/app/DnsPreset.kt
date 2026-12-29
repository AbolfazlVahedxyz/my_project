package com.brawldns.app

/** Connection mode for forwarded queries (Agent B3 UDP/DoH, B7 DoT in v11). */
enum class DnsMode { UDP, DOH, DOT }

/**
 * A selectable upstream resolver (Agent E - research: Intra "preset servers",
 * Nebulo "preset list of privacy-respecting DNS servers", Cloudflare 1.1.1.1
 * simple picker). Original catalog, no copied assets/code.
 *
 * @param dohUrl RFC 8484 endpoint, or null when the provider has no known
 *               public DoH endpoint (then DoH mode falls back to UDP).
 */
data class DnsPreset(
    val id: String,
    val name: String,
    val ip: String,
    val secondaryIp: String? = null,
    val dohUrl: String? = null,
    /** DNS-over-TLS hostname (port 853) for v11 Dot mode, or null if unsupported. */
    val dotHost: String? = null,
    val category: String,
    val note: String
) {
    val label: String get() = "$name ($ip)"
}

/** Preset catalog. Order matters: index 0 is the default (Shecan, as before). */
object DnsPresets {
    val ALL: List<DnsPreset> = listOf(
        DnsPreset(
            id = "shecan",
            name = "شکن Shecan",
            ip = "178.22.122.100",
            secondaryIp = "178.22.122.101",
            dohUrl = null,
            category = "بازی • ایران",
            note = "پیش‌فرض بازی Brawl Stars"
        ),
        DnsPreset(
            id = "electro",
            name = "الکترو Electro",
            ip = "78.157.42.100",
            secondaryIp = "78.157.42.101",
            dohUrl = null,
            category = "بازی • ایران",
            note = "مخصوص گیمینگ"
        ),
        DnsPreset(
            id = "begzar",
            name = "بگذر Begzar",
            ip = "185.55.226.26",
            dohUrl = null,
            category = "ایران",
            note = "DNS ایرانی"
        ),
        DnsPreset(
            id = "radar",
            name = "رادار Radar",
            ip = "10.202.10.202",
            dohUrl = null,
            category = "بازی • ایران",
            note = "سرور داخلی رادار"
        ),
        DnsPreset(
            id = "cloudflare",
            name = "Cloudflare",
            ip = "1.1.1.1",
            secondaryIp = "1.0.0.1",
            dohUrl = "https://cloudflare-dns.com/dns-query",
            dotHost = "one.one.one.one",
            category = "سرعت جهانی • DoH",
            note = "سریع‌ترین DNS عمومی"
        ),
        DnsPreset(
            id = "google",
            name = "Google",
            ip = "8.8.8.8",
            secondaryIp = "8.8.4.4",
            dohUrl = "https://dns.google/dns-query",
            dotHost = "dns.google",
            category = "سرعت جهانی • DoH",
            note = "8.8.8.8"
        ),
        DnsPreset(
            id = "quad9",
            name = "Quad9",
            ip = "9.9.9.9",
            secondaryIp = "149.112.112.112",
            dohUrl = "https://dns.quad9.net/dns-query",
            dotHost = "dns.quad9.net",
            category = "حریم خصوصی • DoH",
            note = "بدون ثبت لاگ، بلاک بدافزار"
        ),
        DnsPreset(
            id = "adguard",
            name = "AdGuard",
            ip = "94.140.14.14",
            secondaryIp = "94.140.15.15",
            dohUrl = "https://dns.adguard-dns.com/dns-query",
            dotHost = "dns.adguard-dns.com",
            category = "بلاک تبلیغات • DoH",
            note = "فیلتر تبلیغات در سطح DNS"
        )
    )

    fun byId(id: String?): DnsPreset? = ALL.firstOrNull { it.id == id }
    fun byIp(ip: String?): DnsPreset? = ALL.firstOrNull { it.ip == ip }
}

/** Small pure helpers (unit-tested on the JVM). */
object IpChecks {
    fun isValidIpv4(s: String?): Boolean {
        if (s.isNullOrBlank()) return false
        val parts = s.trim().split('.')
        if (parts.size != 4) return false
        return parts.all { p ->
            p.isNotEmpty() && p.length <= 3 && p.all { it.isDigit() } &&
                (p.length == 1 || p[0] != '0') &&
                (p.toIntOrNull()?.let { it in 0..255 } == true)
        }
    }
}
