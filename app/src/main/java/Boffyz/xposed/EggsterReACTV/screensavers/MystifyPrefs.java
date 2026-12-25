package Boffyz.xposed.EggsterReACTV.screensavers;

import android.content.Context;
import android.content.SharedPreferences;

public final class MystifyPrefs {
    private static final String FILE = "mystify_prefs";
    private static final String KEY_SPEED = "speed";
    private static final String KEY_SHAPES = "shapes";
    private static final String KEY_TRAIL = "trail";
    private static final String KEY_PALETTE = "palette";

    private final SharedPreferences prefs;

    public MystifyPrefs(Context context) {
        prefs = context.getApplicationContext().getSharedPreferences(FILE, Context.MODE_PRIVATE);
    }

    public int getSpeed() { return clamp(prefs.getInt(KEY_SPEED, 5), 1, 30); }
    public void setSpeed(int v) { prefs.edit().putInt(KEY_SPEED, clamp(v, 1, 30)).apply(); }

    public int getShapes() { return clamp(prefs.getInt(KEY_SHAPES, 2), 1, 4); }
    public void setShapes(int v) { prefs.edit().putInt(KEY_SHAPES, clamp(v, 1, 4)).apply(); }

    public int getTrail() { return clamp(prefs.getInt(KEY_TRAIL, 14), 5, 30); }
    public void setTrail(int v) { prefs.edit().putInt(KEY_TRAIL, clamp(v, 5, 30)).apply(); }

    public int getPalette() { return clamp(prefs.getInt(KEY_PALETTE, 0), 0, 3); }
    public void setPalette(int v) { prefs.edit().putInt(KEY_PALETTE, clamp(v, 0, 3)).apply(); }

    private static int clamp(int v, int min, int max) {
        return Math.max(min, Math.min(max, v));
    }
}
