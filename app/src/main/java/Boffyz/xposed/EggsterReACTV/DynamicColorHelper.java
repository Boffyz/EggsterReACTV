package Boffyz.xposed.EggsterReACTV;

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
