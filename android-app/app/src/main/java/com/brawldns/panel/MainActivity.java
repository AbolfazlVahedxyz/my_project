package com.brawldns.panel;

import android.app.Activity;
import android.content.ClipData;
import android.content.ClipboardManager;
import android.content.Context;
import android.content.Intent;
import android.content.SharedPreferences;
import android.graphics.Color;
import android.net.VpnService;
import android.os.Bundle;
import android.view.Gravity;
import android.view.View;
import android.widget.Button;
import android.widget.LinearLayout;
import android.widget.RadioButton;
import android.widget.RadioGroup;
import android.widget.ScrollView;
import android.widget.TextView;
import android.widget.Toast;

import java.util.HashMap;
import java.util.Map;

/**
 * Clean single-screen UI built in code (no fragile layouts):
 *  - every gaming DNS (Iran + global) as a selectable row
 *  - "تست همه" really queries supercell.com through each resolver on this
 *    phone's network, shows ms per row, and auto-selects the fastest working one
 *  - one big Connect button (asks VPN permission, then starts DnsVpnService)
 */
public class MainActivity extends Activity {

    private static final int VPN_REQUEST = 1;
    private static final String PREFS = "brawl_dns_prefs";
    private static final String PREF_PROFILE = "profile";

    private static final int BG = Color.parseColor("#0B1226");
    private static final int CARD = Color.parseColor("#16224D");
    private static final int YELLOW = Color.parseColor("#FFD93B");
    private static final int MUTED = Color.parseColor("#A9B4D8");
    private static final int GREEN = Color.parseColor("#3DDC84");
    private static final int RED = Color.parseColor("#FF5964");

    private TextView statusText;
    private RadioGroup profileGroup;
    private final Map<String, TextView> badges = new HashMap<>();
    private String pendingProfile = "NULLS";
    private boolean testing = false;

    @Override
    protected void onCreate(Bundle savedInstanceState) {
        super.onCreate(savedInstanceState);

        LinearLayout root = new LinearLayout(this);
        root.setOrientation(LinearLayout.VERTICAL);
        root.setBackgroundColor(BG);
        int pad = (int) (20 * getResources().getDisplayMetrics().density);
        root.setPadding(pad, pad, pad, pad);

        TextView title = new TextView(this);
        title.setText("⭐ DNS براول استارز");
        title.setTextColor(YELLOW);
        title.setTextSize(28);
        title.setGravity(Gravity.CENTER);
        root.addView(title);

        TextView sub = new TextView(this);
        sub.setText("همه DNSهای گیمینگ ایران و خارج — یه دکمه بزن وصل شو");
        sub.setTextColor(MUTED);
        sub.setTextSize(15);
        sub.setGravity(Gravity.CENTER);
        root.addView(sub);

        statusText = new TextView(this);
        statusText.setPadding(0, pad, 0, pad);
        statusText.setGravity(Gravity.CENTER);
        statusText.setTextSize(16);
        root.addView(statusText);

        Button testAllBtn = new Button(this);
        testAllBtn.setText("🔍 همه DNSها رو تست کن و سریع‌ترین رو انتخاب کن");
        testAllBtn.setTextSize(16);
        testAllBtn.setOnClickListener(v -> testAll(testAllBtn));
        root.addView(testAllBtn);

        TextView listTitle = new TextView(this);
        listTitle.setText("DNS مورد نظرت رو انتخاب کن:");
        listTitle.setTextColor(Color.WHITE);
        listTitle.setTextSize(18);
        listTitle.setPadding(0, pad, 0, 0);
        root.addView(listTitle);

        profileGroup = new RadioGroup(this);
        String saved = getSharedPreferences(PREFS, MODE_PRIVATE).getString(PREF_PROFILE, "NULLS");
        for (DnsProfiles.Profile p : DnsProfiles.all()) {
            RadioButton rb = new RadioButton(this);
            rb.setId(View.generateViewId());
            rb.setTag(p.key);
            rb.setText(p.name);
            rb.setTextColor(Color.WHITE);
            rb.setTextSize(17);
            if (p.key.equals(saved)) rb.setChecked(true);

            TextView badge = new TextView(this);
            badge.setText("هنوز تست نشده");
            badge.setTextColor(MUTED);
            badge.setTextSize(13);
            badge.setPadding((int) (48 * getResources().getDisplayMetrics().density), 0, 0, 0);

            TextView detail = new TextView(this);
            detail.setText(p.desc + "\n" + p.ipLine());
            detail.setTextColor(MUTED);
            detail.setTextSize(13);
            detail.setPadding((int) (48 * getResources().getDisplayMetrics().density), 0, 0,
                    (int) (10 * getResources().getDisplayMetrics().density));

            profileGroup.addView(rb);
            profileGroup.addView(badge);
            profileGroup.addView(detail);
            badges.put(p.key, badge);
            long savedMs = getSharedPreferences(PREFS, MODE_PRIVATE).getLong("test_" + p.key, -999);
            if (savedMs != -999) {
                if (savedMs >= 0) {
                    badge.setText("✅ جواب داد: " + savedMs + "ms (تست قبلی)");
                    badge.setTextColor(savedMs < 80 ? GREEN : YELLOW);
                } else {
                    badge.setText("❌ جواب نداد (تست قبلی)");
                    badge.setTextColor(RED);
                }
            }
        }
        if (profileGroup.getCheckedRadioButtonId() == View.NO_ID && profileGroup.getChildCount() > 0) {
            ((RadioButton) profileGroup.getChildAt(0)).setChecked(true);
        }
        profileGroup.setOnCheckedChangeListener((group, checkedId) -> {
            View v = group.findViewById(checkedId);
            if (v != null && v.getTag() != null) {
                getSharedPreferences(PREFS, MODE_PRIVATE).edit()
                        .putString(PREF_PROFILE, String.valueOf(v.getTag())).apply();
            }
        });
        root.addView(profileGroup);

        Button connectBtn = new Button(this);
        connectBtn.setText("🚀 وصل شو");
        connectBtn.setTextSize(20);
        connectBtn.setTextColor(Color.parseColor("#3A2400"));
        connectBtn.setBackgroundColor(YELLOW);
        LinearLayout.LayoutParams connectParams = new LinearLayout.LayoutParams(
                LinearLayout.LayoutParams.MATCH_PARENT, LinearLayout.LayoutParams.WRAP_CONTENT);
        connectParams.setMargins(0, pad, 0, 0);
        connectBtn.setLayoutParams(connectParams);
        connectBtn.setOnClickListener(v -> connect());
        root.addView(connectBtn);

        Button disconnectBtn = new Button(this);
        disconnectBtn.setText("قطع شو");
        disconnectBtn.setTextSize(16);
        disconnectBtn.setOnClickListener(v -> {
            stopService(new Intent(this, DnsVpnService.class));
            Toast.makeText(this, "قطع شد", Toast.LENGTH_SHORT).show();
            refreshStatus();
        });
        root.addView(disconnectBtn);

        Button copyBtn = new Button(this);
        copyBtn.setText("📋 کپی DNS انتخاب‌شده — برای تنظیم دستی (بدون اپ)");
        copyBtn.setTextSize(14);
        copyBtn.setOnClickListener(v -> {
            DnsProfiles.Profile prof = DnsProfiles.find(selectedKey());
            ClipboardManager cm = (ClipboardManager) getSystemService(Context.CLIPBOARD_SERVICE);
            if (cm != null) {
                cm.setPrimaryClip(ClipData.newPlainText("dns", manualCopyText(prof)));
                Toast.makeText(this, "کپی شد: " + manualCopyText(prof).split("\n")[0], Toast.LENGTH_LONG).show();
            }
        });
        root.addView(copyBtn);

        TextView note = new TextView(this);
        note.setText("📱 روش کار: DNS رو انتخاب کن ← تست بگیر ← «وصل شو» ← اجازه VPN رو بده ← براول رو باز کن.\n\n"
                + "⚠️ این اپ لودینگ، ورود و پیدا کردن مچ رو درست می‌کنه. لگ وسط فایت از مسیر اینترنته و با DNS حل نمی‌شه (اتصال مچ مستقیمه) — حرف خود سرویس‌های خارجی هم همینه.\n\n"
                + "🇮🇷 رادار و ۴۰۳ فقط روی اینترنت داخل ایران جواب می‌دن؛ بیرون ایران تستشون ❌ می‌شه، طبیعیه.");
        note.setTextColor(MUTED);
        note.setTextSize(14);
        note.setPadding(0, pad, 0, pad);
        root.addView(note);

        ScrollView scroll = new ScrollView(this);
        scroll.setBackgroundColor(BG);
        scroll.addView(root);
        setContentView(scroll);

        refreshStatus();
    }

    private String selectedKey() {
        View v = profileGroup.findViewById(profileGroup.getCheckedRadioButtonId());
        if (v != null && v.getTag() != null) return String.valueOf(v.getTag());
        return "NULLS";
    }

    private void selectProfile(String key) {
        for (int i = 0; i < profileGroup.getChildCount(); i++) {
            View v = profileGroup.getChildAt(i);
            if (v instanceof RadioButton && key.equals(String.valueOf(v.getTag()))) {
                ((RadioButton) v).setChecked(true);
                break;
            }
        }
        getSharedPreferences(PREFS, MODE_PRIVATE).edit().putString(PREF_PROFILE, key).apply();
    }

    private void testAll(Button button) {
        if (testing) return;
        if (DnsVpnService.RUNNING) {
            Toast.makeText(this, "اول قطع شو، بعد تست بگیر", Toast.LENGTH_LONG).show();
            return;
        }
        testing = true;
        button.setEnabled(false);
        button.setText("⏳ در حال تست DNSها...");
        statusText.setText("🔍 دارم هر DNS رو با یه سؤال واقعی از supercell.com تست می‌کنم...");

        new Thread(() -> {
            String bestKey = null;
            long bestMs = Long.MAX_VALUE;
            for (DnsProfiles.Profile p : DnsProfiles.all()) {
                long ms = DnsTester.testProfile(p);
                getSharedPreferences(PREFS, MODE_PRIVATE).edit().putLong("test_" + p.key, ms).apply();
                final String key = p.key;
                final long result = ms;
                runOnUiThread(() -> {
                    TextView badge = badges.get(key);
                    if (badge != null) {
                        if (result >= 0) {
                            badge.setText("✅ جواب داد: " + result + "ms");
                            badge.setTextColor(result < 80 ? GREEN : YELLOW);
                        } else {
                            badge.setText("❌ جواب نداد (روی این اینترنت)");
                            badge.setTextColor(RED);
                        }
                    }
                });
                if (ms >= 0 && ms < bestMs) { bestMs = ms; bestKey = key; }
            }
            final String winner = bestKey;
            final long winnerMs = bestMs;
            runOnUiThread(() -> {
                testing = false;
                button.setEnabled(true);
                button.setText("🔍 همه DNSها رو تست کن و سریع‌ترین رو انتخاب کن");
                if (winner != null) {
                    selectProfile(winner);
                    statusText.setText("🏆 سریع‌ترین روی اینترنت تو: " +
                            DnsProfiles.find(winner).name + " (" + winnerMs + "ms)\nحالا «وصل شو» رو بزن");
                } else {
                    statusText.setText("❌ هیچ DNSـی روی این اینترنت جواب نداد.\nیه اینترنت دیگه (وای‌فای/سیم‌کارت) تست کن.");
                }
            });
        }).start();
    }

    private String manualCopyText(DnsProfiles.Profile p) {
        switch (p.key) {
            case "NULLS": return "dns.nullsproxy.com";
            case "ELECTRO": return "dns.elteam.ir\n78.157.42.100 / 78.157.42.101";
            case "DNS403": return "dns.403.online\n10.202.10.202 / 10.202.10.102";
            case "SHECAN": return "free.shecan.ir\n178.22.122.100 / 185.51.200.2";
            default: return p.ipLine();
        }
    }

    private void connect() {
        pendingProfile = selectedKey();
        Intent prepare = VpnService.prepare(this);
        if (prepare != null) {
            startActivityForResult(prepare, VPN_REQUEST);
        } else {
            startDnsVpn(pendingProfile);
        }
    }

    private void startDnsVpn(String profileKey) {
        Intent intent = new Intent(this, DnsVpnService.class);
        intent.putExtra("profile", profileKey);
        startService(intent);
        Toast.makeText(this, "در حال وصل شدن به " + DnsProfiles.find(profileKey).name + "...",
                Toast.LENGTH_SHORT).show();
        statusText.postDelayed(this::refreshStatus, 900);
    }

    private void refreshStatus() {
        if (DnsVpnService.RUNNING) {
            statusText.setTextColor(GREEN);
            statusText.setText("✅ وصل است — " + DnsVpnService.PROFILE_LABEL + "\nحالا براول استارز رو باز کن 🎮");
        } else {
            statusText.setTextColor(YELLOW);
            statusText.setText("⭕ قطع است — DNS رو انتخاب کن، تست بگیر، وصل شو");
        }
    }

    @Override
    protected void onResume() {
        super.onResume();
        refreshStatus();
    }

    @Override
    protected void onActivityResult(int requestCode, int resultCode, Intent data) {
        super.onActivityResult(requestCode, resultCode, data);
        if (requestCode == VPN_REQUEST) {
            if (resultCode == RESULT_OK) {
                startDnsVpn(pendingProfile);
            } else {
                Toast.makeText(this, "اجازه VPN داده نشد", Toast.LENGTH_LONG).show();
                refreshStatus();
            }
        }
    }
}
