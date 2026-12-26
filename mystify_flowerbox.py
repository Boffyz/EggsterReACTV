import os, re, sys, glob
import xml.etree.ElementTree as ET

JAVA = "app/src/main/java/Boffyz/xposed/EggsterReACTV"
SC = os.path.join(JAVA, "screensavers")
RES = "app/src/main/res"

def write(path, text):
    os.makedirs(os.path.dirname(path), exist_ok=True)
    open(path, "w", encoding="utf-8").write(text)
    print("wrote", path)

# ---------------- MystifyPrefs ----------------
write(os.path.join(SC, "MystifyPrefs.java"), """package Boffyz.xposed.EggsterReACTV.screensavers;

import android.content.Context;
import android.content.SharedPreferences;

public final class MystifyPrefs {
    private static final String FILE = "mystify_prefs";
    private final SharedPreferences prefs;
    public MystifyPrefs(Context context) {
        prefs = context.getApplicationContext().getSharedPreferences(FILE, Context.MODE_PRIVATE);
    }
    public int getSpeed() { return clamp(prefs.getInt("speed", 5), 1, 20); }
    public void setSpeed(int v) { prefs.edit().putInt("speed", clamp(v, 1, 20)).apply(); }
    public int getShapes() { return clamp(prefs.getInt("shapes", 2), 1, 4); }
    public void setShapes(int v) { prefs.edit().putInt("shapes", clamp(v, 1, 4)).apply(); }
    public int getTrail() { return clamp(prefs.getInt("trail", 14), 4, 30); }
    public void setTrail(int v) { prefs.edit().putInt("trail", clamp(v, 4, 30)).apply(); }
    public int getFps() { return clamp(prefs.getInt("fps", 30), 10, 60); }
    public void setFps(int v) { prefs.edit().putInt("fps", clamp(v, 10, 60)).apply(); }
    public int getPalette() { return clamp(prefs.getInt("palette", 0), 0, 3); }
    public void setPalette(int v) { prefs.edit().putInt("palette", clamp(v, 0, 3)).apply(); }
    private static int clamp(int v, int min, int max) { return Math.max(min, Math.min(max, v)); }
}
""")

# ---------------- MystifyView ----------------
write(os.path.join(SC, "MystifyView.java"), """package Boffyz.xposed.EggsterReACTV.screensavers;

import android.content.Context;
import android.graphics.Canvas;
import android.graphics.Color;
import android.graphics.Paint;
import android.os.SystemClock;
import android.util.AttributeSet;
import android.view.View;

import java.util.Random;

public class MystifyView extends View {
    private static final int MAX_SHAPES = 4;
    private static final int MAX_TRAIL = 30;

    private final Paint paint = new Paint(Paint.ANTI_ALIAS_FLAG);
    private final Random rnd = new Random();

    private final float[][] px = new float[MAX_SHAPES][4];
    private final float[][] py = new float[MAX_SHAPES][4];
    private final float[][] vx = new float[MAX_SHAPES][4];
    private final float[][] vy = new float[MAX_SHAPES][4];

    private final int[][] trail = new int[MAX_TRAIL][MAX_SHAPES * 8];
    private int trailHead = 0;
    private int trailCount = 0;

    private int shapes = 2;
    private int trailLength = 14;
    private int speedLevel = 5;
    private int fps = 30;
    private int frameMs = 33;
    private int[] colors = {0xFF00FFFF, 0xFFFF00FF};

    private float density = 1f;
    private boolean init = false;
    private long lastTime = 0;
    private long lastDraw = 0;
    private float lastSpeedPx = 0f;

    private final float[] seg = new float[MAX_TRAIL * 16];

    public MystifyView(Context c) { this(c, null); }
    public MystifyView(Context c, AttributeSet a) {
        super(c, a);
        density = c.getResources().getDisplayMetrics().density;
        setBackgroundColor(Color.BLACK);
        paint.setStyle(Paint.Style.STROKE);
        paint.setStrokeJoin(Paint.Join.ROUND);
        paint.setStrokeCap(Paint.Cap.ROUND);
        reload();
    }

    public void reload() {
        MystifyPrefs prefs = new MystifyPrefs(getContext());
        int oldShapes = shapes;
        int oldTrail = trailLength;
        shapes = prefs.getShapes();
        trailLength = prefs.getTrail();
        speedLevel = prefs.getSpeed();
        fps = prefs.getFps();
        frameMs = Math.max(8, 1000 / Math.max(1, fps));
        int p = prefs.getPalette();
        if (p == 1) colors = new int[]{0xFF00FF00, 0xFF00AA00, 0xFF88FF88};
        else if (p == 2) colors = new int[]{0xFFFF8000, 0xFFFFFF00, 0xFFFF4000};
        else if (p == 3) colors = new int[]{0xFFFF0000, 0xFFFFFF00, 0xFF00FF00, 0xFF00FFFF, 0xFF0000FF, 0xFFFF00FF};
        else colors = new int[]{0xFF00FFFF, 0xFFFF00FF};

        if (shapes != oldShapes) {
            init = false;
            trailHead = 0;
            trailCount = 0;
        } else if (trailLength != oldTrail) {
            trailHead = 0;
            trailCount = 0;
        }
        if (trailCount > trailLength) trailCount = trailLength;

        if (init) {
            float ns = speedPx();
            if (lastSpeedPx > 0f && ns != lastSpeedPx) {
                float k = ns / lastSpeedPx;
                for (int s = 0; s < shapes; s++) for (int i = 0; i < 4; i++) {
                    vx[s][i] *= k; vy[s][i] *= k;
                }
            }
            lastSpeedPx = ns;
        }
        invalidate();
    }

    private float speedPx() { return (24f + speedLevel * 10f) * density; }

    private void initShapes(int w, int h) {
        float base = speedPx();
        lastSpeedPx = base;
        for (int s = 0; s < shapes; s++) {
            for (int i = 0; i < 4; i++) {
                px[s][i] = rnd.nextFloat() * w;
                py[s][i] = rnd.nextFloat() * h;
                double ang = rnd.nextFloat() * Math.PI * 2.0;
                float sp = base * (0.7f + rnd.nextFloat() * 0.6f);
                vx[s][i] = (float)(Math.cos(ang) * sp);
                vy[s][i] = (float)(Math.sin(ang) * sp);
            }
        }
        trailHead = 0; trailCount = 0; init = true;
        lastTime = SystemClock.uptimeMillis();
    }

    @Override protected void onSizeChanged(int w, int h, int ow, int oh) {
        super.onSizeChanged(w, h, ow, oh);
        if (w > 0 && h > 0 && !init) initShapes(w, h);
    }

    @Override protected void onDraw(Canvas canvas) {
        super.onDraw(canvas);
        int w = getWidth(), h = getHeight();
        if (w <= 0 || h <= 0) { postInvalidateDelayed(frameMs); return; }
        if (!init) initShapes(w, h);

        long now = SystemClock.uptimeMillis();
        if (lastDraw != 0 && now - lastDraw < frameMs) {
            postInvalidateDelayed(frameMs - (now - lastDraw));
            return;
        }
        lastDraw = now;

        float dt = (now - lastTime) / 1000f;
        lastTime = now;
        if (dt > 0.1f) dt = 0.1f;
        if (dt <= 0f) dt = 0.016f;

        for (int s = 0; s < shapes; s++) {
            for (int i = 0; i < 4; i++) {
                px[s][i] += vx[s][i] * dt;
                py[s][i] += vy[s][i] * dt;
                if (px[s][i] < 0f) { px[s][i] = 0f; vx[s][i] = Math.abs(vx[s][i]); }
                if (px[s][i] > w) { px[s][i] = w; vx[s][i] = -Math.abs(vx[s][i]); }
                if (py[s][i] < 0f) { py[s][i] = 0f; vy[s][i] = Math.abs(vy[s][i]); }
                if (py[s][i] > h) { py[s][i] = h; vy[s][i] = -Math.abs(vy[s][i]); }
            }
        }

        int[] frame = trail[trailHead];
        int k = 0;
        for (int s = 0; s < shapes; s++) {
            for (int i = 0; i < 4; i++) {
                frame[k++] = (int) px[s][i];
                frame[k++] = (int) py[s][i];
            }
        }
        trailHead = (trailHead + 1) % trailLength;
        if (trailCount < trailLength) trailCount++;

        paint.setStrokeWidth(Math.max(1.5f, 2f * density));
        int count = trailCount;
        for (int f = 0; f < count; f++) {
            int idx = (trailHead - count + f + trailLength) % trailLength;
            int[] tf = trail[idx];
            int alpha = 18 + (f * 230 / Math.max(1, count - 1));
            if (alpha > 255) alpha = 255;
            int base = 0;
            for (int s = 0; s < shapes; s++) {
                int c = colors[s % colors.length];
                paint.setColor((c & 0x00FFFFFF) | (alpha << 24));
                int o = base;
                int off = 0;
                seg[off++] = tf[o];     seg[off++] = tf[o + 1];
                seg[off++] = tf[o + 2]; seg[off++] = tf[o + 3];
                seg[off++] = tf[o + 2]; seg[off++] = tf[o + 3];
                seg[off++] = tf[o + 4]; seg[off++] = tf[o + 5];
                seg[off++] = tf[o + 4]; seg[off++] = tf[o + 5];
                seg[off++] = tf[o + 6]; seg[off++] = tf[o + 7];
                seg[off++] = tf[o + 6]; seg[off++] = tf[o + 7];
                seg[off++] = tf[o];     seg[off++] = tf[o + 1];
                canvas.drawLines(seg, 0, off, paint);
                base += 8;
            }
        }
        postInvalidateDelayed(frameMs);
    }
}
""")

# ---------------- MystifySettingsActivity ----------------
write(os.path.join(SC, "MystifySettingsActivity.java"), """package Boffyz.xposed.EggsterReACTV.screensavers;

import android.content.ActivityNotFoundException;
import android.content.Intent;
import android.os.Bundle;
import android.provider.Settings;
import android.view.View;
import android.widget.RadioGroup;
import android.widget.SeekBar;
import android.widget.TextView;
import android.widget.Toast;

import androidx.appcompat.app.AppCompatActivity;
import androidx.appcompat.widget.Toolbar;

import Boffyz.xposed.EggsterReACTV.R;
import Boffyz.xposed.EggsterReACTV.ThemeManager;

public class MystifySettingsActivity extends AppCompatActivity {
    private static final int SPEED_MIN = 1, SPEED_MAX = 20;
    private static final int SHAPES_MIN = 1, SHAPES_MAX = 4;
    private static final int TRAIL_MIN = 4, TRAIL_MAX = 30;
    private static final int FPS_MIN = 10, FPS_MAX = 60;

    private MystifyPrefs prefs;
    private MystifyView preview;

    private abstract static class SL implements SeekBar.OnSeekBarChangeListener {
        abstract void onValue(int p);
        @Override public void onProgressChanged(SeekBar s, int p, boolean u) { onValue(p); }
        @Override public void onStartTrackingTouch(SeekBar s) {}
        @Override public void onStopTrackingTouch(SeekBar s) {}
    }

    @Override protected void onCreate(Bundle b) {
        ThemeManager.apply(this);
        super.onCreate(b);
        setContentView(R.layout.activity_mystify);
        prefs = new MystifyPrefs(this);
        Toolbar tb = (Toolbar) findViewById(R.id.toolbar);
        setSupportActionBar(tb);
        if (getSupportActionBar() != null) {
            getSupportActionBar().setDisplayHomeAsUpEnabled(true);
            getSupportActionBar().setTitle(R.string.ss_mystify_name);
        }
        preview = (MystifyView) findViewById(R.id.preview);
        setupSliders();
        setupPalette();
        setupButtons();
    }

    @Override protected void onResume() { super.onResume(); if (preview != null) preview.reload(); }
    @Override public boolean onSupportNavigateUp() { finish(); return true; }

    private void setupSliders() {
        final TextView speedLabel = (TextView) findViewById(R.id.speed_label);
        final SeekBar speedSeek = (SeekBar) findViewById(R.id.speed_seek);
        speedSeek.setMax(SPEED_MAX - SPEED_MIN);
        speedSeek.setProgress(prefs.getSpeed() - SPEED_MIN);
        speedLabel.setText(getString(R.string.ss_mystify_speed, prefs.getSpeed()));
        speedSeek.setOnSeekBarChangeListener(new SL() {
            @Override void onValue(int p) {
                int v = SPEED_MIN + p; prefs.setSpeed(v);
                speedLabel.setText(getString(R.string.ss_mystify_speed, v));
                preview.reload();
            }
        });

        final TextView shapesLabel = (TextView) findViewById(R.id.shapes_label);
        final SeekBar shapesSeek = (SeekBar) findViewById(R.id.shapes_seek);
        shapesSeek.setMax(SHAPES_MAX - SHAPES_MIN);
        shapesSeek.setProgress(prefs.getShapes() - SHAPES_MIN);
        shapesLabel.setText(getString(R.string.ss_mystify_shapes, prefs.getShapes()));
        shapesSeek.setOnSeekBarChangeListener(new SL() {
            @Override void onValue(int p) {
                int v = SHAPES_MIN + p; prefs.setShapes(v);
                shapesLabel.setText(getString(R.string.ss_mystify_shapes, v));
                preview.reload();
            }
        });

        final TextView trailLabel = (TextView) findViewById(R.id.trail_label);
        final SeekBar trailSeek = (SeekBar) findViewById(R.id.trail_seek);
        trailSeek.setMax(TRAIL_MAX - TRAIL_MIN);
        trailSeek.setProgress(prefs.getTrail() - TRAIL_MIN);
        trailLabel.setText(getString(R.string.ss_mystify_trail, prefs.getTrail()));
        trailSeek.setOnSeekBarChangeListener(new SL() {
            @Override void onValue(int p) {
                int v = TRAIL_MIN + p; prefs.setTrail(v);
                trailLabel.setText(getString(R.string.ss_mystify_trail, v));
                preview.reload();
            }
        });

        final TextView fpsLabel = (TextView) findViewById(R.id.fps_label);
        final SeekBar fpsSeek = (SeekBar) findViewById(R.id.fps_seek);
        if (fpsLabel != null && fpsSeek != null) {
            fpsSeek.setMax(FPS_MAX - FPS_MIN);
            fpsSeek.setProgress(prefs.getFps() - FPS_MIN);
            fpsLabel.setText(getString(R.string.ss_mystify_fps, prefs.getFps()));
            fpsSeek.setOnSeekBarChangeListener(new SL() {
                @Override void onValue(int p) {
                    int v = FPS_MIN + p; prefs.setFps(v);
                    fpsLabel.setText(getString(R.string.ss_mystify_fps, v));
                    preview.reload();
                }
            });
        }
    }

    private void setupPalette() {
        final RadioGroup group = (RadioGroup) findViewById(R.id.palette_group);
        int p = prefs.getPalette();
        int id = R.id.palette_classic;
        if (p == 1) id = R.id.palette_terminal;
        else if (p == 2) id = R.id.palette_fire;
        else if (p == 3) id = R.id.palette_rainbow;
        group.check(id);
        group.setOnCheckedChangeListener(new RadioGroup.OnCheckedChangeListener() {
            @Override public void onCheckedChanged(RadioGroup g, int c) {
                int val = 0;
                if (c == R.id.palette_terminal) val = 1;
                else if (c == R.id.palette_fire) val = 2;
                else if (c == R.id.palette_rainbow) val = 3;
                prefs.setPalette(val);
                preview.reload();
            }
        });
    }

    private void setupButtons() {
        findViewById(R.id.preview_button).setOnClickListener(new View.OnClickListener() {
            @Override public void onClick(View v) {
                startActivity(new Intent(MystifySettingsActivity.this, MystifyPreviewActivity.class));
            }
        });
        findViewById(R.id.dream_button).setOnClickListener(new View.OnClickListener() {
            @Override public void onClick(View v) {
                try { startActivity(new Intent(Settings.ACTION_DREAM_SETTINGS)); }
                catch (ActivityNotFoundException e) {
                    Toast.makeText(MystifySettingsActivity.this, R.string.ss_dream_unavailable, Toast.LENGTH_SHORT).show();
                }
            }
        });
    }
}
""")

# ---------------- FlowerBoxPrefs ----------------
write(os.path.join(SC, "FlowerBoxPrefs.java"), """package Boffyz.xposed.EggsterReACTV.screensavers;

import android.content.Context;
import android.content.SharedPreferences;

public final class FlowerBoxPrefs {
    private static final String FILE = "flowerbox_prefs";
    private final SharedPreferences prefs;
    public FlowerBoxPrefs(Context context) {
        prefs = context.getApplicationContext().getSharedPreferences(FILE, Context.MODE_PRIVATE);
    }
    public int getSpeed() { return clamp(prefs.getInt("speed", 4), 1, 15); }
    public void setSpeed(int v) { prefs.edit().putInt("speed", clamp(v, 1, 15)).apply(); }
    public int getFps() { return clamp(prefs.getInt("fps", 24), 10, 60); }
    public void setFps(int v) { prefs.edit().putInt("fps", clamp(v, 10, 60)).apply(); }
    public int getBloom() { return clamp(prefs.getInt("bloom", 70), 0, 150); }
    public void setBloom(int v) { prefs.edit().putInt("bloom", clamp(v, 0, 150)).apply(); }
    public int getColorSpeed() { return clamp(prefs.getInt("color_speed", 5), 0, 10); }
    public void setColorSpeed(int v) { prefs.edit().putInt("color_speed", clamp(v, 0, 10)).apply(); }
    private static int clamp(int v, int min, int max) { return Math.max(min, Math.min(max, v)); }
}
""")

# ---------------- FlowerBoxView ----------------
write(os.path.join(SC, "FlowerBoxView.java"), """package Boffyz.xposed.EggsterReACTV.screensavers;

import android.content.Context;
import android.graphics.Canvas;
import android.graphics.Color;
import android.graphics.Paint;
import android.graphics.Path;
import android.os.SystemClock;
import android.util.AttributeSet;
import android.view.View;

public class FlowerBoxView extends View {
    private static final int SUBDIV = 6;
    private static final int N = SUBDIV + 1;
    private static final int PER_FACE = N * N;
    private static final int VCOUNT = 6 * PER_FACE;

    private final Paint fill = new Paint(Paint.ANTI_ALIAS_FLAG);
    private final Paint edge = new Paint(Paint.ANTI_ALIAS_FLAG);
    private final Path path = new Path();
    private final float[] hsv = new float[3];

    private final float[] sx = new float[VCOUNT];
    private final float[] sy = new float[VCOUNT];
    private final float[] sz = new float[VCOUNT];
    private final float[] faceDepth = new float[6];
    private final int[] faceOrder = {0, 1, 2, 3, 4, 5};

    private int speed = 4;
    private int fps = 24;
    private int frameMs = 41;
    private float bloom = 0.7f;
    private float colorSpeed = 5f;

    private float density = 1f;
    private float time = 0f;
    private long lastTime = 0;
    private long lastDraw = 0;

    public FlowerBoxView(Context c) { this(c, null); }
    public FlowerBoxView(Context c, AttributeSet a) {
        super(c, a);
        density = c.getResources().getDisplayMetrics().density;
        setBackgroundColor(Color.BLACK);
        edge.setStyle(Paint.Style.STROKE);
        edge.setStrokeWidth(Math.max(1f, 1f * density));
        edge.setColor(0x55000000);
        reload();
    }

    public void reload() {
        FlowerBoxPrefs p = new FlowerBoxPrefs(getContext());
        speed = p.getSpeed();
        fps = p.getFps();
        frameMs = Math.max(8, 1000 / Math.max(1, fps));
        bloom = p.getBloom() / 100f;
        colorSpeed = p.getColorSpeed();
        invalidate();
    }

    @Override protected void onDraw(Canvas canvas) {
        super.onDraw(canvas);
        int w = getWidth(), h = getHeight();
        if (w <= 0 || h <= 0) { postInvalidateDelayed(frameMs); return; }

        long now = SystemClock.uptimeMillis();
        if (lastDraw != 0 && now - lastDraw < frameMs) {
            postInvalidateDelayed(frameMs - (now - lastDraw));
            return;
        }
        lastDraw = now;

        float dt = lastTime == 0 ? 0.016f : (now - lastTime) / 1000f;
        lastTime = now;
        if (dt > 0.1f) dt = 0.1f;
        time += dt * (0.35f + speed * 0.12f);

        float rotY = time * 0.7f;
        float rotX = 0.45f + 0.30f * (float) Math.sin(time * 0.55f);
        float cy = (float) Math.cos(rotY), syr = (float) Math.sin(rotY);
        float cx = (float) Math.cos(rotX), sxr = (float) Math.sin(rotX);

        float focal = Math.min(w, h) * 0.44f;
        float camDist = 4.2f;
        float ox = w / 2f, oy = h / 2f;

        for (int f = 0; f < 6; f++) {
            float nfx, nfy, nfz;
            switch (f) {
                case 0: nfx = 0; nfy = 0; nfz = 1; break;
                case 1: nfx = 0; nfy = 0; nfz = -1; break;
                case 2: nfx = 1; nfy = 0; nfz = 0; break;
                case 3: nfx = -1; nfy = 0; nfz = 0; break;
                case 4: nfx = 0; nfy = 1; nfz = 0; break;
                default: nfx = 0; nfy = -1; nfz = 0; break;
            }
            for (int i = 0; i < N; i++) {
                float u = -1f + 2f * i / (N - 1);
                for (int j = 0; j < N; j++) {
                    float v = -1f + 2f * j / (N - 1);
                    float x, y, z;
                    switch (f) {
                        case 0: x = u; y = v; z = 1f; break;
                        case 1: x = -u; y = v; z = -1f; break;
                        case 2: x = 1f; y = u; z = v; break;
                        case 3: x = -1f; y = u; z = v; break;
                        case 4: x = u; y = 1f; z = v; break;
                        default: x = u; y = -1f; z = v; break;
                    }
                    float len = (float) Math.sqrt(x * x + y * y + z * z);
                    float nx = x / len, ny = y / len, nz = z / len;
                    float edgeFactor = Math.max(Math.abs(u), Math.abs(v));
                    float petal = 1f - edgeFactor;
                    float r = len + bloom * (0.95f * petal - 0.55f * edgeFactor);
                    if (r < 0.25f) r = 0.25f;
                    float px = nx * r, py = ny * r, pz = nz * r;

                    float rx = px * cy + pz * syr;
                    float rz = -px * syr + pz * cy;
                    float ry = py * cx - rz * sxr;
                    float rz2 = py * sxr + rz * cx;

                    float persp = focal / Math.max(0.4f, camDist - rz2);
                    int idx = f * PER_FACE + i * N + j;
                    sx[idx] = ox + rx * persp;
                    sy[idx] = oy - ry * persp;
                    sz[idx] = rz2;
                }
            }
            int mid = (N / 2) * N + (N / 2);
            faceDepth[f] = sz[f * PER_FACE + mid];
        }

        // painter sort: far to near
        for (int a = 0; a < 6; a++) faceOrder[a] = a;
        for (int a = 1; a < 6; a++) {
            int key = faceOrder[a]; float kd = faceDepth[key]; int b = a - 1;
            while (b >= 0 && faceDepth[faceOrder[b]] > kd) {
                faceOrder[b + 1] = faceOrder[b]; b--;
            }
            faceOrder[b + 1] = key;
        }

        for (int oi = 0; oi < 6; oi++) {
            int f = faceOrder[oi];
            float nfx, nfy, nfz;
            switch (f) {
                case 0: nfx = 0; nfy = 0; nfz = 1; break;
                case 1: nfx = 0; nfy = 0; nfz = -1; break;
                case 2: nfx = 1; nfy = 0; nfz = 0; break;
                case 3: nfx = -1; nfy = 0; nfz = 0; break;
                case 4: nfx = 0; nfy = 1; nfz = 0; break;
                default: nfx = 0; nfy = -1; nfz = 0; break;
            }
            float rnx = nfx * cy + nfz * syr;
            float rnz = -nfx * syr + nfz * cy;
            float rny = nfy * cx - rnz * sxr;
            float rnz2 = nfy * sxr + rnz * cx;
            float dot = rnx * 0.35f + rny * 0.55f + rnz2 * 0.75f;
            float shade = 0.45f + 0.55f * Math.max(0f, dot);
            float val = Math.min(1f, 0.35f + 0.65f * shade);

            for (int i = 0; i < N - 1; i++) {
                for (int j = 0; j < N - 1; j++) {
                    int a0 = f * PER_FACE + i * N + j;
                    int a1 = f * PER_FACE + (i + 1) * N + j;
                    int a2 = f * PER_FACE + (i + 1) * N + j + 1;
                    int a3 = f * PER_FACE + i * N + j + 1;

                    float hue = (time * 36f * colorSpeed + f * 42f + (((i + j) & 1) * 22f)) % 360f;
                    if (hue < 0) hue += 360f;
                    hsv[0] = hue;
                    hsv[1] = 0.82f;
                    hsv[2] = val;
                    fill.setColor(Color.HSVToColor(hsv));

                    path.reset();
                    path.moveTo(sx[a0], sy[a0]);
                    path.lineTo(sx[a1], sy[a1]);
                    path.lineTo(sx[a2], sy[a2]);
                    path.lineTo(sx[a3], sy[a3]);
                    path.close();
                    canvas.drawPath(path, fill);
                    canvas.drawPath(path, edge);
                }
            }
        }
        postInvalidateDelayed(frameMs);
    }
}
""")

# ---------------- FlowerBox activities/service ----------------
write(os.path.join(SC, "FlowerBoxDreamService.java"), """package Boffyz.xposed.EggsterReACTV.screensavers;

import android.service.dreams.DreamService;

public class FlowerBoxDreamService extends DreamService {
    @Override public void onAttachedToWindow() {
        super.onAttachedToWindow();
        setInteractive(false);
        setFullscreen(true);
        setContentView(new FlowerBoxView(this));
    }
}
""")

write(os.path.join(SC, "FlowerBoxPreviewActivity.java"), """package Boffyz.xposed.EggsterReACTV.screensavers;

import android.app.Activity;
import android.os.Bundle;

public class FlowerBoxPreviewActivity extends Activity {
    @Override protected void onCreate(Bundle b) {
        super.onCreate(b);
        setContentView(new FlowerBoxView(this));
    }
}
""")

write(os.path.join(SC, "FlowerBoxSettingsActivity.java"), """package Boffyz.xposed.EggsterReACTV.screensavers;

import android.content.ActivityNotFoundException;
import android.content.Intent;
import android.os.Bundle;
import android.provider.Settings;
import android.view.View;
import android.widget.SeekBar;
import android.widget.TextView;
import android.widget.Toast;

import androidx.appcompat.app.AppCompatActivity;
import androidx.appcompat.widget.Toolbar;

import Boffyz.xposed.EggsterReACTV.R;
import Boffyz.xposed.EggsterReACTV.ThemeManager;

public class FlowerBoxSettingsActivity extends AppCompatActivity {
    private static final int SPEED_MIN = 1, SPEED_MAX = 15;
    private static final int FPS_MIN = 10, FPS_MAX = 60;
    private static final int BLOOM_MIN = 0, BLOOM_MAX = 150;
    private static final int COLOR_MIN = 0, COLOR_MAX = 10;

    private FlowerBoxPrefs prefs;
    private FlowerBoxView preview;

    private abstract static class SL implements SeekBar.OnSeekBarChangeListener {
        abstract void onValue(int p);
        @Override public void onProgressChanged(SeekBar s, int p, boolean u) { onValue(p); }
        @Override public void onStartTrackingTouch(SeekBar s) {}
        @Override public void onStopTrackingTouch(SeekBar s) {}
    }

    @Override protected void onCreate(Bundle b) {
        ThemeManager.apply(this);
        super.onCreate(b);
        setContentView(R.layout.activity_flowerbox);
        prefs = new FlowerBoxPrefs(this);
        Toolbar tb = (Toolbar) findViewById(R.id.toolbar);
        setSupportActionBar(tb);
        if (getSupportActionBar() != null) {
            getSupportActionBar().setDisplayHomeAsUpEnabled(true);
            getSupportActionBar().setTitle(R.string.ss_flowerbox_name);
        }
        preview = (FlowerBoxView) findViewById(R.id.preview);
        setupSliders();
        setupButtons();
    }

    @Override protected void onResume() { super.onResume(); if (preview != null) preview.reload(); }
    @Override public boolean onSupportNavigateUp() { finish(); return true; }

    private void setupSliders() {
        final TextView speedLabel = (TextView) findViewById(R.id.speed_label);
        final SeekBar speedSeek = (SeekBar) findViewById(R.id.speed_seek);
        speedSeek.setMax(SPEED_MAX - SPEED_MIN);
        speedSeek.setProgress(prefs.getSpeed() - SPEED_MIN);
        speedLabel.setText(getString(R.string.ss_flowerbox_speed, prefs.getSpeed()));
        speedSeek.setOnSeekBarChangeListener(new SL() {
            @Override void onValue(int p) {
                int v = SPEED_MIN + p; prefs.setSpeed(v);
                speedLabel.setText(getString(R.string.ss_flowerbox_speed, v));
                preview.reload();
            }
        });

        final TextView fpsLabel = (TextView) findViewById(R.id.fps_label);
        final SeekBar fpsSeek = (SeekBar) findViewById(R.id.fps_seek);
        fpsSeek.setMax(FPS_MAX - FPS_MIN);
        fpsSeek.setProgress(prefs.getFps() - FPS_MIN);
        fpsLabel.setText(getString(R.string.ss_flowerbox_fps, prefs.getFps()));
        fpsSeek.setOnSeekBarChangeListener(new SL() {
            @Override void onValue(int p) {
                int v = FPS_MIN + p; prefs.setFps(v);
                fpsLabel.setText(getString(R.string.ss_flowerbox_fps, v));
                preview.reload();
            }
        });

        final TextView bloomLabel = (TextView) findViewById(R.id.bloom_label);
        final SeekBar bloomSeek = (SeekBar) findViewById(R.id.bloom_seek);
        bloomSeek.setMax(BLOOM_MAX - BLOOM_MIN);
        bloomSeek.setProgress(prefs.getBloom() - BLOOM_MIN);
        bloomLabel.setText(getString(R.string.ss_flowerbox_bloom, prefs.getBloom()));
        bloomSeek.setOnSeekBarChangeListener(new SL() {
            @Override void onValue(int p) {
                int v = BLOOM_MIN + p; prefs.setBloom(v);
                bloomLabel.setText(getString(R.string.ss_flowerbox_bloom, v));
                preview.reload();
            }
        });

        final TextView colorLabel = (TextView) findViewById(R.id.color_label);
        final SeekBar colorSeek = (SeekBar) findViewById(R.id.color_seek);
        colorSeek.setMax(COLOR_MAX - COLOR_MIN);
        colorSeek.setProgress(prefs.getColorSpeed() - COLOR_MIN);
        colorLabel.setText(getString(R.string.ss_flowerbox_color, prefs.getColorSpeed()));
        colorSeek.setOnSeekBarChangeListener(new SL() {
            @Override void onValue(int p) {
                int v = COLOR_MIN + p; prefs.setColorSpeed(v);
                colorLabel.setText(getString(R.string.ss_flowerbox_color, v));
                preview.reload();
            }
        });
    }

    private void setupButtons() {
        findViewById(R.id.preview_button).setOnClickListener(new View.OnClickListener() {
            @Override public void onClick(View v) {
                startActivity(new Intent(FlowerBoxSettingsActivity.this, FlowerBoxPreviewActivity.class));
            }
        });
        findViewById(R.id.dream_button).setOnClickListener(new View.OnClickListener() {
            @Override public void onClick(View v) {
                try { startActivity(new Intent(Settings.ACTION_DREAM_SETTINGS)); }
                catch (ActivityNotFoundException e) {
                    Toast.makeText(FlowerBoxSettingsActivity.this, R.string.ss_dream_unavailable, Toast.LENGTH_SHORT).show();
                }
            }
        });
    }
}
""")

# ---------------- layouts ----------------
write(os.path.join(RES, "layout/activity_flowerbox.xml"), """<?xml version="1.0" encoding="utf-8"?>
<LinearLayout xmlns:android="http://schemas.android.com/apk/res/android"
    xmlns:app="http://schemas.android.com/apk/res-auto"
    android:layout_width="match_parent"
    android:layout_height="match_parent"
    android:orientation="vertical">

    <androidx.appcompat.widget.Toolbar
        android:id="@+id/toolbar"
        android:layout_width="match_parent"
        android:layout_height="?attr/actionBarSize"
        android:background="?attr/colorPrimary"
        android:theme="@style/AppTheme.AppBarOverlay"
        app:popupTheme="@style/AppTheme.PopupOverlay"/>

    <ScrollView
        android:layout_width="match_parent"
        android:layout_height="0dp"
        android:layout_weight="1"
        android:fillViewport="true">

        <LinearLayout
            android:layout_width="match_parent"
            android:layout_height="wrap_content"
            android:orientation="vertical"
            android:padding="16dp">

            <Boffyz.xposed.EggsterReACTV.screensavers.FlowerBoxView
                android:id="@+id/preview"
                android:layout_width="match_parent"
                android:layout_height="220dp"/>

            <TextView
                android:layout_width="match_parent"
                android:layout_height="wrap_content"
                android:layout_marginTop="16dp"
                android:text="@string/ss_flowerbox_name"
                android:textSize="18sp"
                android:textStyle="bold"/>

            <TextView
                android:layout_width="match_parent"
                android:layout_height="wrap_content"
                android:layout_marginTop="4dp"
                android:text="@string/ss_flowerbox_desc"
                android:textSize="14sp"/>

            <TextView
                android:layout_width="wrap_content"
                android:layout_height="wrap_content"
                android:layout_marginTop="20dp"
                android:text="@string/ss_settings_header"
                android:textColor="@color/colorAccent"
                android:textSize="15sp"
                android:textStyle="bold"/>

            <TextView android:id="@+id/speed_label" android:layout_width="match_parent" android:layout_height="wrap_content" android:layout_marginTop="8dp" android:textSize="14sp"/>
            <SeekBar android:id="@+id/speed_seek" android:layout_width="match_parent" android:layout_height="wrap_content"/>

            <TextView android:id="@+id/fps_label" android:layout_width="match_parent" android:layout_height="wrap_content" android:layout_marginTop="8dp" android:textSize="14sp"/>
            <SeekBar android:id="@+id/fps_seek" android:layout_width="match_parent" android:layout_height="wrap_content"/>

            <TextView android:id="@+id/bloom_label" android:layout_width="match_parent" android:layout_height="wrap_content" android:layout_marginTop="8dp" android:textSize="14sp"/>
            <SeekBar android:id="@+id/bloom_seek" android:layout_width="match_parent" android:layout_height="wrap_content"/>

            <TextView android:id="@+id/color_label" android:layout_width="match_parent" android:layout_height="wrap_content" android:layout_marginTop="8dp" android:textSize="14sp"/>
            <SeekBar android:id="@+id/color_seek" android:layout_width="match_parent" android:layout_height="wrap_content"/>

            <Button android:id="@+id/preview_button" android:layout_width="match_parent" android:layout_height="wrap_content" android:layout_marginTop="20dp" android:text="@string/ss_preview_button"/>
            <Button android:id="@+id/dream_button" android:layout_width="match_parent" android:layout_height="wrap_content" android:text="@string/ss_dream_button"/>

            <TextView android:layout_width="match_parent" android:layout_height="wrap_content" android:layout_marginTop="8dp" android:text="@string/ss_dream_hint" android:textSize="12sp"/>

            <TextView android:layout_width="match_parent" android:layout_height="wrap_content" android:layout_marginTop="24dp" android:layout_marginBottom="8dp" android:gravity="center" android:text="@string/ss_more_soon" android:textSize="13sp"/>
        </LinearLayout>
    </ScrollView>
</LinearLayout>
""")

write(os.path.join(RES, "xml/flowerbox_dream.xml"), """<?xml version="1.0" encoding="utf-8"?>
<dream xmlns:android="http://schemas.android.com/apk/res/android" />
""")

write(os.path.join(RES, "drawable/ic_flowerbox.xml"), """<?xml version="1.0" encoding="utf-8"?>
<vector xmlns:android="http://schemas.android.com/apk/res/android"
    android:width="24dp" android:height="24dp"
    android:viewportWidth="24" android:viewportHeight="24">
    <path android:fillColor="#FF4FC3F7" android:pathData="M12,2 L20,6 L12,10 L4,6 Z"/>
    <path android:fillColor="#FF2196F3" android:pathData="M4,6 L12,10 L12,20 L4,16 Z"/>
    <path android:fillColor="#FF1976D2" android:pathData="M20,6 L20,16 L12,20 L12,10 Z"/>
    <path android:fillColor="#FFFFD54F" android:pathData="M12,12.6 L14.6,13.4 L13.4,15.8 L10.6,15.8 L9.4,13.4 Z"/>
</vector>
""")

# ---------------- patch activity_mystify.xml (add FPS) ----------------
p = os.path.join(RES, "layout/activity_mystify.xml")
s = open(p, encoding="utf-8").read()
if 'android:id="@+id/fps_seek"' not in s:
    m = re.search(r'<SeekBar\s+android:id="@\+id/trail_seek"[^>]*/>', s)
    if not m:
        print("ERROR: trail_seek not found in activity_mystify.xml"); sys.exit(1)
    ins = '''
            <TextView
                android:id="@+id/fps_label"
                android:layout_width="match_parent"
                android:layout_height="wrap_content"
                android:layout_marginTop="8dp"
                android:textSize="14sp"/>

            <SeekBar
                android:id="@+id/fps_seek"
                android:layout_width="match_parent"
                android:layout_height="wrap_content"/>
'''
    s = s[:m.end()] + ins + s[m.end():]
    open(p, "w", encoding="utf-8").write(s)
    print("activity_mystify.xml: FPS slider added")
else:
    print("activity_mystify.xml: FPS slider already present")

# ---------------- patch hub layout ----------------
p = os.path.join(RES, "layout/activity_screensaver_hub.xml")
s = open(p, encoding="utf-8").read()
if 'android:id="@+id/hub_flowerbox"' not in s:
    row = '''
        <RelativeLayout
                android:id="@+id/hub_flowerbox"
                android:layout_width="match_parent"
                android:layout_height="wrap_content"
                android:layout_marginBottom="8dp"
                android:clickable="true"
                android:foreground="?attr/selectableItemBackground"
                android:padding="14dp">

            <ImageView
                    android:id="@+id/hub_flowerbox_image"
                    android:layout_width="56dp"
                    android:layout_height="56dp"
                    android:contentDescription="@string/ss_flowerbox_name"
                    android:scaleType="fitCenter"
                    android:src="@drawable/ic_flowerbox"/>

            <LinearLayout
                    android:layout_width="wrap_content"
                    android:layout_height="wrap_content"
                    android:layout_centerVertical="true"
                    android:layout_toEndOf="@+id/hub_flowerbox_image"
                    android:layout_toRightOf="@+id/hub_flowerbox_image"
                    android:orientation="vertical"
                    android:paddingLeft="14dp"
                    android:paddingRight="14dp">

                <TextView
                        android:layout_width="wrap_content"
                        android:layout_height="wrap_content"
                        android:text="@string/ss_flowerbox_name"
                        android:textSize="17sp"
                        android:textStyle="bold"/>

                <TextView
                        android:layout_width="wrap_content"
                        android:layout_height="wrap_content"
                        android:text="@string/ss_flowerbox_summary"
                        android:textSize="13sp"/>
            </LinearLayout>
        </RelativeLayout>
'''
    m = re.search(r'(<RelativeLayout\s+android:id="@\+id/hub_mystify"[\s\S]*?</RelativeLayout>)', s)
    if not m:
        print("ERROR: hub_mystify row not found"); sys.exit(1)
    s = s[:m.end()] + row + s[m.end():]
    open(p, "w", encoding="utf-8").write(s)
    print("hub layout: flowerbox row added")
else:
    print("hub layout: flowerbox row already present")

# ---------------- patch ScreensaversActivity ----------------
p = os.path.join(SC, "ScreensaversActivity.java")
s = open(p, encoding="utf-8").read()
if "FlowerBoxSettingsActivity" not in s:
    listener = '''
        findViewById(R.id.hub_flowerbox).setOnClickListener(new View.OnClickListener() {
            @Override
            public void onClick(View v) {
                startActivity(new Intent(ScreensaversActivity.this, FlowerBoxSettingsActivity.class));
            }
        });
'''
    anchor = "    @Override\n    public boolean onSupportNavigateUp()"
    if anchor not in s:
        print("ERROR: onSupportNavigateUp anchor not found"); sys.exit(1)
    s = s.replace(anchor, listener + "\n" + anchor, 1)
    open(p, "w", encoding="utf-8").write(s)
    print("ScreensaversActivity: flowerbox click added")
else:
    print("ScreensaversActivity: flowerbox click already present")

# add hub_flowerbox to ripple rows array
s = open(p, encoding="utf-8").read()
if "R.id.hub_flowerbox" in s:
    s = re.sub(r'int\[\]\s*rows\s*=\s*\{[^}]*\};',
               'int[] rows = { R.id.hub_flying, R.id.hub_maze, R.id.hub_mystify, R.id.hub_flowerbox };',
               s)
    open(p, "w", encoding="utf-8").write(s)

# ---------------- manifest ----------------
p = "app/src/main/AndroidManifest.xml"
s = open(p, encoding="utf-8").read()
if "FlowerBoxDreamService" not in s:
    block = '''
        <activity
                android:name=".screensavers.FlowerBoxSettingsActivity"
                android:exported="false"
                android:label="@string/ss_flowerbox_name"
                android:theme="@style/AppTheme.NoActionBar" />

        <activity
                android:name=".screensavers.FlowerBoxPreviewActivity"
                android:exported="false"
                android:configChanges="orientation|screenSize|keyboardHidden"
                android:theme="@android:style/Theme.DeviceDefault.NoActionBar.Fullscreen" />

        <service
                android:name=".screensavers.FlowerBoxDreamService"
                android:exported="true"
                android:icon="@drawable/ic_flowerbox"
                android:label="@string/ss_flowerbox_name"
                android:permission="android.permission.BIND_DREAM_SERVICE">
            <intent-filter>
                <action android:name="android.service.dreams.DreamService"/>
                <category android:name="android.intent.category.DEFAULT"/>
            </intent-filter>
            <meta-data android:name="android.service.dream" android:resource="@xml/flowerbox_dream"/>
        </service>
'''
    if "    </application>" not in s:
        print("ERROR: </application> not found"); sys.exit(1)
    s = s.replace("    </application>", block + "    </application>", 1)
    open(p, "w", encoding="utf-8").write(s)
    print("manifest: FlowerBox entries added")
else:
    print("manifest: FlowerBox already present")

# ---------------- strings ----------------
p = os.path.join(RES, "values/screensaver_strings.xml")
s = open(p, encoding="utf-8").read()
add = ""
if 'name="ss_mystify_fps"' not in s:
    add += '    <string name="ss_mystify_fps">Frame rate: %1$d fps</string>\n'
if 'name="ss_flowerbox_name"' not in s:
    add += '''    <string name="ss_flowerbox_name">3D Flower Box (Windows 98)</string>
    <string name="ss_flowerbox_summary">Checkered cube that blooms into a spiky flower</string>
    <string name="ss_flowerbox_desc">Recreates the classic Windows 98 3D Flower Box: a tumbling checkered cube that swells into a ball and blooms into petals, with cycling colours.</string>
    <string name="ss_flowerbox_speed">Speed: %1$d</string>
    <string name="ss_flowerbox_fps">Frame rate: %1$d fps</string>
    <string name="ss_flowerbox_bloom">Bloom amount: %1$d</string>
    <string name="ss_flowerbox_color">Colour speed: %1$d</string>
'''
if add:
    if "</resources>" not in s:
        print("ERROR: </resources> not found in screensaver_strings.xml"); sys.exit(1)
    s = s.replace("</resources>", add + "</resources>", 1)
    open(p, "w", encoding="utf-8").write(s)
    print("strings added")
else:
    print("strings already present")

# ---------------- notices ----------------
p = os.path.join(RES, "raw/notices.xml")
s = open(p, encoding="utf-8").read()
if "3D Flower Box" not in s:
    notice = '''    <notice>
        <name>Windows 98 3D Flower Box (original reimplementation for Eggster ReACTV)</name>
        <url>https://github.com/Boffyz/EggsterReACTV</url>
        <copyright>Eggster ReACTV project</copyright>
        <license>Apache License, Version 2.0 (same as the project)</license>
    </notice>
'''
    s = s.replace("</notices>", notice + "</notices>", 1)
    open(p, "w", encoding="utf-8").write(s)
    print("notices: Flower Box note added")

# ---------------- validate ----------------
for f in glob.glob(os.path.join(RES, "**/*.xml"), recursive=True):
    ET.parse(f)
print("all XML valid")

for f in [
    os.path.join(SC, "MystifyView.java"),
    os.path.join(SC, "MystifyPrefs.java"),
    os.path.join(SC, "MystifySettingsActivity.java"),
    os.path.join(SC, "FlowerBoxView.java"),
    os.path.join(SC, "FlowerBoxPrefs.java"),
    os.path.join(SC, "FlowerBoxSettingsActivity.java"),
    os.path.join(SC, "FlowerBoxPreviewActivity.java"),
    os.path.join(SC, "FlowerBoxDreamService.java"),
]:
    c = open(f, encoding="utf-8").read()
    if c.count("{") != c.count("}"):
        print("IMBALANCED", f, c.count("{"), c.count("}")); sys.exit(1)
print("braces OK")
print("DONE")
