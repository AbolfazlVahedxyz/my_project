package com.brawldns.app

/**
 * Apps the user can exclude from the tunnel (Agent C6, v11), the way premium
 * split-tunnel DNS apps do it: banking/messenger traffic bypasses the local
 * VPN entirely (via `addDisallowedApplication`), so only the game + browser
 * DNS is changed. Packages that are not installed are skipped safely.
 */
object ExcludedApps {

    data class ExcludableApp(val displayName: String, val packageName: String)

    val ALL: List<ExcludableApp> = listOf(
        ExcludableApp("کروم Chrome", "com.android.chrome"),
        ExcludableApp("تلگرام Telegram", "org.telegram.messenger"),
        ExcludableApp("واتس‌اپ WhatsApp", "com.whatsapp"),
        ExcludableApp("اینستاگرام Instagram", "com.instagram.android"),
        ExcludableApp("اسپاتیفای Spotify", "com.spotify.music"),
        ExcludableApp("یوتیوب YouTube", "com.google.android.youtube")
    )
}
