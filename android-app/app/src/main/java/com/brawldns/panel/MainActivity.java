package com.brawldns.panel;

import android.app.Activity;
import android.content.Intent;
import android.net.VpnService;
import android.os.Bundle;
import android.widget.Button;
import android.widget.RadioGroup;
import android.widget.TextView;
import android.widget.Toast;

public class MainActivity extends Activity {

    private static final int VPN_REQUEST = 1;

    private TextView statusText;
    private RadioGroup profileGroup;
    private String pendingProfile = "NULLS";

    private String selectedProfile() {
        int id = profileGroup.getCheckedRadioButtonId();
        if (id == R.id.rb_electro) return "ELECTRO";
        if (id == R.id.rb_403) return "DNS403";
        if (id == R.id.rb_shecan) return "SHECAN";
        if (id == R.id.rb_cloudflare) return "CLOUDFLARE";
        return "NULLS"; // foreign method by default
    }

    @Override
    protected void onCreate(Bundle savedInstanceState) {
        super.onCreate(savedInstanceState);
        setContentView(R.layout.activity_main);

        statusText = findViewById(R.id.status_text);
        profileGroup = findViewById(R.id.profile_group);
        Button connectBtn = findViewById(R.id.connect_btn);
        Button disconnectBtn = findViewById(R.id.disconnect_btn);

        connectBtn.setOnClickListener(v -> {
            pendingProfile = selectedProfile();
            Intent prepare = VpnService.prepare(this);
            if (prepare != null) {
                startActivityForResult(prepare, VPN_REQUEST);
            } else {
                startDnsVpn(pendingProfile);
            }
        });

        disconnectBtn.setOnClickListener(v -> {
            stopService(new Intent(this, DnsVpnService.class));
            Toast.makeText(this, "قطع شد", Toast.LENGTH_SHORT).show();
            refreshStatus();
        });

        refreshStatus();
    }

    @Override
    protected void onResume() {
        super.onResume();
        refreshStatus();
    }

    private void refreshStatus() {
        if (DnsVpnService.RUNNING) {
            statusText.setText("✅ وصل است — " + DnsVpnService.PROFILE_LABEL + "\nحالا براول استارز رو باز کن 🎮");
        } else {
            statusText.setText("⭕ قطع است — یه DNS انتخاب کن و «وصل شو» رو بزن");
        }
    }

    private void startDnsVpn(String profile) {
        Intent intent = new Intent(this, DnsVpnService.class);
        intent.putExtra("profile", profile);
        startService(intent);
        Toast.makeText(this, "در حال وصل شدن...", Toast.LENGTH_SHORT).show();
        statusText.postDelayed(this::refreshStatus, 800);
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
