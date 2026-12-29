package com.brawldns.app

/**
 * Games known to the v12 Game Boost mode (Agent C4).
 *
 * Each entry lists the game's package and the domain suffixes whose DNS
 * answers get endpoint steering inside [DnsVpnService]: for those hosts the
 * booster probes every candidate A endpoint with a real TCP connect and
 * answers with the fastest reachable IP, so the game starts against the
 * best edge instead of whichever IP the resolver happened to return first.
 *
 * Brawl Stars is the primary (dedicated) target; the others share the same
 * mechanism for their publisher domains.
 */
data class GameEntry(
    val id: String,
    val displayName: String,
    val packageName: String,
    val domainSuffixes: List<String>,
    /** Hosts resolved + steered eagerly right after boost connects. */
    val warmHosts: List<String>
)

object GameCatalog {

    val ALL: List<GameEntry> = listOf(
        GameEntry(
            id = "brawlstars",
            displayName = "Brawl Stars",
            packageName = "com.supercell.brawlstars",
            domainSuffixes = listOf("supercell.com"),
            warmHosts = listOf("supercell.com", "id.supercell.com")
        ),
        GameEntry(
            id = "clashroyale",
            displayName = "Clash Royale",
            packageName = "com.supercell.clashroyale",
            domainSuffixes = listOf("supercell.com"),
            warmHosts = listOf("supercell.com", "id.supercell.com")
        ),
        GameEntry(
            id = "clashofclans",
            displayName = "Clash of Clans",
            packageName = "com.supercell.clashofclans",
            domainSuffixes = listOf("supercell.com"),
            warmHosts = listOf("supercell.com", "id.supercell.com")
        ),
        GameEntry(
            id = "pubgm",
            displayName = "PUBG Mobile",
            packageName = "com.tencent.ig",
            domainSuffixes = listOf("pubgmobile.com", "gtimg.com"),
            warmHosts = listOf("pubgmobile.com")
        ),
        GameEntry(
            id = "freefire",
            displayName = "Free Fire",
            packageName = "com.dts.freefireth",
            domainSuffixes = listOf("garena.com"),
            warmHosts = listOf("garena.com")
        ),
        GameEntry(
            id = "codm",
            displayName = "COD Mobile",
            packageName = "com.activision.callofduty.shooter",
            domainSuffixes = listOf("activision.com"),
            warmHosts = listOf("activision.com")
        )
    )

    fun byId(id: String): GameEntry? = ALL.firstOrNull { it.id == id }

    fun byPackage(pkg: String): GameEntry? = ALL.firstOrNull { it.packageName == pkg }

    /** True when [fqdn] is [game]'s own suffix host or any of its subdomains. */
    fun matches(game: GameEntry, fqdn: String): Boolean {
        val name = fqdn.trimEnd('.').lowercase()
        return game.domainSuffixes.any { suffix ->
            name == suffix || name.endsWith(".$suffix")
        }
    }

    /**
     * Pick the winning endpoint from connect-probe results (ip -> ms, null =
     * probe failed). Returns the fastest reachable ip, or null when every
     * probe failed (caller then keeps the resolver's original answer).
     */
    fun pickBest(results: Map<String, Long?>): String? =
        results.entries
            .filter { it.value != null }
            .minByOrNull { it.value!! }
            ?.key
}
