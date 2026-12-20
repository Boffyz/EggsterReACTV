import os

RES = "app/src/main/res"
JAVA = "app/src/main/java/Boffyz/xposed/EggsterReACTV"

def write(path, text):
    full = path if path.startswith("app/") else os.path.join(JAVA, path)
    os.makedirs(os.path.dirname(full), exist_ok=True)
    with open(full, "w", encoding="utf-8") as f:
        f.write(text)
    print("wrote", full)

views = '''package Boffyz.xposed.EggsterReACTV.screensavers;

import android.content.Context;
import android.graphics.Canvas;
import android.graphics.Color;
import android.graphics.Paint;
import android.graphics.Path;
import android.view.View;

import java.util.ArrayDeque;
import java.util.ArrayList;
import java.util.Collections;
import java.util.List;
import java.util.Random;

public final class Win95Views {
    private Win95Views() {}

    public static View create(Context c, int mode) {
        if (mode == 1) return new PipesView(c);
        if (mode == 2) return new FlowerBoxView(c);
        return new MystifyView(c);
    }

    /* ================= MYSTIFY ================= */
    static class MystifyView extends View {
        private static final int TRAIL = 22;
        private final Paint paint = new Paint(Paint.ANTI_ALIAS_FLAG);
        private final int[][] px = new int[2][4], py = new int[2][4];
        private final int[][] vx = new int[2][4], vy = new int[2][4];
        private final int[] colors = { 0xFF00FFFF, 0xFFFF00FF };
        private final ArrayDeque<int[]> history = new ArrayDeque<>();
        private boolean init = false;
        private long last;

        public MystifyView(Context c) {
            super(c);
            setBackgroundColor(0xFF000000);
        }

        private void initBounds() {
            int w = Math.max(1, getWidth()), h = Math.max(1, getHeight());
            float d = getResources().getDisplayMetrics().density;
            Random r = new Random();
            for (int p = 0; p < 2; p++) {
                for (int i = 0; i < 4; i++) {
                    px[p][i] = r.nextInt(w);
                    py[p][i] = r.nextInt(h);
                    int sx = (int)((r.nextFloat() * 4f + 2.5f) * d) + 1;
                    int sy = (int)((r.nextFloat() * 4f + 2.5f) * d) + 1;
                    vx[p][i] = r.nextBoolean() ? sx : -sx;
                    vy[p][i] = r.nextBoolean() ? sy : -sy;
                }
            }
            init = true;
        }

        @Override protected void onDraw(Canvas canvas) {
            if (!init) initBounds();
            int w = getWidth(), h = getHeight();
            if (w == 0 || h == 0) { postInvalidateOnAnimation(); return; }

            long now = System.currentTimeMillis();
            int steps = last == 0 ? 1 : Math.max(1, Math.min(3, (int)((now - last) / 16)));
            last = now;

            for (int s = 0; s < steps; s++) {
                for (int p = 0; p < 2; p++) {
                    for (int i = 0; i < 4; i++) {
                        px[p][i] += vx[p][i];
                        py[p][i] += vy[p][i];
                        if (px[p][i] < 0) { px[p][i] = 0; vx[p][i] = Math.abs(vx[p][i]); }
                        if (px[p][i] > w) { px[p][i] = w; vx[p][i] = -Math.abs(vx[p][i]); }
                        if (py[p][i] < 0) { py[p][i] = 0; vy[p][i] = Math.abs(vy[p][i]); }
                        if (py[p][i] > h) { py[p][i] = h; vy[p][i] = -Math.abs(vy[p][i]); }
                    }
                }
            }

            int[] snap = new int[16];
            int k = 0;
            for (int p = 0; p < 2; p++) {
                for (int i = 0; i < 4; i++) {
                    snap[k++] = px[p][i];
                    snap[k++] = py[p][i];
                }
            }
            history.addLast(snap);
            while (history.size() > TRAIL) history.removeFirst();

            int n = history.size();
            int idx = 0;
            Path path = new Path();
            for (int[] frame : history) {
                int alpha = Math.max(12, (idx + 1) * 220 / n);
                for (int p = 0; p < 2; p++) {
                    int off = p * 8;
                    path.reset();
                    path.moveTo(frame[off], frame[off + 1]);
                    path.lineTo(frame[off + 2], frame[off + 3]);
                    path.lineTo(frame[off + 4], frame[off + 5]);
                    path.lineTo(frame[off + 6], frame[off + 7]);
                    path.close();
                    paint.setStyle(Paint.Style.STROKE);
                    paint.setStrokeWidth(2.5f * getResources().getDisplayMetrics().density);
                    paint.setColor((colors[p] & 0x00FFFFFF) | (alpha << 24));
                    canvas.drawPath(path, paint);
                }
                idx++;
            }
            postInvalidateOnAnimation();
        }
    }

    /* ================= 3D PIPES ================= */
    static class PipesView extends View {
        static class Seg {
            float x1, y1, z1, x2, y2, z2, zm;
            int color;
        }
        static class Joint {
            float x, y, z, zr;
            int color;
        }

        private static final int N = 6;
        private static final int MAX_SEG = 110;
        private final boolean[][][] occ = new boolean[N][N][N];
        private final List<Seg> segs = new ArrayList<>();
        private final List<Joint> joints = new ArrayList<>();
        private final List<Seg> drawSegs = new ArrayList<>();
        private final List<Joint> drawJoints = new ArrayList<>();
        private final Paint paint = new Paint(Paint.ANTI_ALIAS_FLAG);
        private final int[] palette = {
                0xFF00FFFF, 0xFFFF00FF, 0xFFFFFF00, 0xFF00FF00,
                0xFFFF4040, 0xFF4080FF, 0xFFFFFFFF, 0xFFA0A0A0,
                0xFF00A0A0, 0xFFFF8000, 0xFFC000C0, 0xFF80FF80
        };

        private int cx, cy, cz, dx, dy, dz, color, left;
        private long last;
        private float angleY = 0f;
        private final Random rnd = new Random();

        public PipesView(Context c) {
            super(c);
            setBackgroundColor(0xFF000000);
            reset();
        }

        private void reset() {
            for (int x = 0; x < N; x++)
                for (int y = 0; y < N; y++)
                    for (int z = 0; z < N; z++)
                        occ[x][y][z] = false;
            segs.clear();
            joints.clear();
            cx = N / 2; cy = 0; cz = N / 2;
            dx = 0; dy = 1; dz = 0;
            occ[cx][cy][cz] = true;
            color = palette[rnd.nextInt(palette.length)];
            left = 35 + rnd.nextInt(45);
        }

        private boolean valid(int x, int y, int z) {
            return x >= 0 && x < N && y >= 0 && y < N && z >= 0 && z < N && !occ[x][y][z];
        }

        private float gx(int i) { return (i - (N - 1) / 2f) * 2.2f; }

        private void advance() {
            if (segs.size() >= MAX_SEG || left <= 0) { reset(); return; }

            int ndx = dx, ndy = dy, ndz = dz;
            if (segs.size() > 2 && rnd.nextFloat() < 0.28f) {
                if (dx != 0) { ndx = 0; ndy = rnd.nextBoolean() ? 1 : -1; }
                else if (dy != 0) { ndy = 0; ndz = rnd.nextBoolean() ? 1 : -1; }
                else { ndz = 0; ndx = rnd.nextBoolean() ? 1 : -1; }
            }

            int nx = cx + ndx, ny = cy + ndy, nz = cz + ndz;
            if (!valid(nx, ny, nz)) {
                // try all perpendiculars
                int[][] dirs = {{1,0,0},{-1,0,0},{0,1,0},{0,-1,0},{0,0,1},{0,0,-1}};
                boolean found = false;
                for (int t = 0; t < 6; t++) {
                    int[] d = dirs[rnd.nextInt(6)];
                    if ((d[0] != 0 && dx != 0) || (d[1] != 0 && dy != 0) || (d[2] != 0 && dz != 0)) continue;
                    if (valid(cx + d[0], cy + d[1], cz + d[2])) {
                        nx = cx + d[0]; ny = cy + d[1]; nz = cz + d[2];
                        ndx = d[0]; ndy = d[1]; ndz = d[2];
                        found = true;
                        break;
                    }
                }
                if (!found) { reset(); return; }
            }

            if (ndx != dx || ndy != dy || ndz != dz) {
                Joint j = new Joint();
                j.x = gx(cx); j.y = gx(cy); j.z = gx(cz);
                j.color = color;
                joints.add(j);
                if (rnd.nextFloat() < 0.35f) color = palette[rnd.nextInt(palette.length)];
            }

            Seg s = new Seg();
            s.x1 = gx(cx); s.y1 = gx(cy); s.z1 = gx(cz);
            s.x2 = gx(nx); s.y2 = gx(ny); s.z2 = gx(nz);
            s.color = color;
            segs.add(s);

            cx = nx; cy = ny; cz = nz;
            dx = ndx; dy = ndy; dz = ndz;
            occ[cx][cy][cz] = true;
            left--;
        }

        private void rotate(float x, float y, float z, float[] out) {
            float cyA = (float)Math.cos(angleY), syA = (float)Math.sin(angleY);
            float x1 = x * cyA - z * syA;
            float z1 = x * syA + z * cyA;
            float cxA = (float)Math.cos(0.45f), sxA = (float)Math.sin(0.45f);
            out[0] = x1;
            out[1] = y * cxA - z1 * sxA;
            out[2] = y * sxA + z1 * cxA;
        }

        private void project(float rx, float ry, float rz, float scale, float[] out) {
            float dist = 13.5f;
            float p = dist / Math.max(0.1f, dist + rz);
            out[0] = rx * p * scale;
            out[1] = ry * p * scale;
            out[2] = rz;
            out[3] = p;
        }

        @Override protected void onDraw(Canvas canvas) {
            long now = System.currentTimeMillis();
            int steps = last == 0 ? 1 : Math.max(1, Math.min(4, (int)((now - last) / 35)));
            last = now;
            for (int i = 0; i < steps; i++) advance();

            angleY += 0.012f * steps;

            float scale = Math.min(getWidth(), getHeight()) * 0.085f;
            float ox = getWidth() / 2f, oy = getHeight() / 2f;
            float[] a = new float[4], b = new float[4], r1 = new float[3], r2 = new float[3];

            drawSegs.clear();
            for (Seg s : segs) {
                rotate(s.x1, s.y1, s.z1, r1);
                rotate(s.x2, s.y2, s.z2, r2);
                Seg d = new Seg();
                project(r1[0], r1[1], r1[2], scale, a);
                project(r2[0], r2[1], r2[2], scale, b);
                d.x1 = ox + a[0]; d.y1 = oy + a[1];
                d.x2 = ox + b[0]; d.y2 = oy + b[1];
                d.zm = (a[2] + b[2]) / 2f;
                d.color = s.color;
                d.z1 = a[3]; // store perspective in z1
                drawSegs.add(d);
            }
            Collections.sort(drawSegs, (s1, s2) -> Float.compare(s2.zm, s1.zm));

            for (Seg s : drawSegs) {
                float w = Math.max(2f, 18f * s.z1 * (scale / 60f));
                paint.setStrokeCap(Paint.Cap.ROUND);
                paint.setStyle(Paint.Style.STROKE);
                paint.setStrokeWidth(w);
                paint.setColor(s.color);
                canvas.drawLine(s.x1, s.y1, s.x2, s.y2, paint);

                // highlight
                paint.setStrokeWidth(Math.max(1f, w * 0.28f));
                int rr = Math.min(255, Color.red(s.color) + 90);
                int gg = Math.min(255, Color.green(s.color) + 90);
                int bb = Math.min(255, Color.blue(s.color) + 90);
                paint.setColor(Color.rgb(rr, gg, bb));
                canvas.drawLine(s.x1 - w * 0.18f, s.y1 - w * 0.18f,
                                s.x2 - w * 0.18f, s.y2 - w * 0.18f, paint);
            }

            drawJoints.clear();
            for (Joint j : joints) {
                rotate(j.x, j.y, j.z, r1);
                project(r1[0], r1[1], r1[2], scale, a);
                Joint d = new Joint();
                d.x = ox + a[0]; d.y = oy + a[1]; d.zr = a[2];
                d.color = j.color;
                d.z = a[3];
                drawJoints.add(d);
            }
            Collections.sort(drawJoints, (j1, j2) -> Float.compare(j2.zr, j1.zr));
            for (Joint j : drawJoints) {
                float rad = Math.max(3f, 11f * j.z * (scale / 60f));
                paint.setStyle(Paint.Style.FILL);
                paint.setColor(j.color);
                canvas.drawCircle(j.x, j.y, rad, paint);
                paint.setColor(0x55FFFFFF);
                canvas.drawCircle(j.x - rad * 0.28f, j.y - rad * 0.28f, rad * 0.38f, paint);
            }

            postInvalidateOnAnimation();
        }
    }

    /* ================= 3D FLOWERBOX ================= */
    static class FlowerBoxView extends View {
        static class Quad {
            float[] x = new float[4], y = new float[4];
            float z;
            int color;
        }
        private static final int US = 16, VS = 24;
        private final float[][] pts = new float[US * VS][4];
        private final List<Quad> quads = new ArrayList<>();
        private final Paint paint = new Paint(Paint.ANTI_ALIAS_FLAG);
        private final Path path = new Path();
        private final long start = System.currentTimeMillis();

        public FlowerBoxView(Context c) {
            super(c);
            setBackgroundColor(0xFF000000);
            for (int i = 0; i < US * VS * 4; i++) { }
            for (int i = 0; i < (US) * (VS); i++) quads.add(new Quad());
        }

        @Override protected void onDraw(Canvas canvas) {
            float t = (System.currentTimeMillis() - start) / 1000f;
            float rotY = t * 0.7f;
            float rotX = 0.55f + 0.25f * (float)Math.sin(t * 0.45f);
            float cy = (float)Math.cos(rotY), sy = (float)Math.sin(rotY);
            float cx = (float)Math.cos(rotX), sx = (float)Math.sin(rotX);

            float k = 3f + 2f * (float)Math.sin(t * 0.35f);
            float scale = Math.min(getWidth(), getHeight()) * 0.29f;
            float ox = getWidth() / 2f, oy = getHeight() / 2f;
            float dist = 7.5f;

            for (int i = 0; i < US; i++) {
                double u = i * Math.PI * 2.0 / US;
                for (int j = 0; j < VS; j++) {
                    double v = j * Math.PI * 2.0 / VS;
                    double petal = Math.cos(k * v + t * 0.8);
                    double rad = 1.05 + 0.75 * petal;
                    float px = (float)(rad * Math.cos(u) * (1 + 0.28 * Math.sin(3 * v + t)));
                    float py = (float)(rad * Math.sin(u) * (1 + 0.28 * Math.cos(3 * v - t)));
                    float pz = (float)(0.85 * Math.sin(k * v + t * 0.8) + 0.45 * Math.sin(u * 2 + t * 1.1));

                    float x1 = px * cy - pz * sy;
                    float z1 = px * sy + pz * cy;
                    float y1 = py * cx - z1 * sx;
                    float z2 = py * sx + z1 * cx;

                    float persp = dist / Math.max(0.1f, dist + z2);
                    float[] p = pts[i * VS + j];
                    p[0] = ox + x1 * persp * scale;
                    p[1] = oy + y1 * persp * scale;
                    p[2] = z2;
                    p[3] = v > 0 ? (float)(v / (Math.PI * 2.0)) : 0;
                }
            }

            int qi = 0;
            for (int i = 0; i < US; i++) {
                int i2 = (i + 1) % US;
                for (int j = 0; j < VS; j++) {
                    int j2 = (j + 1) % VS;
                    float[] a = pts[i * VS + j];
                    float[] b = pts[i2 * VS + j];
                    float[] c = pts[i2 * VS + j2];
                    float[] d = pts[i * VS + j2];
                    Quad q = quads.get(qi++);
                    q.x[0] = a[0]; q.y[0] = a[1];
                    q.x[1] = b[0]; q.y[1] = b[1];
                    q.x[2] = c[0]; q.y[2] = c[1];
                    q.x[3] = d[0]; q.y[3] = d[1];
                    q.z = (a[2] + b[2] + c[2] + d[2]) * 0.25f;
                    float hue = (a[3] * 360f + t * 40f) % 360f;
                    float val = 0.55f + 0.45f * (float)(0.5 + 0.5 * Math.sin((j + i) * 0.6 + t * 1.5));
                    q.color = Color.HSVToColor(new float[]{ hue, 0.82f, val });
                }
            }

            Collections.sort(quads, (q1, q2) -> Float.compare(q2.z, q1.z));

            for (Quad q : quads) {
                path.reset();
                path.moveTo(q.x[0], q.y[0]);
                path.lineTo(q.x[1], q.y[1]);
                path.lineTo(q.x[2], q.y[2]);
                path.lineTo(q.x[3], q.y[3]);
                path.close();
                paint.setStyle(Paint.Style.FILL);
                paint.setColor(q.color);
                canvas.drawPath(path, paint);
                paint.setStyle(Paint.Style.STROKE);
                paint.setStrokeWidth(0.8f);
                paint.setColor((q.color & 0x00FFFFFF) | 0x44000000);
                canvas.drawPath(path, paint);
            }

            postInvalidateOnAnimation();
        }
    }
}
'''
write("screensavers/Win95Views.java", views)

dream_base = '''package Boffyz.xposed.EggsterReACTV.screensavers;

import android.service.dreams.DreamService;

public class Win95DreamService extends DreamService {
    public static final String EXTRA_MODE = "win95_mode";
    public static final int MODE_MYSTIFY = 0;
    public static final int MODE_PIPES = 1;
    public static final int MODE_FLOWERBOX = 2;

    protected int getMode() { return MODE_MYSTIFY; }

    @Override
    public void onAttachedToWindow() {
        super.onAttachedToWindow();
        setFullscreen(true);
        setInteractive(false);
        setContentView(Win95Views.create(this, getMode()));
    }
}
'''
write("screensavers/Win95DreamService.java", dream_base)

for cls, mode in [("Win95MystifyService", 0), ("Win95PipesService", 1), ("Win95FlowerBoxService", 2)]:
    write("screensavers/" + cls + ".java",
'''package Boffyz.xposed.EggsterReACTV.screensavers;

public class %s extends Win95DreamService {
    @Override protected int getMode() { return %d; }
}
''' % (cls, mode))

preview = '''package Boffyz.xposed.EggsterReACTV.screensavers;

import android.app.Activity;
import android.os.Bundle;

public class Win95PreviewActivity extends Activity {
    @Override
    protected void onCreate(Bundle savedInstanceState) {
        super.onCreate(savedInstanceState);
        int mode = getIntent() != null
                ? getIntent().getIntExtra(Win95DreamService.EXTRA_MODE, 0)
                : 0;
        setContentView(Win95Views.create(this, mode));
    }
}
'''
write("screensavers/Win95PreviewActivity.java", preview)

for name in ["mystify_dream.xml", "pipes_dream.xml", "flowerbox_dream.xml"]:
    write(os.path.join(RES, "xml", name),
'''<?xml version="1.0" encoding="utf-8"?>
<dream xmlns:android="http://schemas.android.com/apk/res/android" />
''')

print("PART 1 DONE")
