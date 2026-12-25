package Boffyz.xposed.EggsterReACTV.screensavers;

import android.content.Context;
import android.content.SharedPreferences;

public final class MystifyPrefs {
    private static final String FILE = "mystify_prefs";
    private final SharedPreferences prefs;
    public MystifyPrefs(Context context) {
        prefs = context.getApplicationContext().getSharedPreferences(FILE, Context.MODE_PRIVATE);
    }
    public int getSpeed() { return clamp(prefs.getInt("speed", 4), 1, 20); }
    public void setSpeed(int v) { prefs.edit().putInt("speed", clamp(v, 1, 20)).apply(); }
    public int getShapes() { return clamp(prefs.getInt("shapes", 1), 1, 2); }
    public void setShapes(int v) { prefs.edit().putInt("shapes", clamp(v, 1, 2)).apply(); }
    public int getTrail() { return clamp(prefs.getInt("trail", 10), 4, 16); }
    public void setTrail(int v) { prefs.edit().putInt("trail", clamp(v, 4, 16)).apply(); }
    public int getPalette() { return clamp(prefs.getInt("palette", 0), 0, 3); }
    public void setPalette(int v) { prefs.edit().putInt("palette", clamp(v, 0, 3)).apply(); }
    private static int clamp(int v, int min, int max) { return Math.max(min, Math.min(max, v)); }
}
