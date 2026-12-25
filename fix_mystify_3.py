import os

JAVA = "app/src/main/java/Boffyz/xposed/EggsterReACTV/screensavers"
os.makedirs(JAVA, exist_ok=True)

def write(name, text):
    open(os.path.join(JAVA, name), "w", encoding="utf-8").write(text)
    print("wrote", name)

write("MystifyPrefs.java", '''package Boffyz.xposed.EggsterReACTV.screensavers;

import android.content.Context;
import android.content.SharedPreferences;

public final class MystifyPrefs {
    private static final String FILE = "mystify_prefs";
    private static final String KEY_SPEED = "speed";
    private static final String KEY_SHAPES = "shapes";
    private static final String KEY_TRAIL = "trail";
    private static final String KEY_PALETTE = "palette";

    private final SharedPreferences prefs;

    public MystifyPrefs(Context context) {
        prefs = context.getApplicationContext().getSharedPreferences(FILE, Context.MODE_PRIVATE);
    }

    public int getSpeed() { return clamp(prefs.getInt(KEY_SPEED, 5), 1, 30); }
    public void setSpeed(int v) { prefs.edit().putInt(KEY_SPEED, clamp(v, 1, 30)).apply(); }

    public int getShapes() { return clamp(prefs.getInt(KEY_SHAPES, 2), 1, 4); }
    public void setShapes(int v) { prefs.edit().putInt(KEY_SHAPES, clamp(v, 1, 4)).apply(); }

    public int getTrail() { return clamp(prefs.getInt(KEY_TRAIL, 14), 5, 30); }
    public void setTrail(int v) { prefs.edit().putInt(KEY_TRAIL, clamp(v, 5, 30)).apply(); }

    public int getPalette() { return clamp(prefs.getInt(KEY_PALETTE, 0), 0, 3); }
    public void setPalette(int v) { prefs.edit().putInt(KEY_PALETTE, clamp(v, 0, 3)).apply(); }

    private static int clamp(int v, int min, int max) {
        return Math.max(min, Math.min(max, v));
    }
}
''')

write("MystifyView.java", '''package Boffyz.xposed.EggsterReACTV.screensavers;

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
    private static final int TARGET_FRAME_MS = 33; // ~30 fps cap for weak SoCs

    private final Paint paint = new Paint(Paint.ANTI_ALIAS_FLAG);
    private final Random rnd = new Random();

    private final float[][] px = new float[MAX_SHAPES][4];
    private final float[][] py = new float[MAX_SHAPES][4];
    private final float[][] vx = new float[MAX_SHAPES][4];
    private final float[][] vy = new float[MAX_SHAPES][4];

    private final int[][] trail = new int[MAX_TRAIL][MAX_SHAPES * 8];
    private int trailHead = 0;
    private int trailCount = 0;

    private final float[] segBuf = new float[16];

    private int shapes = 2;
    private int trailLength = 14;
    private int speedLevel = 5;
    private int paletteIndex = 0;
    private int[] colors = {0xFF00FFFF, 0xFFFF00FF};

    private float density = 1f;
    private boolean initialized = false;
    private long lastFrameMs = 0;
    private long lastDrawMs = 0;
    private float lastSpeedPx = 0f;

    public MystifyView(Context context) { this(context, null); }

    public MystifyView(Context context, AttributeSet attrs) {
        super(context, attrs);
        density = getResources().getDisplayMetrics().density;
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
        paletteIndex = prefs.getPalette();
        updateColors();

        if (shapes != oldShapes) {
            initialized = false;
            trailHead = 0;
            trailCount = 0;
        } else if (trailLength != oldTrail) {
            trailHead = 0;
            trailCount = 0;
        }
        if (trailCount > trailLength) trailCount = trailLength;

        if (initialized) {
            float newSpeedPx = speedPixels();
            if (lastSpeedPx > 0f && newSpeedPx != lastSpeedPx) {
                float scale = newSpeedPx / lastSpeedPx;
                for (int s = 0; s < shapes; s++) {
                    for (int i = 0; i < 4; i++) {
                        vx[s][i] *= scale;
                        vy[s][i] *= scale;
                    }
                }
            }
            lastSpeedPx = newSpeedPx;
        }
        invalidate();
    }

    private void updateColors() {
        switch (paletteIndex) {
            case 1:
                colors = new int[]{0xFF00FF00, 0xFF00AA00, 0xFF88FF88};
                break;
            case 2:
                colors = new int[]{0xFFFF8000, 0xFFFFFF00, 0xFFFF4000};
                break;
            case 3:
                colors = new int[]{0xFFFF0000, 0xFFFFFF00, 0xFF00FF00, 0xFF00FFFF, 0xFF0000FF, 0xFFFF00FF};
                break;
            default:
                colors = new int[]{0xFF00FFFF, 0xFFFF00FF};
                break;
        }
    }

    private float speedPixels() {
        return (30f + speedLevel * 10f) * density;
    }

    private void initShapes(int w, int h) {
        float base = speedPixels();
        lastSpeedPx = base;
        for (int s = 0; s < shapes; s++) {
            for (int i = 0; i < 4; i++) {
                px[s][i] = rnd.nextFloat() * w;
                py[s][i] = rnd.nextFloat() * h;
                double ang = rnd.nextFloat() * Math.PI * 2.0;
                float spd = base * (0.7f + rnd.nextFloat() * 0.6f);
                vx[s][i] = (float) (Math.cos(ang) * spd);
                vy[s][i] = (float) (Math.sin(ang) * spd);
            }
        }
        trailHead = 0;
        trailCount = 0;
        initialized = true;
        lastFrameMs = SystemClock.uptimeMillis();
    }

    @Override
    protected void onSizeChanged(int w, int h, int oldw, int oldh) {
        super.onSizeChanged(w, h, oldw, oldh);
        if (w > 0 && h > 0 && !initialized) initShapes(w, h);
    }

    @Override
    protected void onDraw(Canvas canvas) {
        super.onDraw(canvas);
        int w = getWidth(), h = getHeight();
        if (w <= 0 || h <= 0) { postInvalidateDelayed(TARGET_FRAME_MS); return; }
        if (!initialized) initShapes(w, h);

        long nowMs = SystemClock.uptimeMillis();
        if (lastDrawMs != 0 && nowMs - lastDrawMs < TARGET_FRAME_MS) {
            postInvalidateDelayed(TARGET_FRAME_MS - (nowMs - lastDrawMs));
            return;
        }
        lastDrawMs = nowMs;

        if (lastFrameMs == 0) lastFrameMs = nowMs;
        float dt = (nowMs - lastFrameMs) / 1000f;
        lastFrameMs = nowMs;
        if (dt > 0.05f) dt = 0.05f;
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

        float stroke = Math.max(1.5f, 2.0f * density);
        paint.setStrokeWidth(stroke);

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
                segBuf[0] = tf[o];     segBuf[1] = tf[o + 1];
                segBuf[2] = tf[o + 2]; segBuf[3] = tf[o + 3];
                segBuf[4] = tf[o + 2]; segBuf[5] = tf[o + 3];
                segBuf[6] = tf[o + 4]; segBuf[7] = tf[o + 5];
                segBuf[8] = tf[o + 4]; segBuf[9] = tf[o + 5];
                segBuf[10] = tf[o + 6]; segBuf[11] = tf[o + 7];
                segBuf[12] = tf[o + 6]; segBuf[13] = tf[o + 7];
                segBuf[14] = tf[o];     segBuf[15] = tf[o + 1];
                canvas.drawLines(segBuf, 0, 16, paint);
                base += 8;
            }
        }

        postInvalidateDelayed(TARGET_FRAME_MS);
    }
}
''')

# Update settings trail max from 40 to 30
p = os.path.join(JAVA, "MystifySettingsActivity.java")
if os.path.exists(p):
    s = open(p, encoding="utf-8").read()
    s = s.replace("TRAIL_MAX = 40", "TRAIL_MAX = 30")
    open(p, "w", encoding="utf-8").write(s)
    print("MystifySettingsActivity: TRAIL_MAX -> 30")

print("FIX3 DONE")
