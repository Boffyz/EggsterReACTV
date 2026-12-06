package areeb.xposed.eggster;

import android.content.Context;

import androidx.appcompat.app.AppCompatDelegate;
import androidx.core.os.LocaleListCompat;

import java.util.Locale;

/**
 * The languages the app can be switched to from the About dialog. Index 0 is "System default";
 * the others are named in their own language, so they can be found even if the app is in a
 * language you can't read. To add a language: add it here, in res/xml/locales_config.xml, and
 * add a res/values-XX/ folder with the translated text.
 */
public final class Languages {

    /** Language tags, in the same order as the labels ("" means follow the system). */
    private static final String[] TAGS = {"", "en", "az", "ru"};

    private static final String[] NAMES = {null, "English", "Az\u0259rbaycanca", "\u0420\u0443\u0441\u0441\u043a\u0438\u0439"};

    private Languages() {
    }

    /** The names shown in the picker. */
    public static String[] labels(Context context) {
        final String[] labels = new String[TAGS.length];
        labels[0] = context.getString(R.string.lang_system);
        for (int i = 1; i < labels.length; i++) {
            labels[i] = NAMES[i];
        }
        return labels;
    }

    /** Which entry of labels() is in use right now. */
    public static int currentIndex() {
        final LocaleListCompat locales = AppCompatDelegate.getApplicationLocales();
        if (locales.isEmpty()) {
            return 0;
        }
        final Locale locale = locales.get(0);
        if (locale == null) {
            return 0;
        }
        for (int i = 1; i < TAGS.length; i++) {
            if (TAGS[i].equals(locale.getLanguage())) {
                return i;
            }
        }
        return 0;
    }

    public static String currentLabel(Context context) {
        return labels(context)[currentIndex()];
    }

    /** Switches the app to the language at that index. The screen is recreated in the new language. */
    public static void apply(int index) {
        AppCompatDelegate.setApplicationLocales(index <= 0 || index >= TAGS.length
                ? LocaleListCompat.getEmptyLocaleList()
                : LocaleListCompat.forLanguageTags(TAGS[index]));
    }
}
