package Boffyz.xposed.EggsterReACTV;

import android.app.Activity;
import android.content.Context;
import android.graphics.Color;

import androidx.appcompat.widget.Toolbar;

import com.google.android.material.color.DynamicColors;
import com.google.android.material.color.MaterialColors;

public final class ThemeManager {

    public static final String PREF_NAME = "theme_prefs";
    public static final String KEY_THEME = "theme";

    public static final String DEFAULT = "default";
    public static final String GINGERBREAD = "gingerbread";
    public static final String HOLO = "holo";
    public static final String MATERIAL_YOU = "modern";
    public static final String CANDYCANE = "candycane";

    private ThemeManager() {}

    public static String[] labels() {
        return new String[]{
                "Default",
                "Gingerbread",
                "Holo",
                "Material You",
                "Candy Cane"
        };
    }

    public static String[] ids() {
        return new String[]{DEFAULT, GINGERBREAD, HOLO, MATERIAL_YOU, CANDYCANE};
    }

    public static String getThemeId(Context context) {
        return context.getSharedPreferences(PREF_NAME, Context.MODE_PRIVATE)
                .getString(KEY_THEME, DEFAULT);
    }

    public static void setThemeId(Context context, String id) {
        context.getSharedPreferences(PREF_NAME, Context.MODE_PRIVATE)
                .edit().putString(KEY_THEME, id).apply();
    }

    public static int currentIndex(Context context) {
        String current = getThemeId(context);
        String[] ids = ids();
        for (int i = 0; i < ids.length; i++) {
            if (ids[i].equals(current)) return i;
        }
        return 0;
    }

    public static void apply(Activity activity) {
        String id = getThemeId(activity);
        if (HOLO.equals(id)) {
            activity.setTheme(R.style.AppTheme_NoActionBar_Holo);
        } else if (GINGERBREAD.equals(id)) {
            activity.setTheme(R.style.AppTheme_NoActionBar_Gingerbread);
        } else if (MATERIAL_YOU.equals(id)) {
            activity.setTheme(R.style.AppTheme_NoActionBar_MaterialYou);
            DynamicColors.applyToActivityIfAvailable(activity);
        } else if (CANDYCANE.equals(id)) {
            activity.setTheme(R.style.AppTheme_NoActionBar_Candycane);
        } else {
            activity.setTheme(R.style.AppTheme_NoActionBar);
        }
    }

    public static void styleToolbar(Toolbar toolbar) {
        if (toolbar == null) return;
        String id = getThemeId(toolbar.getContext());

        if (HOLO.equals(id)) {
            toolbar.setBackgroundResource(R.drawable.holo_toolbar);
            toolbar.setTitleTextColor(Color.WHITE);
        } else if (GINGERBREAD.equals(id)) {
            toolbar.setBackgroundResource(R.drawable.gb_toolbar);
            toolbar.setTitleTextColor(Color.WHITE);
        } else if (MATERIAL_YOU.equals(id)) {
            toolbar.setBackgroundColor(MaterialColors.getColor(
                    toolbar, com.google.android.material.R.attr.colorSurface));
            toolbar.setTitleTextColor(MaterialColors.getColor(
                    toolbar, com.google.android.material.R.attr.colorOnSurface));
        } else if (CANDYCANE.equals(id)) {
            toolbar.setBackgroundResource(R.drawable.candy_toolbar);
            toolbar.setTitleTextColor(Color.WHITE);
        }
    }
}
