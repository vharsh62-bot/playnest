package app.playnest;

import android.app.Activity;
import android.content.Context;
import android.content.Intent;
import android.hardware.display.DisplayManager;
import android.media.MediaRouter;
import android.net.Uri;
import android.net.nsd.NsdManager;
import android.net.nsd.NsdServiceInfo;
import android.os.Bundle;
import android.provider.Settings;
import android.view.Display;
import android.view.View;
import android.view.WindowManager;
import android.webkit.JavascriptInterface;
import android.webkit.ValueCallback;
import android.webkit.WebChromeClient;
import android.webkit.WebResourceRequest;
import android.webkit.WebSettings;
import android.webkit.WebView;
import android.webkit.WebViewClient;
import java.io.ByteArrayOutputStream;
import java.io.InputStream;
import java.util.ArrayList;
import java.util.HashSet;
import java.util.List;
import java.util.Set;

public class MainActivity extends Activity {
    static final String BASE = "https://playnest.app/";
    static final int PICK = 1;
    static final String[] TV_TYPES = {"_googlecast._tcp", "_samsungmsf._tcp", "_airplay._tcp"};
    WebView web;
    ValueCallback<Uri[]> pending;
    NsdManager nsd;
    final Set<String> tvs = new HashSet<String>();
    final List<Finder> finders = new ArrayList<Finder>();

    @Override
    protected void onCreate(Bundle b) {
        super.onCreate(b);
        web = new WebView(this);
        web.setBackgroundColor(0);
        WebSettings s = web.getSettings();
        s.setJavaScriptEnabled(true);
        s.setDomStorageEnabled(true);
        s.setDatabaseEnabled(true);
        s.setAllowFileAccess(false);
        s.setMediaPlaybackRequiresUserGesture(false);
        s.setTextZoom(100);
        web.setWebViewClient(new Nav(this));
        web.setWebChromeClient(new Chrome(this));
        web.addJavascriptInterface(new Bridge(this), "PlaynestApp");
        setContentView(web);
        web.loadDataWithBaseURL(BASE, readAsset("index.html"), "text/html", "utf-8", null);
        try { nsd = (NsdManager) getSystemService(Context.NSD_SERVICE); } catch (Exception e) { nsd = null; }
    }

    String readAsset(String name) {
        InputStream in = null;
        try {
            in = getAssets().open(name);
            ByteArrayOutputStream out = new ByteArrayOutputStream();
            byte[] buf = new byte[16384];
            int n;
            while ((n = in.read(buf)) > 0) out.write(buf, 0, n);
            return out.toString("UTF-8");
        } catch (Exception e) {
            return "<p>Could not load Playnest.</p>";
        } finally {
            try { if (in != null) in.close(); } catch (Exception e) { }
        }
    }

    /* ---------- TV discovery on the Wi-Fi (Chromecast, Samsung, AirPlay) ---------- */
    void startScan() {
        if (nsd == null || !finders.isEmpty()) return;
        for (String t : TV_TYPES) {
            Finder f = new Finder(this);
            try { nsd.discoverServices(t, NsdManager.PROTOCOL_DNS_SD, f); finders.add(f); } catch (Exception e) { }
        }
    }
    void stopScan() {
        if (nsd == null) return;
        for (Finder f : finders) { try { nsd.stopServiceDiscovery(f); } catch (Exception e) { } }
        finders.clear();
        synchronized (tvs) { tvs.clear(); }
    }
    int tvCount() { synchronized (tvs) { return tvs.size(); } }

    /* ---------- is the screen being shown on another display (Smart View / Cast)? ---------- */
    int castState() {
        int n = 0;
        try {
            DisplayManager dm = (DisplayManager) getSystemService(Context.DISPLAY_SERVICE);
            Display[] ds = dm.getDisplays(DisplayManager.DISPLAY_CATEGORY_PRESENTATION);
            if (ds != null) n = ds.length;
        } catch (Exception e) { }
        if (n == 0) {
            try {
                MediaRouter mr = (MediaRouter) getSystemService(Context.MEDIA_ROUTER_SERVICE);
                MediaRouter.RouteInfo r = mr.getSelectedRoute(MediaRouter.ROUTE_TYPE_LIVE_VIDEO);
                if (r != null && r.getPresentationDisplay() != null) n = 1;
            } catch (Exception e) { }
        }
        return n;
    }

    String openCast() {
        Intent[] tries = new Intent[3];
        tries[0] = new Intent().setClassName("com.samsung.android.smartmirroring", "com.samsung.android.smartmirroring.CenterBarLauncher");
        tries[1] = new Intent("android.settings.CAST_SETTINGS");
        tries[2] = new Intent(Settings.ACTION_WIRELESS_SETTINGS);
        String[] names = {"smartview", "cast", "wireless"};
        for (int i = 0; i < tries.length; i++) {
            try {
                tries[i].addFlags(Intent.FLAG_ACTIVITY_NEW_TASK);
                startActivity(tries[i]);
                return names[i];
            } catch (Exception e) { }
        }
        return "";
    }

    @Override
    protected void onActivityResult(int req, int res, Intent data) {
        if (req == PICK && pending != null) {
            pending.onReceiveValue(WebChromeClient.FileChooserParams.parseResult(res, data));
            pending = null;
        }
        super.onActivityResult(req, res, data);
    }

    @Override
    public void onBackPressed() {
        web.evaluateJavascript("(function(){var b=document.querySelector('#app .back');if(b){b.click();return 1}return 0})()", new Back(this));
    }

    @Override
    protected void onPause() { super.onPause(); web.onPause(); stopScan(); }

    @Override
    protected void onResume() { super.onResume(); web.onResume(); startScan(); }

    @Override
    protected void onDestroy() { stopScan(); super.onDestroy(); }

    /* ---------- helpers (named classes, no lambdas) ---------- */
    static class Finder implements NsdManager.DiscoveryListener {
        final MainActivity a;
        Finder(MainActivity a) { this.a = a; }
        public void onStartDiscoveryFailed(String t, int c) { }
        public void onStopDiscoveryFailed(String t, int c) { }
        public void onDiscoveryStarted(String t) { }
        public void onDiscoveryStopped(String t) { }
        public void onServiceFound(NsdServiceInfo i) { synchronized (a.tvs) { a.tvs.add(i.getServiceType() + "|" + i.getServiceName()); } }
        public void onServiceLost(NsdServiceInfo i) { synchronized (a.tvs) { a.tvs.remove(i.getServiceType() + "|" + i.getServiceName()); } }
    }

    static class Back implements ValueCallback<String> {
        final MainActivity a;
        Back(MainActivity a) { this.a = a; }
        public void onReceiveValue(String v) { if (!"1".equals(v)) a.finish(); }
    }

    static class Nav extends WebViewClient {
        final MainActivity a;
        Nav(MainActivity a) { this.a = a; }
        @Override
        public boolean shouldOverrideUrlLoading(WebView v, WebResourceRequest r) {
            Uri u = r.getUrl();
            if (u.toString().startsWith(BASE)) return false;
            try { a.startActivity(new Intent(Intent.ACTION_VIEW, u)); } catch (Exception e) { }
            return true;
        }
    }

    static class Chrome extends WebChromeClient {
        final MainActivity a;
        Chrome(MainActivity a) { this.a = a; }
        @Override
        public boolean onShowFileChooser(WebView w, ValueCallback<Uri[]> cb, FileChooserParams p) {
            if (a.pending != null) a.pending.onReceiveValue(null);
            a.pending = cb;
            try { a.startActivityForResult(p.createIntent(), PICK); }
            catch (Exception e) {
                Intent i = new Intent(Intent.ACTION_GET_CONTENT);
                i.addCategory(Intent.CATEGORY_OPENABLE);
                i.setType("image/*");
                try { a.startActivityForResult(i, PICK); } catch (Exception e2) { a.pending = null; return false; }
            }
            return true;
        }
    }

    static class Ui implements Runnable {
        final MainActivity a; final int what; final boolean on;
        Ui(MainActivity a, int what, boolean on) { this.a = a; this.what = what; this.on = on; }
        public void run() {
            if (what == 1) {
                if (on) a.getWindow().addFlags(WindowManager.LayoutParams.FLAG_KEEP_SCREEN_ON);
                else a.getWindow().clearFlags(WindowManager.LayoutParams.FLAG_KEEP_SCREEN_ON);
            } else if (what == 2) {
                View d = a.getWindow().getDecorView();
                if (on) d.setSystemUiVisibility(View.SYSTEM_UI_FLAG_IMMERSIVE_STICKY | View.SYSTEM_UI_FLAG_FULLSCREEN | View.SYSTEM_UI_FLAG_HIDE_NAVIGATION | View.SYSTEM_UI_FLAG_LAYOUT_STABLE);
                else d.setSystemUiVisibility(0);
            } else if (what == 3) {
                a.openCast();
            }
        }
    }

    static class Bridge {
        final MainActivity a;
        Bridge(MainActivity a) { this.a = a; }
        @JavascriptInterface
        public void share(String text) {
            Intent i = new Intent(Intent.ACTION_SEND);
            i.setType("text/plain");
            i.putExtra(Intent.EXTRA_TEXT, text);
            a.startActivity(Intent.createChooser(i, "Share"));
        }
        @JavascriptInterface public int tvCount() { return a.tvCount(); }
        @JavascriptInterface public int castState() { return a.castState(); }
        @JavascriptInterface public void openCast() { a.runOnUiThread(new Ui(a, 3, true)); }
        @JavascriptInterface public void keepAwake(boolean on) { a.runOnUiThread(new Ui(a, 1, on)); }
        @JavascriptInterface public void fullscreen(boolean on) { a.runOnUiThread(new Ui(a, 2, on)); }
        @JavascriptInterface public String version() { return "2"; }
    }
}
