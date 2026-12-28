package com.brawldns.panel;

import java.util.ArrayList;
import java.util.List;

/**
 * Every gaming DNS worth trying for Brawl Stars, from Iran and abroad.
 * Sources (Dec 2026): Zoomit gaming DNS guide, Kaliboys, DevToolLab/FastestVPN
 * global lists, and the Null's Proxy project (foreign Supercell smart-DNS).
 *
 * mode NULLS: Supercell domains -> dns.nullsproxy.com over TCP/53 (UDP is
 *             disabled there), everything else -> Cloudflare fall-back.
 * mode UDP:   plain DNS forwarding to primary, then secondary on failure.
 */
public class DnsProfiles {

    public static class Profile {
        public final String key;
        public final String name;
        public final String desc;
        public final String primary;    // empty for NULLS (hostname resolved at runtime)
        public final String secondary;
        public final String mode;       // "UDP" or "NULLS"

        Profile(String key, String name, String desc, String primary, String secondary, String mode) {
            this.key = key; this.name = name; this.desc = desc;
            this.primary = primary; this.secondary = secondary; this.mode = mode;
        }

        public String ipLine() {
            if ("NULLS".equals(mode)) return "dns.nullsproxy.com  (TCP) + 1.1.1.1";
            return primary + " / " + secondary;
        }
    }

    public static List<Profile> all() {
        List<Profile> list = new ArrayList<>();

        // ---- foreign Supercell smart-DNS (the GitHub method) ----
        list.add(new Profile("NULLS", "Null's Proxy — خارجی‌ها",
                "مخصوص بازی‌های سوپرسل؛ دامنه‌های بازی از پروکسی سوئیس رد می‌شن",
                "", "1.1.1.1", "NULLS"));

        // ---- Iran gaming DNS ----
        list.add(new Profile("ELECTRO", "الکترو — ایران",
                "محبوب‌ترین DNS گیمینگ ایران؛ رفع گیر کردن روی ۲۰٪",
                "78.157.42.100", "78.157.42.101", "UDP"));
        list.add(new Profile("XODNS", "XoDNS — ایران",
                "DNS هوشمند بازی؛ توجه: آی‌پی‌ات باید توی پنل XoDNS ثبت شده باشه",
                "85.208.255.182", "85.208.255.71", "UDP"));
        list.add(new Profile("DNS403", "۴۰۳ آنلاین — ایران",
                "فقط روی اینترنت داخل ایران کار می‌کنه",
                "10.202.10.202", "10.202.10.102", "UDP"));
        list.add(new Profile("RADAR", "رادار گیم — ایران",
                "مخصوص گیمرهای ایرانی؛ فقط داخل ایران",
                "10.202.10.10", "10.202.10.11", "UDP"));
        list.add(new Profile("SHECAN", "شکن — ایران",
                "تحریم‌شکن قدیمی و پایدار",
                "178.22.122.100", "185.51.200.2", "UDP"));
        list.add(new Profile("BEGZAR", "بگذر — ایران",
                "گزینه مکمل رفع تحریم بازی‌ها",
                "185.55.226.26", "185.55.225.25", "UDP"));

        // ---- global public DNS (fast everywhere, best outside Iran) ----
        list.add(new Profile("CLOUDFLARE", "Cloudflare — جهانی",
                "سریع‌ترین DNS عمومی در بیشتر تست‌ها",
                "1.1.1.1", "1.0.0.1", "UDP"));
        list.add(new Profile("GOOGLE", "Google — جهانی",
                "پایدارترین برای دانلود و آپدیت بازی",
                "8.8.8.8", "8.8.4.4", "UDP"));
        list.add(new Profile("QUAD9", "Quad9 — جهانی/اروپا",
                "در اروپا معمولاً سریع‌ترین پاسخ رو داره",
                "9.9.9.9", "149.112.112.112", "UDP"));
        list.add(new Profile("OPENDNS", "OpenDNS — جهانی",
                "Cisco؛ پایدار و قدیمی",
                "208.67.222.222", "208.67.220.220", "UDP"));
        list.add(new Profile("ADGUARD", "AdGuard — جهانی",
                "بلاک تبلیغات روی کل گوشی",
                "94.140.14.14", "94.140.15.15", "UDP"));

        return list;
    }

    public static Profile find(String key) {
        for (Profile p : all()) {
            if (p.key.equals(key)) return p;
        }
        return all().get(0);
    }
}
