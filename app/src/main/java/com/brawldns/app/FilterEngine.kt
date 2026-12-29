package com.brawldns.app

/**
 * On-device ad/tracker domain filter (Agent B4).
 *
 * Concept inspired by personalDNSfilter / Nebulo blocklists (local,
 * suffix-matched domain filtering, answers served locally) - this is an
 * original, small built-in list of well-known ad-serving suffixes written
 * for BrawlDNS. It runs fully on-device: no query leaves the phone.
 */
object FilterEngine {

    private val BLOCKED_SUFFIXES: Set<String> = setOf(
        "googleads.g.doubleclick.net",
        "doubleclick.net",
        "googlesyndication.com",
        "googleadservices.com",
        "google-analytics.com",
        "googletagmanager.com",
        "googletagservices.com",
        "adservice.google.com",
        "adservice.google.co.uk",
        "ads.youtube.com",
        "pagead2.googlesyndication.com",
        "tpc.googlesyndication.com",
        "amazon-adsystem.com",
        "adsystem.amazon.com",
        "s.amazon-adsystem.com",
        "static.amazon-adsystem.com",
        "c.amazon-adsystem.com",
        "ads.yahoo.com",
        "analytics.yahoo.com",
        "ad-assets.yahoo.com",
        "advertising.microsoft.com",
        "bat.bing.com",
        "c.bing.com",
        "clarity.ms", // Microsoft Clarity tracking (exact-ish suffix match is fine)
        "ads.facebook.com",
        "connect.facebook.net",
        "an.facebook.com",
        "graph.facebook.com/ads",
        "ads.twitter.com",
        "analytics.twitter.com",
        "t.co/ads",
        "ads.tiktok.com",
        "analytics.tiktok.com",
        "ad.netease.com",
        "ads.smartnetwork.matrix.com",
        "scorecardresearch.com",
        "b.scorecardresearch.com",
        "c2.scorecardresearch.com",
        "imatag.com",
        "ads.pubmatic.com",
        "publisher.pubmatic.com",
        "adservice.pubmatic.com",
        "adnxs.com",
        "secure.adnxs.com",
        "ib.adnxs.com",
        "ads.rubiconproject.com",
        "rubiconproject.com",
        "fastlane.rubiconproject.com",
        "ads.criteo.com",
        "static.criteo.net",
        "sslwidget.criteo.com",
        "outbrain.com",
        "ads.outbrain.com",
        "taboola.com",
        "cdn.taboola.com",
        "adtechus.com",
        "adsrvr.org",
        "adnxs-simple.com",
        "ads.moatads.com",
        "measurmentapi.moatads.com",
        "t.moatads.com",
        "analytics.google.com",
        "stats.google-analytics.com",
        "ssl.google-analytics.com",
        "www.google-analytics.com",
        "metrica.yandex.com",
        "mc.yandex.com",
        "metrics.yandex.com",
        "an.yandex.ru",
        "ads.yandex.com",
        "adfox.yandex.ru"
    )

    /**
     * True when [name] equals a blocked suffix or is a subdomain of one.
     * Case-insensitive and trailing-dot tolerant.
     */
    fun isBlocked(name: String?): Boolean {
        if (name.isNullOrBlank()) return false
        val n = name.trim().lowercase().trimEnd('.')
        if (n.isEmpty()) return false
        // Exact or subdomain (".suffix") match. A plain endsWith(suffix)
        // would wrongly block e.g. "notdoubleclick.net".
        for (suffix in BLOCKED_SUFFIXES) {
            if (n == suffix || n.endsWith(".$suffix")) return true
        }
        return false
    }

    /** Number of built-in rules (shown in UI/docs, unit-tested). */
    val ruleCount: Int get() = BLOCKED_SUFFIXES.size
}
