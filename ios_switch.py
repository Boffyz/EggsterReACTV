import os, re

JAVA = "app/src/main/java/Boffyz/xposed/EggsterReACTV"
os.makedirs(os.path.join(JAVA, "ui"), exist_ok=True)

ios_switch = '''package Boffyz.xposed.EggsterReACTV.ui;

import android.content.Context;
import android.graphics.Canvas;
import android.graphics.LinearGradient;
import android.graphics.Paint;
import android.graphics.RadialGradient;
import android.graphics.RectF;
import android.graphics.Shader;
import android.util.AttributeSet;

import androidx.appcompat.widget.SwitchCompat;

/**
 * A CompoundButton (via SwitchCompat) that draws an iOS-style toggle:
 * - iOS 6: glossy blue gradient track + glossy thumb when on, white/gray when off
 * - iOS 7: flat green track when on, gray when off, plain white thumb
 * Detected automatically from the current ThemeManager theme.
 */
public class IosSwitch extends SwitchCompat {
    private final Paint trackPaint = new Paint(Paint.ANTI_ALIAS_FLAG);
    private final Paint thumbPaint = new Paint(Paint.ANTI_ALIAS_FLAG);
    private final Paint shinePaint = new Paint(Paint.ANTI_ALIAS_FLAG);
    private final Paint outlinePaint = new Paint(Paint.ANTI_ALIAS_FLAG);
    private final RectF trackRect = new RectF();
    private float anim = 0f;
    private boolean ios7Style = false;

    public IosSwitch(Context context) { super(context); init(context); }
    public IosSwitch(Context context, AttributeSet attrs) { super(context, attrs); init(context); }
    public IosSwitch(Context context, AttributeSet attrs, int defStyleAttr) {
        super(context, attrs, defStyleAttr); init(context);
    }

    private void init(Context context) {
        String id = Boffyz.xposed.EggsterReACTV.ThemeManager.getThemeId(context);
        ios7Style = Boffyz.xposed.EggsterReACTV.ThemeManager.IOS7.equals(id);
        setClickable(true);
        setFocusable(true);
        setText(null);
        setBackground(null);
        try { setThumbDrawable(null); setTrackDrawable(null); } catch (Throwable ignored) {}
    }

    @Override
    public void setChecked(boolean checked) {
        super.setChecked(checked);
        invalidate();
    }

    @Override
    public void onMeasure(int widthMeasureSpec, int heightMeasureSpec) {
        float d = getResources().getDisplayMetrics().density;
        int w = (int) (58 * d);
        int h = (int) (36 * d);
        setMeasuredDimension(resolveSize(w, widthMeasureSpec), resolveSize(h, heightMeasureSpec));
    }

    @Override
    protected void onDraw(Canvas canvas) {
        float target = isChecked() ? 1f : 0f;
        if (Math.abs(anim - target) > 0.01f) {
            anim += (target - anim) * 0.22f;
            postInvalidateDelayed(16);
        } else {
            anim = target;
        }

        float w = getWidth();
        float h = getHeight();
        float d = getResources().getDisplayMetrics().density;

        float trackW = 51f * d;
        float trackH = 31f * d;
        float trackLeft = (w - trackW) / 2f;
        float trackTop = (h - trackH) / 2f;
        float trackRight = trackLeft + trackW;
        float trackBottom = trackTop + trackH;
        float trackRadius = trackH / 2f;

        trackRect.set(trackLeft, trackTop, trackRight, trackBottom);

        // ---- Track ----
        if (ios7Style) {
            int off = 0xFFE5E5E5;
            int on = 0xFF4CD964;
            trackPaint.setShader(null);
            trackPaint.setColor(lerpColor(off, on, anim));
        } else {
            int offTop = 0xFFF0F0F0, offBottom = 0xFFD0D0D0;
            int onTop = 0xFF6AA6DA, onBottom = 0xFF2B5A87;
            int top = lerpColor(offTop, onTop, anim);
            int bottom = lerpColor(offBottom, onBottom, anim);
            trackPaint.setShader(new LinearGradient(
                    trackLeft, trackTop, trackLeft, trackBottom,
                    top, bottom, Shader.TileMode.CLAMP));
        }
        canvas.drawRoundRect(trackRect, trackRadius, trackRadius, trackPaint);
        trackPaint.setShader(null);

        if (!ios7Style) {
            outlinePaint.setStyle(Paint.Style.STROKE);
            outlinePaint.setStrokeWidth(1f * d);
            outlinePaint.setColor(0xFF808080);
            canvas.drawRoundRect(trackRect, trackRadius, trackRadius, outlinePaint);
        }

        // ---- Thumb ----
        float thumbD = 27f * d;
        float thumbMargin = (trackH - thumbD) / 2f;
        float thumbTravel = trackW - thumbD - 4f * d;
        float thumbLeft = trackLeft + 2f * d + anim * thumbTravel;
        float thumbTop = trackTop + thumbMargin;
        float thumbCx = thumbLeft + thumbD / 2f;
        float thumbCy = thumbTop + thumbD / 2f;

        if (ios7Style) {
            thumbPaint.setShader(null);
            thumbPaint.setColor(0xFFFFFFFF);
            canvas.drawCircle(thumbCx, thumbCy, thumbD / 2f, thumbPaint);
        } else {
            RadialGradient rg = new RadialGradient(
                    thumbCx, thumbCy - thumbD * 0.2f, thumbD * 0.9f,
                    0xFFFFFFFF, 0xFFD8D8D8, Shader.TileMode.CLAMP);
            thumbPaint.setShader(rg);
            canvas.drawCircle(thumbCx, thumbCy, thumbD / 2f, thumbPaint);
            thumbPaint.setShader(null);

            outlinePaint.setStyle(Paint.Style.STROKE);
            outlinePaint.setStrokeWidth(1f * d);
            outlinePaint.setColor(0xFF808080);
            canvas.drawCircle(thumbCx, thumbCy, thumbD / 2f, outlinePaint);

            shinePaint.setColor(0x80FFFFFF);
            shinePaint.setStyle(Paint.Style.FILL);
            canvas.drawCircle(thumbCx, thumbCy - thumbD * 0.22f, thumbD * 0.32f, shinePaint);
        }
    }

    private int lerpColor(int a, int b, float t) {
        int ar = (a >> 16) & 0xFF, ag = (a >> 8) & 0xFF, ab = a & 0xFF;
        int br = (b >> 16) & 0xFF, bg = (b >> 8) & 0xFF, bb = b & 0xFF;
        int r = (int) (ar + (br - ar) * t);
        int g = (int) (ag + (bg - ag) * t);
        int bl = (int) (ab + (bb - ab) * t);
        return 0xFF000000 | (r << 16) | (g << 8) | bl;
    }
}
'''
open(os.path.join(JAVA, "ui/IosSwitch.java"), "w", encoding="utf-8").write(ios_switch)
print("wrote IosSwitch.java")

# Swap SwitchCompat -> IosSwitch in iOS row layouts only
RES = "app/src/main/res"
for f in ["layout/item_easter_egg_ios6.xml", "layout/item_easter_egg_ios7.xml"]:
    p = os.path.join(RES, f)
    s = open(p, encoding="utf-8").read()
    if "IosSwitch" not in s:
        s = s.replace("<androidx.appcompat.widget.SwitchCompat",
                      "<Boffyz.xposed.EggsterReACTV.ui.IosSwitch")
        s = s.replace("</androidx.appcompat.widget.SwitchCompat>",
                      "</Boffyz.xposed.EggsterReACTV.ui.IosSwitch>")
        open(p, "w", encoding="utf-8").write(s)
        print("swapped switch in", f)
    else:
        print("already swapped", f)

# EggAdapter cast: SwitchCompat -> CompoundButton
ea = os.path.join(JAVA, "ui/list/EggAdapter.java")
s = open(ea, encoding="utf-8").read()
old = "final SwitchCompat switchCompat = (SwitchCompat) convertView.findViewById(R.id.egg_select);"
new = "final android.widget.CompoundButton switchCompat = (android.widget.CompoundButton) convertView.findViewById(R.id.egg_select);"
if old in s:
    s = s.replace(old, new, 1)
    open(ea, "w", encoding="utf-8").write(s)
    print("EggAdapter cast -> CompoundButton")
else:
    print("WARN: EggAdapter cast line not found")

print("SWITCH DONE")
