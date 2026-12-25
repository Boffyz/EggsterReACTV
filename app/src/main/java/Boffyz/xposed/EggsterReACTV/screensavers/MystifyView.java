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
    private static final int MAX_TRAIL = 10;
    private static final int FRAME_MS = 66; // ~15fps for weak SoCs

    private final Paint paint = new Paint(Paint.ANTI_ALIAS_FLAG);
    private final Random rnd = new Random();

    private final float[] px = new float[4];
    private final float[] py = new float[4];
    private final float[] vx = new float[4];
    private final float[] vy = new float[4];

    private final int[][] trail = new int[MAX_TRAIL][8];
    private final float[] seg = new float[MAX_TRAIL * 16];
    private int trailHead = 0;
    private int trailCount = 0;

    private int trailLength = 6;
    private int speedLevel = 3;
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
        reload();
    }

    public void reload() {
        MystifyPrefs prefs = new MystifyPrefs(getContext());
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

    private float speedPx() { return (20f + speedLevel * 8f) * density; }

    private void initShapes(int w, int h) {
        float base = speedPx();
        for (int i = 0; i < 4; i++) {
            px[i] = rnd.nextFloat() * w;
            py[i] = rnd.nextFloat() * h;
            double ang = rnd.nextFloat() * Math.PI * 2.0;
            float sp = base * (0.7f + rnd.nextFloat() * 0.6f);
            vx[i] = (float)(Math.cos(ang) * sp);
            vy[i] = (float)(Math.sin(ang) * sp);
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
        if (w <= 0 || h <= 0) { postInvalidateDelayed(FRAME_MS); return; }
        if (!init) initShapes(w, h);

        long now = SystemClock.uptimeMillis();
        if (lastDraw != 0) {
            long elapsed = now - lastDraw;
            if (elapsed < FRAME_MS) {
                postInvalidateDelayed(FRAME_MS - elapsed);
                return;
            }
        }
        lastDraw = now;

        float dt = (now - lastTime) / 1000f;
        lastTime = now;
        if (dt > 0.1f) dt = 0.1f;
        if (dt <= 0f) dt = 0.016f;

        for (int i = 0; i < 4; i++) {
            px[i] += vx[i] * dt;
            py[i] += vy[i] * dt;
            if (px[i] < 0f) { px[i] = 0f; vx[i] = Math.abs(vx[i]); }
            if (px[i] > w) { px[i] = w; vx[i] = -Math.abs(vx[i]); }
            if (py[i] < 0f) { py[i] = 0f; vy[i] = Math.abs(vy[i]); }
            if (py[i] > h) { py[i] = h; vy[i] = -Math.abs(vy[i]); }
        }

        int[] frame = trail[trailHead];
        for (int i = 0; i < 4; i++) {
            frame[i * 2] = (int) px[i];
            frame[i * 2 + 1] = (int) py[i];
        }
        trailHead = (trailHead + 1) % trailLength;
        if (trailCount < trailLength) trailCount++;

        paint.setStrokeWidth(Math.max(1.5f, 2f * density));
        int count = trailCount;
        float[] seg = this.seg;
        for (int f = 0; f < count; f++) {
            int idx = (trailHead - count + f + trailLength) % trailLength;
            int[] tf = trail[idx];
            int alpha = 30 + (f * 220 / Math.max(1, count - 1));
            if (alpha > 255) alpha = 255;
            int c = colors[0];
            paint.setColor((c & 0x00FFFFFF) | (alpha << 24));
            int off = 0;
            for (int i = 0; i < 4; i++) {
                int j = (i + 1) % 4;
                seg[off++] = tf[i * 2];
                seg[off++] = tf[i * 2 + 1];
                seg[off++] = tf[j * 2];
                seg[off++] = tf[j * 2 + 1];
            }
            canvas.drawLines(seg, 0, 16, paint);
        }
        postInvalidateDelayed(FRAME_MS);
    }
}
