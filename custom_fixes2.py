import os, re, sys, glob
import xml.etree.ElementTree as ET

JAVA = "app/src/main/java/Boffyz/xposed/EggsterReACTV"
MAIN = os.path.join(JAVA, "ui/MainActivity.java")

# ---------- 1. Patch MainActivity ----------
s = open(MAIN, encoding="utf-8").read()

# Imports
for imp in [
    "import android.graphics.Bitmap;",
    "import android.graphics.Canvas;",
    "import android.graphics.Paint;",
    "import android.graphics.PorterDuff;",
    "import android.graphics.PorterDuffColorFilter;",
    "import android.graphics.drawable.Drawable;",
]:
    if imp not in s:
        # insert after package line
        s = re.sub(r'(package [^\n]+\n)', r'\1' + imp + '\n', s, count=1)

# static boolean revealed
if "private static boolean lineageCustomRevealed" not in s:
    s = s.replace("private int iconTaps;",
                  "private int iconTaps;\n    private static boolean lineageCustomRevealed = false;", 1)

# Replace lineage image click block (robust regex)
pat_click = re.compile(
    r'footer\.findViewById\(R\.id\.extras_lineage_image\)\s*\.setOnClickListener\(new View\.OnClickListener\(\)\s*\{[\s\S]*?\}\);',
    re.S
)
new_click = '''final ImageView lineageImage = (ImageView) footer.findViewById(R.id.extras_lineage_image);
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
if pat_click.search(s):
    s = pat_click.sub(new_click, s, count=1)
    print("MainActivity: lineage click/reveal wired")
else:
    print("WARN: lineage click block not found")

# Ensure helper applyLineageReveal with outlined icon
helper_pat = re.compile(r'private void applyLineageReveal\(ImageView image, TextView title\)\s*\{[\s\S]*?\n    \}')
new_helper = '''private void applyLineageReveal(ImageView image, TextView title) {
        if (image == null || title == null) return;
        if (lineageCustomRevealed) {
            title.setText("???");
            Bitmap outlined = getOutlinedLineageIcon();
            if (outlined != null) {
                image.setImageBitmap(outlined);
                image.clearColorFilter();
            } else {
                image.setImageResource(R.drawable.custom_lineage_icon);
                image.setColorFilter(0xFF000000);
            }
        } else {
            title.setText(R.string.extras_lineage_title);
            image.setImageResource(R.drawable.logo_lineage);
            image.clearColorFilter();
        }
    }'''
if helper_pat.search(s):
    s = helper_pat.sub(new_helper, s, count=1)
    print("MainActivity: applyLineageReveal updated")
elif "private void applyLineageReveal" not in s:
    # insert before isAppInstalled
    s = s.replace("    private boolean isAppInstalled(String uri) {", new_helper + "\n\n    private boolean isAppInstalled(String uri) {", 1)
    print("MainActivity: applyLineageReveal inserted")
else:
    print("WARN: applyLineageReveal pattern mismatch")

# Add getOutlinedLineageIcon helper if missing
if "private Bitmap getOutlinedLineageIcon()" not in s:
    helper2 = '''private static Bitmap outlinedLineageIconCache;
    private Bitmap getOutlinedLineageIcon() {
        if (outlinedLineageIconCache != null) return outlinedLineageIconCache;
        try {
            Drawable d = getResources().getDrawable(R.drawable.custom_lineage_icon, getTheme());
            int w = Math.max(1, d.getIntrinsicWidth());
            int h = Math.max(1, d.getIntrinsicHeight());
            int max = 128;
            float scale = Math.min((float) max / w, (float) max / h);
            int bw = Math.max(1, Math.round(w * scale));
            int bh = Math.max(1, Math.round(h * scale));
            Bitmap src = Bitmap.createBitmap(bw, bh, Bitmap.Config.ARGB_8888);
            Canvas c = new Canvas(src);
            d.setBounds(0, 0, bw, bh);
            d.draw(c);
            int pad = Math.max(2, Math.round(3 * getResources().getDisplayMetrics().density));
            Bitmap out = Bitmap.createBitmap(bw + pad * 2, bh + pad * 2, Bitmap.Config.ARGB_8888);
            Canvas oc = new Canvas(out);
            Paint white = new Paint(Paint.ANTI_ALIAS_FLAG | Paint.FILTER_BITMAP_FLAG);
            white.setColorFilter(new PorterDuffColorFilter(0xFFFFFFFF, PorterDuff.Mode.SRC_IN));
            Paint black = new Paint(Paint.ANTI_ALIAS_FLAG | Paint.FILTER_BITMAP_FLAG);
            black.setColorFilter(new PorterDuffColorFilter(0xFF000000, PorterDuff.Mode.SRC_IN));
            int step = Math.max(1, pad / 2);
            for (int dx = -pad; dx <= pad; dx += step) {
                for (int dy = -pad; dy <= pad; dy += step) {
                    if (dx == 0 && dy == 0) continue;
                    oc.drawBitmap(src, pad + dx, pad + dy, white);
                }
            }
            oc.drawBitmap(src, pad, pad, black);
            outlinedLineageIconCache = out;
            return out;
        } catch (Throwable t) {
            return null;
        }
    }'''
    s = s.replace("    private boolean isAppInstalled(String uri) {", helper2 + "\n\n    private boolean isAppInstalled(String uri) {", 1)

open(MAIN, "w", encoding="utf-8").write(s)
print("MainActivity.java written")

# ---------- 2. Patch CustomLineageActivity draw ----------
CLA = os.path.join(JAVA, "eggs/lineage/custom/CustomLineageActivity.java")
s2 = open(CLA, encoding="utf-8").read()
for imp in ["import android.graphics.PorterDuff;", "import android.graphics.PorterDuffColorFilter;"]:
    if imp not in s2:
        s2 = s2.replace("import android.graphics.Paint;", "import android.graphics.Paint;\n" + imp, 1)

old_draw = re.compile(
    r'if \(mLogoBitmap != null\) \{\s*canvas\.save\(\);[\s\S]*?canvas\.restore\(\);\s*\}'
)
new_draw = '''if (mLogoBitmap != null) {
                canvas.save();
                float target = mRadius * 2.2f;
                float scale = target / Math.max(1,
                        Math.max(mLogoBitmap.getWidth(), mLogoBitmap.getHeight()));
                float bw = mLogoBitmap.getWidth();
                float bh = mLogoBitmap.getHeight();
                canvas.translate(-bw * scale / 2f, -bh * scale / 2f);
                canvas.scale(scale, scale);

                Paint outlinePaint = new Paint(Paint.ANTI_ALIAS_FLAG | Paint.FILTER_BITMAP_FLAG);
                outlinePaint.setColorFilter(new PorterDuffColorFilter(0xFFFFFFFF, PorterDuff.Mode.SRC_IN));
                Paint fillPaint = new Paint(Paint.ANTI_ALIAS_FLAG | Paint.FILTER_BITMAP_FLAG);
                fillPaint.setColorFilter(new PorterDuffColorFilter(mPalette[mDarkest], PorterDuff.Mode.SRC_IN));

                float o = Math.max(1f, bw / 48f);
                for (float dx = -o; dx <= o; dx += o) {
                    for (float dy = -o; dy <= o; dy += o) {
                        if (dx == 0 && dy == 0) continue;
                        canvas.drawBitmap(mLogoBitmap, dx, dy, outlinePaint);
                    }
                }
                canvas.drawBitmap(mLogoBitmap, 0, 0, fillPaint);
                canvas.restore();
            }'''
if old_draw.search(s2):
    s2 = old_draw.sub(new_draw, s2, count=1)
    print("CustomLineageActivity: draw updated (white outline + palette fill)")
else:
    print("WARN: CustomLineageActivity draw block not found")
open(CLA, "w", encoding="utf-8").write(s2)

# ---------- 3. Port AOSP BeanBag to CustomBeanBag ----------
src_bb = os.path.join(JAVA, "eggs/jb/BeanBag.java")
dst_bb = os.path.join(JAVA, "eggs/lineage/custom/CustomBeanBag.java")
if os.path.exists(src_bb):
    bb = open(src_bb, encoding="utf-8").read()
    bb = bb.replace("package Boffyz.xposed.EggsterReACTV.eggs.jb;",
                    "package Boffyz.xposed.EggsterReACTV.eggs.lineage.custom;")
    bb = re.sub(r'\bBeanBag\b', 'CustomBeanBag', bb)
    bb = re.sub(r'R\.drawable\.redbean[0-9]*', 'R.drawable.splash', bb)
    bb = re.sub(r'R\.drawable\.redbeandroid', 'R.drawable.splash', bb)
    # ensure splash import? R is same package import already
    open(dst_bb, "w", encoding="utf-8").write(bb)
    print("Ported BeanBag -> CustomBeanBag (splash beans)")
else:
    print("WARN: eggs/jb/BeanBag.java missing; keeping simple CustomBeanBag")

# ---------- 4. Validate ----------
for f in [MAIN, CLA, dst_bb]:
    c = open(f, encoding="utf-8").read()
    if c.count("{") != c.count("}"):
        print("IMBALANCED", f, c.count("{"), c.count("}"))
        sys.exit(1)
print("braces OK")
print("DONE")
