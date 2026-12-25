package Boffyz.xposed.EggsterReACTV.screensavers;

import android.content.Context;
import android.graphics.Canvas;
import android.graphics.Color;
import android.graphics.Paint;
import android.os.SystemClock;
import android.util.AttributeSet;
import android.view.View;

import java.util.Random;

public class MystifyView extends View {
    private static final int MAX_SHAPES = 2;
    private static final int MAX_TRAIL = 16;
    private static final int FRAME_MS = 50; // ~20fps for weak SoCs

    private final Paint paint = new Paint(Paint.ANTI_ALIAS_FLAG);
    private final Random rnd = new Random();

    private final float[][] px = new float[MAX_SHAPES][4];
    private final float[][] py = new float[MAX_SHAPES][4];
    private final float[][] vx = new float[MAX_SHAPES][4];
    private final float[][] vy = new float[MAX_SHAPES][4];

    private final int[][] trail = new int[MAX_TRAIL][MAX_SHAPES * 8];
    private final float[] seg = new float[MAX_TRAIL * MAX_SHAPES * 16];
    private int trailHead = 0;
    private int trailCount = 0;

    private int shapes = 1;
    private int trailLength = 10;
    private int speedLevel = 4;
    private int[] colors = {0xFF00FFFF, 0xFFFF00FF};
    private float density = 1f;
    private boolean init = false;
    private long lastTime = 0;
    private long lastDraw = 0;

    public MystifyView(Context c) { this(c, null); }
    public MystifyView(Context c, AttributeSet a) {
        super(c, a);
        density = c.getResources().getDisplayMetrics().density;
        setBackgroundColor(Color.BLACK);
        paint.setStyle(Paint.Style.STROKE);
        paint.setStrokeJoin(Paint.Join.ROUND);
        paint.setStrokeCap(Paint.Cap.ROUND);
        if (android.os.Build.VERSION.SDK_INT >= 11) {
            setLayerType(View.LAYER_TYPE_HARDWARE, null);
        }
        reload();
    }

    public void reload() {
        MystifyPrefs prefs = new MystifyPrefs(getContext());
        shapes = prefs.getShapes();
        trailLength = prefs.getTrail();
        speedLevel = prefs.getSpeed();
        int p = prefs.getPalette();
        if (p == 1) colors = new int[]{0xFF00FF00, 0xFF00AA00};
        else if (p == 2) colors = new int[]{0xFFFF8000, 0xFFFFFF00};
        else if (p == 3) colors = new int[]{0xFFFF0000, 0xFFFFFF00, 0xFF00FF00, 0xFF00FFFF, 0xFF0000FF, 0xFFFF00FF};
        else colors = new int[]{0xFF00FFFF, 0xFFFF00FF};
        init = false;
        trailHead = 0;
        trailCount = 0;
        invalidate();
    }

    private float speedPx() { return (24f + speedLevel * 8f) * density; }

    private void initShapes(int w, int h) {
        float base = speedPx();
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

    @Override
    protected void onSizeChanged(int w, int h, int ow, int oh) {
        super.onSizeChanged(w, h, ow, oh);
        if (w > 0 && h > 0 && !init) initShapes(w, h);
    }

    @Override
    protected void onDraw(Canvas canvas) {
        super.onDraw(canvas);
        int w = getWidth(), h = getHeight();
        if (w <= 0 || h <= 0) { postInvalidateOnAnimation(); return; }
        if (!init) initShapes(w, h);

        long now = SystemClock.uptimeMillis();
        if (lastDraw != 0 && now - lastDraw < FRAME_MS) {
            postInvalidateOnAnimation();
            return;
        }
        lastDraw = now;

        float dt = (now - lastTime) / 1000f;
        lastTime = now;
        if (dt > 0.08f) dt = 0.08f;
        if (dt <= 0f) dt = 0.02f;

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
        float[] seg = this.seg;
        for (int f = 0; f < count; f++) {
            int idx = (trailHead - count + f + trailLength) % trailLength;
            int[] tf = trail[idx];
            int alpha = 18 + (f * 230 / Math.max(1, count - 1));
            if (alpha > 255) alpha = 255;
            int off = 0;
            for (int s = 0; s < shapes; s++) {
                int c = colors[s % colors.length];
                paint.setColor((c & 0x00FFFFFF) | (alpha << 24));
                int o = s * 8;
                seg[off++] = tf[o];     seg[off++] = tf[o + 1];
                seg[off++] = tf[o + 2]; seg[off++] = tf[o + 3];
                seg[off++] = tf[o + 2]; seg[off++] = tf[o + 3];
                seg[off++] = tf[o + 4]; seg[off++] = tf[o + 5];
                seg[off++] = tf[o + 4]; seg[off++] = tf[o + 5];
                seg[off++] = tf[o + 6]; seg[off++] = tf[o + 7];
                seg[off++] = tf[o + 6]; seg[off++] = tf[o + 7];
                seg[off++] = tf[o];     seg[off++] = tf[o + 1];
                canvas.drawLines(seg, off - 16, 16, paint);
            }
        }
        postInvalidateOnAnimation();
    }
}
