import os, re, sys, glob
import xml.etree.ElementTree as ET

RES = "app/src/main/res"
JAVA = "app/src/main/java/Boffyz/xposed/EggsterReACTV"

# --- 0. require the image ---
img_candidates = [
    os.path.join(RES, "drawable-nodpi/custom_lineage_icon.png"),
    os.path.join(RES, "drawable/custom_lineage_icon.png"),
]
if not any(os.path.exists(p) for p in img_candidates):
    print("ERROR: custom_lineage_icon.png missing.")
    print("Save your image as app/src/main/res/drawable-nodpi/custom_lineage_icon.png first.")
    sys.exit(1)

# --- 1. GB theme: kill selectableItemBackground ripple/amber overlay ---
p = os.path.join(RES, "values/themes_gingerbread.xml")
s = open(p, encoding="utf-8").read()
s = re.sub(r'(<item name="(?:android:)?selectableItemBackground(?:Borderless)?">)[^<]+(</item>)',
           r'\1@android:color/transparent\2', s)
open(p, "w", encoding="utf-8").write(s)
print("GB: selectableItemBackground -> transparent")

# --- 2. extras_footer: give lineage title an id ---
p = os.path.join(RES, "layout/extras_footer.xml")
s = open(p, encoding="utf-8").read()
if 'android:id="@+id/extras_lineage_title"' not in s:
    s = re.sub(r'(<TextView\s+[^>]*?)(android:text="@string/extras_lineage_title")',
               r'\1android:id="@+id/extras_lineage_title"\n                \2', s, count=1, flags=re.S)
    open(p, "w", encoding="utf-8").write(s)
    print("extras_footer: added extras_lineage_title id")
else:
    print("extras_footer: id already present")

# --- 3. Manifest: add custom activities ---
p = "app/src/main/AndroidManifest.xml"
s = open(p, encoding="utf-8").read()
if "CustomLineageActivity" not in s:
    insert = '''        <activity
                android:name=".eggs.lineage.custom.CustomLineageActivity"
                android:exported="false"
                android:label="Custom Lineage"
                android:theme="@style/Theme.Wallpaper" />
        <activity
                android:name=".eggs.lineage.custom.CustomBeanBag"
                android:exported="false"
                android:label="Custom BeanBag"
                android:theme="@android:style/Theme.DeviceDefault.NoActionBar.Fullscreen" />
'''
    s = s.replace("    </application>", insert + "    </application>", 1)
    open(p, "w", encoding="utf-8").write(s)
    print("manifest: added CustomLineageActivity + CustomBeanBag")
else:
    print("manifest: already present")

# --- 4. Write CustomLineageActivity.java ---
custom_dir = os.path.join(JAVA, "eggs/lineage/custom")
os.makedirs(custom_dir, exist_ok=True)

custom_activity = '''package Boffyz.xposed.EggsterReACTV.eggs.lineage.custom;

import Boffyz.xposed.EggsterReACTV.EggNav;
import Boffyz.xposed.EggsterReACTV.R;
import Boffyz.xposed.EggsterReACTV.eggs.lineage.squid.Ocquarium;

import android.animation.TimeAnimator;
import android.app.Activity;
import android.content.ActivityNotFoundException;
import android.content.Context;
import android.content.Intent;
import android.graphics.Bitmap;
import android.graphics.Canvas;
import android.graphics.Color;
import android.graphics.ColorFilter;
import android.graphics.Paint;
import android.graphics.drawable.Drawable;
import android.os.Bundle;
import android.util.Log;
import android.view.MotionEvent;
import android.view.MotionEvent.PointerCoords;
import android.view.View;
import android.view.ViewConfiguration;
import android.widget.FrameLayout;

public class CustomLineageActivity extends Activity {
    private FrameLayout mLayout;
    private TimeAnimator mAnim;
    private PBackground mBG;
    private long mTouchHeld = 0;
    private int mTapCount;
    private static final int BASE_SCALE = 50;
    private static final long LONG_PRESS_TIMEOUT = ViewConfiguration.getLongPressTimeout();

    private class PBackground extends Drawable {
        private float mRadius, mX, mY, mDP;
        private int[] mPalette;
        private int mDarkest;
        private float mOffset;
        private final Bitmap mLogoBitmap;
        private final Paint mLogoPaint = new Paint();
        private final Paint mPaint = new Paint();

        public PBackground(Context context) {
            randomizePalette();
            Drawable logo = context.getResources().getDrawable(
                    R.drawable.custom_lineage_icon, context.getTheme());
            int w = Math.max(1, logo.getIntrinsicWidth());
            int h = Math.max(1, logo.getIntrinsicHeight());
            int max = 540;
            float scale = Math.min((float) max / w, (float) max / h);
            int bw = Math.max(1, Math.round(w * scale));
            int bh = Math.max(1, Math.round(h * scale));
            Bitmap tmp = Bitmap.createBitmap(bw, bh, Bitmap.Config.ARGB_8888);
            Canvas c = new Canvas(tmp);
            logo.setBounds(0, 0, bw, bh);
            logo.draw(c);
            mLogoBitmap = tmp;
            mLogoPaint.setFilterBitmap(true);
        }

        public void setRadius(float r) { this.mRadius = Math.max(48 * mDP, r); }
        public void setPosition(float x, float y) { this.mX = x; this.mY = y; }
        public void setOffset(float o) { this.mOffset = o; }

        public float lum(int rgb) {
            return ((Color.red(rgb) * 299f) + (Color.green(rgb) * 587f) + (Color.blue(rgb) * 114f)) / 1000f;
        }

        public void randomizePalette() {
            final int slots = 2 + (int)(Math.random() * 2);
            float[] color = new float[] { (float) Math.random() * 360f, 1f, 1f };
            mPalette = new int[slots];
            mDarkest = 0;
            for (int i = 0; i < slots; i++) {
                mPalette[i] = Color.HSVToColor(color);
                color[0] += 360f / slots;
                if (lum(mPalette[i]) < lum(mPalette[mDarkest])) mDarkest = i;
            }
        }

        @Override
        public void draw(Canvas canvas) {
            if (mDP == 0) mDP = getResources().getDisplayMetrics().density;
            final float width = canvas.getWidth();
            final float height = canvas.getHeight();
            if (mRadius == 0) {
                setPosition(width / 2, height / 2);
                setRadius(width / 7);
            }
            final float inner_w = mRadius * 0.667f;
            final Paint paint = mPaint;
            paint.reset();
            paint.setStrokeCap(Paint.Cap.BUTT);
            canvas.translate(mX, mY);
            float w = Math.max(canvas.getWidth(), canvas.getHeight()) * 1.414f;
            paint.setStyle(Paint.Style.FILL);
            int i = 0;
            final float maxDist = (float) Math.hypot(Math.max(mX, width - mX),
                    Math.max(mY, height - mY));
            while (w > mRadius * 1.55 + inner_w * 1.55) {
                final float step = inner_w * (1.1f + (float) Math.sin((i / 20f + mOffset) * 3.14159f));
                final float nextW = w - step;
                if (nextW / 2 < maxDist) {
                    paint.setColor(0xFF000000 | mPalette[i % mPalette.length]);
                    canvas.drawOval(-w / 2, -w / 2, w / 2, w / 2, paint);
                }
                w = nextW;
                i++;
            }
            paint.setColor(0xFF000000 | mPalette[(mDarkest + 1) % mPalette.length]);
            canvas.drawOval(-mRadius, -mRadius, mRadius, mRadius, paint);

            if (mLogoBitmap != null) {
                canvas.save();
                float target = mRadius * 2.2f;
                float scale = target / Math.max(1,
                        Math.max(mLogoBitmap.getWidth(), mLogoBitmap.getHeight()));
                canvas.translate(-mLogoBitmap.getWidth() * scale / 2f,
                                 -mLogoBitmap.getHeight() * scale / 2f);
                canvas.scale(scale, scale);
                canvas.drawBitmap(mLogoBitmap, 0, 0, mLogoPaint);
                canvas.restore();
            }

            checkLongPressTimeout();
        }

        @Override public void setAlpha(int alpha) {}
        @Override public void setColorFilter(ColorFilter colorFilter) {}
        @Override public int getOpacity() { return 0; }
    }

    private void checkLongPressTimeout() {
        if (mTouchHeld > 0) {
            long held = System.currentTimeMillis() - mTouchHeld;
            if (held >= LONG_PRESS_TIMEOUT) {
                final int taps = mTapCount;
                mTouchHeld = 0;
                mTapCount = 0;
                mLayout.post(() -> {
                    try {
                        if (taps >= 5) {
                            startActivity(new Intent(CustomLineageActivity.this, Ocquarium.class)
                                    .setFlags(Intent.FLAG_ACTIVITY_NEW_TASK
                                            | Intent.FLAG_ACTIVITY_CLEAR_TASK
                                            | Intent.FLAG_ACTIVITY_EXCLUDE_FROM_RECENTS));
                        } else {
                            startActivity(new Intent(CustomLineageActivity.this,
                                    CustomBeanBag.class));
                            finish();
                        }
                    } catch (ActivityNotFoundException ex) {
                        Log.e("CustomLineageActivity", "No more eggs.", ex);
                    }
                });
            }
        }
    }

    @Override
    protected void onCreate(Bundle savedInstanceState) {
        super.onCreate(savedInstanceState);
        mLayout = new FrameLayout(this);
        setContentView(mLayout);
        mBG = new PBackground(CustomLineageActivity.this);
        mLayout.setBackground(mBG);

        mLayout.setOnTouchListener(new View.OnTouchListener() {
            final PointerCoords pc0 = new PointerCoords();
            final PointerCoords pc1 = new PointerCoords();

            @Override
            public boolean onTouch(View v, MotionEvent event) {
                if (event.getPointerCount() > 1 && mTouchHeld > 0) mTouchHeld = 0;
                switch (event.getActionMasked()) {
                    case MotionEvent.ACTION_DOWN:
                        mBG.randomizePalette();
                        if (mTapCount < 5) mTapCount++;
                        mTouchHeld = System.currentTimeMillis();
                        break;
                    case MotionEvent.ACTION_MOVE:
                        if (event.getPointerCount() > 1) {
                            event.getPointerCoords(0, pc0);
                            event.getPointerCoords(1, pc1);
                            mBG.setRadius((float) Math.hypot(pc0.x - pc1.x, pc0.y - pc1.y) / 2f);
                        }
                        break;
                    case MotionEvent.ACTION_UP:
                    case MotionEvent.ACTION_CANCEL:
                        mTouchHeld = 0;
                        break;
                }
                return true;
            }
        });
    }

    @Override public void onStart() {
        super.onStart();
        mBG.randomizePalette();
        mAnim = new TimeAnimator();
        mAnim.setTimeListener((animation, totalTime, deltaTime) -> {
            mBG.setOffset((float) totalTime / 60000f);
            mBG.invalidateSelf();
        });
        mAnim.start();
    }

    @Override public void onStop() {
        if (mAnim != null) { mAnim.cancel(); mAnim = null; }
        super.onStop();
    }

    @Override public void onBackPressed() { EggNav.back(this); }

    @Override public void startActivity(Intent intent) {
        super.startActivity(EggNav.carry(this, intent));
    }
}
'''
open(os.path.join(custom_dir, "CustomLineageActivity.java"), "w", encoding="utf-8").write(custom_activity)
print("wrote CustomLineageActivity.java")

# --- 5. Write CustomBeanBag.java (splash.png beans, simple physics) ---
custom_beanbag = '''package Boffyz.xposed.EggsterReACTV.eggs.lineage.custom;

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
'''
open(os.path.join(custom_dir, "CustomBeanBag.java"), "w", encoding="utf-8").write(custom_beanbag)
print("wrote CustomBeanBag.java")

# --- 6. Patch MainActivity.java ---
p = os.path.join(JAVA, "ui/MainActivity.java")
s = open(p, encoding="utf-8").read()

if "private static boolean lineageCustomRevealed" not in s:
    s = s.replace("    private int iconTaps;",
                  "    private int iconTaps;\n    private static boolean lineageCustomRevealed = false;", 1)

old_block = '''        footer.findViewById(R.id.extras_lineage_image)
                .setOnClickListener(new View.OnClickListener() {
                    @Override
                    public void onClick(View v) {
                        startActivity(new Intent(
                                MainActivity.this,
                                Boffyz.xposed.EggsterReACTV.eggs.lineage.PlatLogoActivity.class));
                    }
                });'''

new_block = '''        final ImageView lineageImage = (ImageView) footer.findViewById(R.id.extras_lineage_image);
        final TextView lineageTitle = (TextView) footer.findViewById(R.id.extras_lineage_title);

        applyLineageReveal(lineageImage, lineageTitle);

        lineageImage.setOnClickListener(new View.OnClickListener() {
            @Override
            public void onClick(View v) {
                if (lineageCustomRevealed) {
                    startActivity(new Intent(MainActivity.this,
                            Boffyz.xposed.EggsterReACTV.eggs.lineage.custom.CustomLineageActivity.class));
                } else {
                    startActivity(new Intent(MainActivity.this,
                            Boffyz.xposed.EggsterReACTV.eggs.lineage.PlatLogoActivity.class));
                }
            }
        });

        View.OnLongClickListener reveal = new View.OnLongClickListener() {
            @Override
            public boolean onLongClick(View v) {
                lineageCustomRevealed = true;
                applyLineageReveal(lineageImage, lineageTitle);
                return true;
            }
        };
        lineageImage.setOnLongClickListener(reveal);
        row.setOnLongClickListener(reveal);'''

if old_block in s:
    s = s.replace(old_block, new_block, 1)
    print("MainActivity: lineage reveal + custom click wired")
else:
    print("WARN: MainActivity lineage block did not match")

helper = '''    private void applyLineageReveal(ImageView image, TextView title) {
        if (image == null || title == null) return;
        if (lineageCustomRevealed) {
            title.setText("???");
            image.setImageResource(R.drawable.custom_lineage_icon);
            image.setColorFilter(0xFF000000);
        } else {
            title.setText(R.string.extras_lineage_title);
            image.setImageResource(R.drawable.logo_lineage);
            image.clearColorFilter();
        }
    }

'''
if "private void applyLineageReveal" not in s:
    s = s.replace("    private boolean isAppInstalled(String uri) {", helper + "    private boolean isAppInstalled(String uri) {", 1)

open(p, "w", encoding="utf-8").write(s)
print("MainActivity.java patched")

# --- 7. Validate ---
for f in glob.glob(os.path.join(RES, "**/*.xml"), recursive=True):
    ET.parse(f)
print("XML valid")

for f in [p, os.path.join(custom_dir, "CustomLineageActivity.java"),
          os.path.join(custom_dir, "CustomBeanBag.java")]:
    c = open(f, encoding="utf-8").read()
    if c.count("{") != c.count("}"):
        print("IMBALANCED", f, c.count("{"), c.count("}")); sys.exit(1)
print("braces OK")
print("DONE")
