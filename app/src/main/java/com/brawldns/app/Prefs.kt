package com.brawldns.app

import android.content.Context

/** SharedPreferences wrapper (Agent C - persisted UI choices). */
object Prefs {

    private const val FILE = "brawldns_prefs"
    private const val KEY_PRESET = "preset_id"
    private const val KEY_CUSTOM_IP = "custom_ip"
    private const val KEY_MODE = "mode"
    private const val KEY_FILTER = "filter_enabled"
    private const val KEY_BOOT = "boot_enabled"
    private const val KEY_AUTOBEST = "auto_best_enabled"
    private const val KEY_FAILOVER = "auto_failover_enabled"
    private const val KEY_PREFETCH = "prefetch_enabled"
    private const val KEY_EXCLUDED = "excluded_packages"
    private const val KEY_BOOST = "boost_enabled"
    private const val KEY_BOOST_GAME = "boost_game_id"

    private fun prefs(ctx: Context) =
        ctx.applicationContext.getSharedPreferences(FILE, Context.MODE_PRIVATE)

    fun getPresetId(ctx: Context): String =
        prefs(ctx).getString(KEY_PRESET, null) ?: DnsPresets.ALL[0].id

    fun setPresetId(ctx: Context, id: String) {
        prefs(ctx).edit().putString(KEY_PRESET, id).apply()
    }

    fun getCustomIp(ctx: Context): String = prefs(ctx).getString(KEY_CUSTOM_IP, "") ?: ""

    fun setCustomIp(ctx: Context, ip: String) {
        prefs(ctx).edit().putString(KEY_CUSTOM_IP, ip.trim()).apply()
    }

    fun getMode(ctx: Context): DnsMode =
        runCatching { DnsMode.valueOf(prefs(ctx).getString(KEY_MODE, DnsMode.UDP.name) ?: DnsMode.UDP.name) }
            .getOrDefault(DnsMode.UDP)

    fun setMode(ctx: Context, mode: DnsMode) {
        prefs(ctx).edit().putString(KEY_MODE, mode.name).apply()
    }

    fun isFilterEnabled(ctx: Context): Boolean = prefs(ctx).getBoolean(KEY_FILTER, true)
    fun setFilterEnabled(ctx: Context, v: Boolean) {
        prefs(ctx).edit().putBoolean(KEY_FILTER, v).apply()
    }

    /** v11: benchmark all presets on connect and pick the fastest responder. */
    fun isAutoBestEnabled(ctx: Context): Boolean = prefs(ctx).getBoolean(KEY_AUTOBEST, true)
    fun setAutoBestEnabled(ctx: Context, v: Boolean) {
        prefs(ctx).edit().putBoolean(KEY_AUTOBEST, v).apply()
    }

    /** v11: watchdog switches server automatically after repeated probe failures. */
    fun isFailoverEnabled(ctx: Context): Boolean = prefs(ctx).getBoolean(KEY_FAILOVER, true)
    fun setFailoverEnabled(ctx: Context, v: Boolean) {
        prefs(ctx).edit().putBoolean(KEY_FAILOVER, v).apply()
    }

    /** v11: warm the DNS cache with game/service domains right after connect. */
    fun isPrefetchEnabled(ctx: Context): Boolean = prefs(ctx).getBoolean(KEY_PREFETCH, true)
    fun setPrefetchEnabled(ctx: Context, v: Boolean) {
        prefs(ctx).edit().putBoolean(KEY_PREFETCH, v).apply()
    }

    /** v11: packages excluded from the tunnel (split tunnel). */
    fun getExcludedPackages(ctx: Context): Set<String> =
        prefs(ctx).getStringSet(KEY_EXCLUDED, emptySet()) ?: emptySet()

    fun setExcludedPackages(ctx: Context, pkgs: Set<String>) {
        prefs(ctx).edit().putStringSet(KEY_EXCLUDED, pkgs).apply()
    }

    fun isBootEnabled(ctx: Context): Boolean = prefs(ctx).getBoolean(KEY_BOOT, false)
    fun setBootEnabled(ctx: Context, v: Boolean) {
        prefs(ctx).edit().putBoolean(KEY_BOOT, v).apply()
    }

    /** v12 Game Boost: endpoint steering for the selected game's hosts. */
    fun isBoostEnabled(ctx: Context): Boolean = prefs(ctx).getBoolean(KEY_BOOST, false)

    fun setBoostEnabled(ctx: Context, v: Boolean) {
        prefs(ctx).edit().putBoolean(KEY_BOOST, v).apply()
    }

    fun getBoostGameId(ctx: Context): String =
        prefs(ctx).getString(KEY_BOOST_GAME, null) ?: "brawlstars"

    fun setBoostGameId(ctx: Context, id: String) {
        prefs(ctx).edit().putString(KEY_BOOST_GAME, id).apply()
    }

    /** Effective upstream for the service: custom IP wins over the preset. */
    fun effectivePreset(ctx: Context): DnsPreset? {
        val custom = getCustomIp(ctx)
        if (IpChecks.isValidIpv4(custom)) {
            return DnsPreset(
                id = "custom",
                name = "دلخواه Custom",
                ip = custom.trim(),
                dohUrl = null,
                category = "دلخواه",
                note = custom.trim()
            )
        }
        return DnsPresets.byId(getPresetId(ctx)) ?: DnsPresets.ALL[0]
    }
}
