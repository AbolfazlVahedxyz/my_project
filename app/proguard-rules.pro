# BrawlDNS release rules (minifyEnabled=true in v10).
# App code is referenced from AndroidManifest, so R8 keeps it; these rules
# only guard platform entry points against over-aggressive shrinking.

# VPN service + activities are instantiated reflectively by Android.
-keep class com.brawldns.app.DnsVpnService { *; }
-keep class com.brawldns.app.MainActivity { *; }
-keep class com.brawldns.app.LogsActivity { *; }
-keep class com.brawldns.app.HelpActivity { *; }

# Parcelable / enum constants used by reflection
-keepclassmembers enum * {
    public static **[] values();
    public static ** valueOf(java.lang.String);
}

# v18: WireGuard tunnel library (GoBackend JNI entry points + its
# VpnService are reached from native code / the manifest merger).
-keep class com.wireguard.android.backend.GoBackend { *; }
-keep class com.wireguard.android.backend.GoBackend$VpnService { *; }
-keep class com.wireguard.crypto.Key { *; }
-keep class com.wireguard.crypto.KeyPair { *; }
-keepclasseswithmembernames class * {
    native <methods>;
}
