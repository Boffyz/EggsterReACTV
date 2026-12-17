package Boffyz.xposed.EggsterReACTV;

import android.app.Activity;
import android.content.Context;

public final class ThemeManager {

    public static final String PREF_NAME = "theme_prefs";
    public static final String KEY_THEME = "theme";

    public static final String CLASSIC = "classic";
    public static final String HOLO = "holo";
    public static final String GINGERBREAD = "gingerbread";
    public static final String MODERN = "modern";
    public static final String CANDYCANE = "candycane";

    private ThemeManager() {}

    public static String[] labels() {
        return new String[]{
                "Classic",
                "Holo / Cyanogen",
                "Gingerbread",
                "Modern Material",
                "Candy Cane"
        };
    }

    public static String[] ids() {
        return new String[]{CLASSIC, HOLO, GINGERBREAD, MODERN, CANDYCANE};
    }

    public static String getThemeId(Context context) {
        return context.getSharedPreferences(PREF_NAME, Context.MODE_PRIVATE)
                .getString(KEY_THEME, CLASSIC);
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

    /** Call before super.onCreate() in every app-UI activity you want themed. */
    public static void apply(Activity activity) {
        String id = getThemeId(activity);
        if (HOLO.equals(id)) {
            activity.setTheme(R.style.AppTheme_NoActionBar_Holo);
        } else if (GINGERBREAD.equals(id)) {
            activity.setTheme(R.style.AppTheme_NoActionBar_Gingerbread);
        } else if (MODERN.equals(id)) {
            activity.setTheme(R.style.AppTheme_NoActionBar_Modern);
        } else if (CANDYCANE.equals(id)) {
            activity.setTheme(R.style.AppTheme_NoActionBar_Candycane);
        } else {
            activity.setTheme(R.style.AppTheme_NoActionBar);
        }
    }
}