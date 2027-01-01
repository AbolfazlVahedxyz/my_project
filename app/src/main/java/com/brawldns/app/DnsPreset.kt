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
            secondaryIp = "185.51.200.2",
            dohUrl = "https://free.shecan.ir/dns-query",
            dotHost = "free.shecan.ir",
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
            secondaryIp = "185.55.225.25",
            dohUrl = null,
            category = "ایران",
            note = "DNS ایرانی"
        ),
        DnsPreset(
            id = "dns403",
            name = "۴۰۳ آنلاین 403",
            ip = "10.202.10.202",
            secondaryIp = "10.202.10.102",
            dohUrl = "https://dns.403.online/dns-query",
            dotHost = "dns.403.online",
            category = "ایران • رفع تحریم",
            note = "فقط داخل ایران؛ DoH و DoT دارد"
        ),
        DnsPreset(
            id = "radar",
            name = "رادار گیم Radar",
            ip = "10.202.10.10",
            secondaryIp = "10.202.10.11",
            dohUrl = null,
            category = "بازی • ایران",
            note = "مخصوص گیمرها؛ فقط داخل ایران"
        ),
        DnsPreset(
            id = "xodns",
            name = "XoDNS",
            ip = "85.208.255.182",
            secondaryIp = "85.208.255.71",
            dohUrl = null,
            category = "بازی • ایران",
            note = "نیاز به ثبت IP در پنل XoDNS"
        ),
        DnsPreset(
            id = "zeus",
            name = "زئوس Zeus",
            ip = "37.32.5.60",
            secondaryIp = "37.32.5.61",
            dohUrl = null,
            category = "بازی • ایران",
            note = "تحریم‌شکن گیمینگ ایرانی"
        ),
        DnsPreset(
            id = "shelter",
            name = "شلتر Shelter",
            ip = "94.103.125.157",
            secondaryIp = "94.103.125.158",
            dohUrl = null,
            category = "بازی • ایران",
            note = "روی بعضی ISPها جواب می‌دهد"
        ),
        DnsPreset(
            id = "electro_new",
            name = "الکترو جدید Electro",
            ip = "78.157.108.21",
            secondaryIp = "78.157.108.22",
            dohUrl = null,
            category = "بازی • ایران",
            note = "مجموعهٔ جدید الکترو؛ پینگ پایدار"
        ),
        DnsPreset(
            id = "vanilla",
            name = "وانیلا Vanilla",
            ip = "10.139.177.21",
            secondaryIp = "10.139.177.22",
            dohUrl = null,
            category = "ایران • رفع تحریم",
            note = "فقط داخل ایران"
        ),
        DnsPreset(
            id = "lagzero",
            name = "لگ‌زیرو LagZero",
            ip = "95.38.132.152",
            secondaryIp = "95.38.132.153",
            dohUrl = null,
            category = "بازی • ایران",
            note = "DNS گیمینگ لگ‌زیرو"
        ),
        DnsPreset(
            id = "shelter1",
            name = "شلتر ۱ Shelter",
            ip = "91.92.249.227",
            secondaryIp = "94.156.71.115",
            dohUrl = null,
            category = "بازی • ایران",
            note = "ست اول شلتر (گیم‌رنتر)"
        ),
        DnsPreset(
            id = "shelter2",
            name = "شلتر ۲ Shelter",
            ip = "91.92.245.189",
            secondaryIp = "91.92.255.40",
            dohUrl = null,
            category = "بازی • ایران",
            note = "ست دوم شلتر (گیم‌رنتر)"
        ),
        DnsPreset(
            id = "shelter3",
            name = "شلتر ۳ Shelter",
            ip = "94.156.66.16",
            secondaryIp = "94.156.66.26",
            dohUrl = null,
            category = "بازی • ایران",
            note = "ست سوم شلتر (گیم‌رنتر)"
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

    /**
     * v21: Iranian anti-sanction resolvers. Auto-best prefers the fastest
     * answering resolver from this set, because foreign resolvers' answers
     * inside Iran are often hijacked/filtered by ISPs and never open the
     * game, while these return reachable routes for sanctioned services.
     */
    val IRANIAN_IDS: Set<String> = setOf(
        "shecan", "electro", "electro_new", "begzar", "dns403",
        "radar", "xodns", "zeus", "shelter", "vanilla",
        "lagzero", "shelter1", "shelter2", "shelter3"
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
