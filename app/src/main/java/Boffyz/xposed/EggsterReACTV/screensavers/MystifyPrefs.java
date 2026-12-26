package Boffyz.xposed.EggsterReACTV.screensavers;

import android.content.Context;
import android.content.SharedPreferences;

public final class MystifyPrefs {
    private static final String FILE = "mystify_prefs";
    private final SharedPreferences prefs;
    public MystifyPrefs(Context context) {
        prefs = context.getApplicationContext().getSharedPreferences(FILE, Context.MODE_PRIVATE);
    }
    public int getSpeed() { return clamp(prefs.getInt("speed", 5), 1, 20); }
    public void setSpeed(int v) { prefs.edit().putInt("speed", clamp(v, 1, 20)).apply(); }
    public int getShapes() { return clamp(prefs.getInt("shapes", 2), 1, 4); }
    public void setShapes(int v) { prefs.edit().putInt("shapes", clamp(v, 1, 4)).apply(); }
    public int getTrail() { return clamp(prefs.getInt("trail", 14), 4, 30); }
    public void setTrail(int v) { prefs.edit().putInt("trail", clamp(v, 4, 30)).apply(); }
    public int getFps() { return clamp(prefs.getInt("fps", 30), 10, 60); }
    public void setFps(int v) { prefs.edit().putInt("fps", clamp(v, 10, 60)).apply(); }
    public int getPalette() { return clamp(prefs.getInt("palette", 0), 0, 3); }
    public void setPalette(int v) { prefs.edit().putInt("palette", clamp(v, 0, 3)).apply(); }
    private static int clamp(int v, int min, int max) { return Math.max(min, Math.min(max, v)); }
}
