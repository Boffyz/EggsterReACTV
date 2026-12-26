import os, re, glob, sys
import xml.etree.ElementTree as ET

JAVA = "app/src/main/java/Boffyz/xposed/EggsterReACTV"
RES = "app/src/main/res"

def write(rel, text):
    p = os.path.join(RES, rel)
    os.makedirs(os.path.dirname(p), exist_ok=True)
    open(p, "w", encoding="utf-8").write(text)
    print("wrote", rel)

# ---------- 1. Light Material You theme + safe overlay ----------
write("values/themes_materialyou.xml", """<?xml version="1.0" encoding="utf-8"?>
<resources>
    <style name="Theme.Eggster.MaterialYou" parent="Theme.Material3.DayNight.NoActionBar">
        <item name="colorPrimary">#FF6750A4</item>
        <item name="colorOnPrimary">#FFFFFFFF</item>
        <item name="colorPrimaryContainer">#FFEADDFF</item>
        <item name="colorOnPrimaryContainer">#FF21005D</item>
        <item name="colorSecondary">#FF625B71</item>
        <item name="colorOnSecondary">#FFFFFFFF</item>
        <item name="colorSecondaryContainer">#FFE8DEF8</item>
        <item name="colorOnSecondaryContainer">#FF1D192B</item>
        <item name="colorSurface">#FFFFFBFE</item>
        <item name="colorOnSurface">#FF1C1B1F</item>
        <item name="colorSurfaceVariant">#FFE7E0EC</item>
        <item name="colorOnSurfaceVariant">#FF49454F</item>
        <item name="colorOutline">#FF79747E</item>
        <item name="android:textColorPrimary">?attr/colorOnSurface</item>
        <item name="android:textColorSecondary">?attr/colorOnSurfaceVariant</item>
        <item name="android:textColorHint">?attr/colorOnSurfaceVariant</item>
        <item name="android:windowBackground">?attr/colorSurface</item>
        <item name="android:statusBarColor">?attr/colorSurface</item>
        <item name="android:navigationBarColor">?attr/colorSurface</item>
    </style>

    <style name="ThemeOverlay.Eggster.MaterialYou.Safe">
        <item name="colorPrimary">#FF6750A4</item>
        <item name="colorOnPrimary">#FFFFFFFF</item>
        <item name="colorSurface">#FFFFFBFE</item>
        <item name="colorOnSurface">#FF1C1B1F</item>
        <item name="colorSurfaceVariant">#FFE7E0EC</item>
        <item name="colorOnSurfaceVariant">#FF49454F</item>
        <item name="android:windowBackground">#FFFFFBFE</item>
    </style>

    <color name="m3_fallback_surface">#FFFFFBFE</color>
    <color name="m3_fallback_on_surface">#FF1C1B1F</color>
    <color name="m3_fallback_surface_variant">#FFE7E0EC</color>
    <color name="m3_fallback_on_surface_variant">#FF49454F</color>
</resources>
""")

# ---------- 2. Dark Material You theme + safe overlay ----------
write("values-night/themes_materialyou.xml", """<?xml version="1.0" encoding="utf-8"?>
<resources>
    <style name="Theme.Eggster.MaterialYou" parent="Theme.Material3.DayNight.NoActionBar">
        <item name="colorPrimary">#FFD0BCFF</item>
        <item name="colorOnPrimary">#FF381E72</item>
        <item name="colorPrimaryContainer">#FF4F378B</item>
        <item name="colorOnPrimaryContainer">#FFEADDFF</item>
        <item name="colorSecondary">#FFCCC2DC</item>
        <item name="colorOnSecondary">#FF332D41</item>
        <item name="colorSecondaryContainer">#FF4A4458</item>
        <item name="colorOnSecondaryContainer">#FFE8DEF8</item>
        <item name="colorSurface">#FF1C1B1F</item>
        <item name="colorOnSurface">#FFE6E1E5</item>
        <item name="colorSurfaceVariant">#FF49454F</item>
        <item name="colorOnSurfaceVariant">#FFCAC4D0</item>
        <item name="colorOutline">#FF938F99</item>
        <item name="android:textColorPrimary">?attr/colorOnSurface</item>
        <item name="android:textColorSecondary">?attr/colorOnSurfaceVariant</item>
        <item name="android:textColorHint">?attr/colorOnSurfaceVariant</item>
        <item name="android:windowBackground">?attr/colorSurface</item>
        <item name="android:statusBarColor">?attr/colorSurface</item>
        <item name="android:navigationBarColor">?attr/colorSurface</item>
    </style>

    <style name="ThemeOverlay.Eggster.MaterialYou.Safe">
        <item name="colorPrimary">#FFD0BCFF</item>
        <item name="colorOnPrimary">#FF381E72</item>
        <item name="colorSurface">#FF1C1B1F</item>
        <item name="colorOnSurface">#FFE6E1E5</item>
        <item name="colorSurfaceVariant">#FF49454F</item>
        <item name="colorOnSurfaceVariant">#FFCAC4D0</item>
        <item name="android:windowBackground">#FF1C1B1F</item>
    </style>

    <color name="m3_fallback_surface">#FF1C1B1F</color>
    <color name="m3_fallback_on_surface">#FFE6E1E5</color>
    <color name="m3_fallback_surface_variant">#FF49454F</color>
    <color name="m3_fallback_on_surface_variant">#FFCAC4D0</color>
</resources>
""")

# ---------- 3. DynamicColorHelper.java ----------
helper = '''package Boffyz.xposed.EggsterReACTV;

import android.app.Activity;
import android.content.Context;
import android.graphics.Color;
import android.os.Build;

import com.google.android.material.color.DynamicColors;
import com.google.android.material.color.MaterialColors;

/**
 * Applies Material You dynamic colors when the system provides a working Monet palette,
 * and falls back to the theme's own explicit light/dark palette when it doesn't.
 *
 * The GSI case: DynamicColors.applyToActivityIfAvailable() overlays wallpaper-derived
 * values even when the ROM's tonal resources are broken (e.g. system_neutral1_900 == 0),
 * which turns colorOnSurface into black on dark surfaces. We detect that by checking
 * contrast between colorSurface and colorOnSurface, and if it's below a sane threshold
 * we re-apply the safe overlay from values/values-night.
 *
 * Fallback idea adapted from hushenghao/AndroidEasterEggs (Apache 2.0).
 */
public final class DynamicColorHelper {
    private DynamicColorHelper() {}

    public static void applyMaterialYou(Activity activity) {
        if (Build.VERSION.SDK_INT >= 31) {
            try {
                DynamicColors.applyToActivityIfAvailable(activity);
            } catch (Throwable ignored) {}
        }
        try {
            int surface = MaterialColors.getColor(activity,
                    com.google.android.material.R.attr.colorSurface, 0);
            int onSurface = MaterialColors.getColor(activity,
                    com.google.android.material.R.attr.colorOnSurface, 0);
            if (surface == 0 || onSurface == 0 || !hasGoodContrast(surface, onSurface)) {
                activity.getTheme().applyStyle(
                        R.style.ThemeOverlay_Eggster_MaterialYou_Safe, true);
            }
        } catch (Throwable ignored) {}
    }

    public static boolean isNight(Context context) {
        int mask = context.getResources().getConfiguration().uiMode
                & android.content.res.Configuration.UI_MODE_NIGHT_MASK;
        return mask == android.content.res.Configuration.UI_MODE_NIGHT_YES;
    }

    private static boolean hasGoodContrast(int bg, int fg) {
        double l1 = luminance(bg);
        double l2 = luminance(fg);
        double ratio = (Math.max(l1, l2) + 0.05) / (Math.min(l1, l2) + 0.05);
        return ratio >= 3.0;
    }

    private static double luminance(int color) {
        double r = linearize(Color.red(color) / 255.0);
        double g = linearize(Color.green(color) / 255.0);
        double b = linearize(Color.blue(color) / 255.0);
        return 0.2126 * r + 0.7152 * g + 0.0722 * b;
    }

    private static double linearize(double c) {
        return c <= 0.03928 ? c / 12.92 : Math.pow((c + 0.055) / 1.055, 2.4);
    }
}
'''
open(os.path.join(JAVA, "DynamicColorHelper.java"), "w", encoding="utf-8").write(helper)
print("wrote DynamicColorHelper.java")

# ---------- 4. ThemeManager: use the helper ----------
tm = os.path.join(JAVA, "ThemeManager.java")
s = open(tm, encoding="utf-8").read()

old = '''} else if (MATERIAL_YOU.equals(id)) {
            activity.setTheme(R.style.Theme_Eggster_MaterialYou);
            DynamicColors.applyToActivityIfAvailable(activity);'''
new = '''} else if (MATERIAL_YOU.equals(id)) {
            activity.setTheme(R.style.Theme_Eggster_MaterialYou);
            DynamicColorHelper.applyMaterialYou(activity);'''

if old in s:
    s = s.replace(old, new, 1)
    open(tm, "w", encoding="utf-8").write(s)
    print("ThemeManager: MATERIAL_YOU uses DynamicColorHelper")
elif "DynamicColorHelper.applyMaterialYou" in s:
    print("ThemeManager: already uses DynamicColorHelper")
else:
    print("WARN: MATERIAL_YOU branch not matched in ThemeManager")

if s.count("{") != s.count("}"):
    print("IMBALANCED ThemeManager", s.count("{"), s.count("}")); sys.exit(1)

# ---------- 5. EggAdapter: safe fallback for Material You text color ----------
ea = os.path.join(JAVA, "ui/list/EggAdapter.java")
s = open(ea, encoding="utf-8").read()
old = '''if (ThemeManager.MATERIAL_YOU.equals(ThemeManager.getThemeId(context))) {
            textView.setTextColor(com.google.android.material.color.MaterialColors.getColor(
                    textView, com.google.android.material.R.attr.colorOnSurface));
        }'''
new = '''if (ThemeManager.MATERIAL_YOU.equals(ThemeManager.getThemeId(context))) {
            int fallback = androidx.core.content.ContextCompat.getColor(
                    context, R.color.m3_fallback_on_surface);
            textView.setTextColor(com.google.android.material.color.MaterialColors.getColor(
                    textView, com.google.android.material.R.attr.colorOnSurface, fallback));
        }'''
if old in s:
    s = s.replace(old, new, 1)
    open(ea, "w", encoding="utf-8").write(s)
    print("EggAdapter: Material You text color uses night-aware fallback")
elif "m3_fallback_on_surface" in s:
    print("EggAdapter: fallback already present")
else:
    print("WARN: EggAdapter Material You text color block not matched")

if s.count("{") != s.count("}"):
    print("IMBALANCED EggAdapter", s.count("{"), s.count("}")); sys.exit(1)

# ---------- 6. notices.xml: credit AndroidEasterEggs ----------
np = os.path.join(RES, "raw/notices.xml")
s = open(np, encoding="utf-8").read()
if "hushenghao" not in s:
    notice = '''    <notice>
        <name>AndroidEasterEggs (dynamic colour fallback reference)</name>
        <url>https://github.com/hushenghao/AndroidEasterEggs</url>
        <copyright>hushenghao</copyright>
        <license>Apache License 2.0</license>
    </notice>
'''
    if "</notices>" not in s:
        print("ERROR: </notices> not found"); sys.exit(1)
    s = s.replace("</notices>", notice + "</notices>", 1)
    open(np, "w", encoding="utf-8").write(s)
    print("notices.xml: AndroidEasterEggs credit added")
else:
    print("notices.xml: AndroidEasterEggs already credited")

# ---------- 7. Validate ----------
for f in glob.glob(os.path.join(RES, "**/*.xml"), recursive=True):
    ET.parse(f)
print("all XML valid")
print("DONE")
