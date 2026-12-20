package Boffyz.xposed.EggsterReACTV.screensavers;

import android.content.Context;
import android.graphics.Canvas;
import android.graphics.Color;
import android.graphics.Paint;
import android.util.AttributeSet;
import android.view.View;

import java.util.Random;

public class MystifyView extends View {
    private static final int MAX_SHAPES = 4;
    private static final int MAX_TRAIL = 40;
    /** Trail frames are drawn in this many alpha groups instead of one draw call each. */
    private static final int ALPHA_BUCKETS = 8;
    /** Redraw at most ~70 times a second; 90/120Hz screens do not need more for this effect. */
    private static final long MIN_FRAME_MS = 14;

    private final Paint paint = new Paint(Paint.ANTI_ALIAS_FLAG);
    private final float[] seg = new float[MAX_TRAIL * 16]; // 4 edges * 4 floats per trail frame
    private final Random rnd = new Random();

    private final float[][] px = new float[MAX_SHAPES][4];
    private final float[][] py = new float[MAX_SHAPES][4];
    private final float[][] vx = new float[MAX_SHAPES][4];
    private final float[][] vy = new float[MAX_SHAPES][4];

    private final int[][] trail = new int[MAX_TRAIL][MAX_SHAPES * 8];
    private int trailHead = 0;
    private int trailCount = 0;

    private int shapes = 2;
    private int trailLength = 22;
    private int speedLevel = 6;
    private int paletteIndex = 0;
    private int[] colors = {0xFF00FFFF, 0xFFFF00FF};

    private float density = 1f;
    private boolean initialized = false;
    private long lastFrame = 0;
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
        return (40f + speedLevel * 14f) * density;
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
        if (w <= 0 || h <= 0) { postInvalidateOnAnimation(); return; }
        if (!initialized) initShapes(w, h);

        long now = System.nanoTime();
        if (lastFrame == 0) lastFrame = now;
        float dt = (now - lastFrame) / 1000000000f;
        lastFrame = now;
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

        float stroke = Math.max(1.5f, 2.2f * density);
        paint.setStrokeWidth(stroke);
        int count = trailCount;
        int buckets = Math.min(ALPHA_BUCKETS, count);
        for (int s = 0; s < shapes; s++) {
            int rgb = colors[s % colors.length] & 0x00FFFFFF;
            int o = s * 8;
            for (int b = 0; b < buckets; b++) {
                int from = b * count / buckets;
                int to = (b + 1) * count / buckets;
                if (to <= from) continue;
                int n = 0;
                for (int f = from; f < to; f++) {
                    int[] tf = trail[(trailHead - count + f + trailLength) % trailLength];
                    for (int e = 0; e < 4; e++) {
                        int a = o + e * 2;
                        int c2 = o + ((e + 1) & 3) * 2;
                        seg[n++] = tf[a];
                        seg[n++] = tf[a + 1];
                        seg[n++] = tf[c2];
                        seg[n++] = tf[c2 + 1];
                    }
                }
                int mid = (from + to - 1) / 2;
                int alpha = 18 + (mid * 230 / Math.max(1, count - 1));
                if (alpha > 255) alpha = 255;
                paint.setColor(rgb | (alpha << 24));
                canvas.drawLines(seg, 0, n, paint);
            }
        }

        long spentMs = (System.nanoTime() - now) / 1000000L;
        postInvalidateDelayed(Math.max(1L, MIN_FRAME_MS - spentMs));
    }
}
