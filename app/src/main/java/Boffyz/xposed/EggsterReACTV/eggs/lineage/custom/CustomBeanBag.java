package Boffyz.xposed.EggsterReACTV.eggs.lineage.custom;

import android.app.Activity;
import android.content.Context;
import android.graphics.Bitmap;
import android.graphics.BitmapFactory;
import android.graphics.Canvas;
import android.graphics.Paint;
import android.os.Bundle;
import android.view.MotionEvent;
import android.view.View;

import java.util.ArrayList;
import java.util.Random;

import Boffyz.xposed.EggsterReACTV.R;

public class CustomBeanBag extends Activity {

    @Override
    protected void onCreate(Bundle savedInstanceState) {
        super.onCreate(savedInstanceState);
        setContentView(new BeanView(this));
    }

    static class Bean {
        float x, y, vx, vy, angle, spin, size;
    }

    static class BeanView extends View {
        private final Bitmap bean;
        private final ArrayList<Bean> beans = new ArrayList<>();
        private final Paint paint = new Paint(Paint.ANTI_ALIAS_FLAG | Paint.FILTER_BITMAP_FLAG);
        private final Random rnd = new Random();
        private final float density;
        private long lastTime;

        BeanView(Context c) {
            super(c);
            density = c.getResources().getDisplayMetrics().density;
            Bitmap src = BitmapFactory.decodeResource(c.getResources(), R.drawable.splash);
            if (src != null) {
                int target = (int) (48 * density);
                float scale = (float) target / Math.max(src.getWidth(), src.getHeight());
                int w = Math.max(1, Math.round(src.getWidth() * scale));
                int h = Math.max(1, Math.round(src.getHeight() * scale));
                bean = Bitmap.createScaledBitmap(src, w, h, true);
            } else {
                bean = null;
            }
            setBackgroundColor(0xFF000000);
        }

        @Override
        protected void onSizeChanged(int w, int h, int oldw, int oldh) {
            super.onSizeChanged(w, h, oldw, oldh);
            if (beans.isEmpty()) {
                for (int i = 0; i < 12; i++) spawn(w, h);
            }
        }

        private void spawn(int w, int h) {
            Bean b = new Bean();
            b.size = 48 * density;
            b.x = rnd.nextFloat() * Math.max(1, w);
            b.y = rnd.nextFloat() * Math.max(1, h * 0.5f);
            b.vx = (rnd.nextFloat() - 0.5f) * 600 * density;
            b.vy = rnd.nextFloat() * 400 * density;
            b.angle = rnd.nextFloat() * 360;
            b.spin = (rnd.nextFloat() - 0.5f) * 360;
            beans.add(b);
        }

        @Override
        public boolean onTouchEvent(MotionEvent e) {
            if (e.getActionMasked() == MotionEvent.ACTION_DOWN) {
                Bean b = new Bean();
                b.size = 48 * density;
                b.x = e.getX();
                b.y = e.getY();
                b.vx = (rnd.nextFloat() - 0.5f) * 600 * density;
                b.vy = -rnd.nextFloat() * 600 * density;
                b.angle = 0;
                b.spin = (rnd.nextFloat() - 0.5f) * 360;
                beans.add(b);
                invalidate();
            }
            return true;
        }

        @Override
        protected void onDraw(Canvas canvas) {
            long now = System.currentTimeMillis();
            if (lastTime == 0) lastTime = now;
            float dt = Math.min(0.05f, (now - lastTime) / 1000f);
            lastTime = now;
            int w = getWidth();
            int h = getHeight();
            float gravity = 1500 * density;
            for (Bean b : beans) {
                b.vy += gravity * dt;
                b.x += b.vx * dt;
                b.y += b.vy * dt;
                b.angle += b.spin * dt;
                float half = b.size / 2f;
                if (b.x < half) { b.x = half; b.vx = Math.abs(b.vx) * 0.8f; }
                if (b.x > w - half) { b.x = w - half; b.vx = -Math.abs(b.vx) * 0.8f; }
                if (b.y > h - half) { b.y = h - half; b.vy = -Math.abs(b.vy) * 0.75f; b.vx *= 0.98f; }
                if (b.y < half) { b.y = half; b.vy = Math.abs(b.vy) * 0.8f; }
                if (bean != null) {
                    canvas.save();
                    canvas.translate(b.x, b.y);
                    canvas.rotate(b.angle);
                    float scale = b.size / Math.max(bean.getWidth(), bean.getHeight());
                    canvas.scale(scale, scale);
                    canvas.drawBitmap(bean, -bean.getWidth() / 2f, -bean.getHeight() / 2f, paint);
                    canvas.restore();
                }
            }
            postInvalidateOnAnimation();
        }
    }
}
