import os, sys, glob
import xml.etree.ElementTree as ET

BASE = "app/src/main/res"
ROOT = "app/src/main/java/Boffyz/xposed/EggsterReACTV"

def write(path, text):
    full = os.path.join(BASE, path)
    os.makedirs(os.path.dirname(full), exist_ok=True)
    with open(full, "w", encoding="utf-8") as f:
        f.write(text)
    print("wrote", full)

write("values/themes_material.xml", """<?xml version="1.0" encoding="utf-8"?>
<resources>
    <style name="Theme.Eggster.Material" parent="Theme.AppCompat.NoActionBar">
        <item name="android:windowBackground">@color/blue_grey</item>
        <item name="colorPrimary">@color/colorPrimary</item>
        <item name="colorPrimaryDark">@color/colorPrimaryDark</item>
        <item name="colorAccent">@color/colorAccent</item>
        <item name="colorControlNormal">#FFBEBEBE</item>
        <item name="colorControlActivated">@color/colorAccent</item>
        <item name="colorControlHighlight">#33FFFFFF</item>
        <item name="android:textColorPrimary">#FFFFFFFF</item>
        <item name="android:textColorSecondary">#FFBEBEBE</item>
        <item name="android:textColorHint">#FF808080</item>
        <item name="android:listDivider">@drawable/material_divider</item>
        <item name="android:alertDialogTheme">@style/Theme.Eggster.Material.Dialog</item>
        <item name="android:statusBarColor">@color/colorPrimaryDark</item>
        <item name="android:navigationBarColor">#FF000000</item>
    </style>

    <style name="Theme.Eggster.Material.Dialog" parent="Theme.AppCompat.Dialog.Alert">
        <item name="android:windowBackground">@drawable/material_dialog_bg</item>
        <item name="colorAccent">@color/colorAccent</item>
        <item name="colorControlNormal">#FFBEBEBE</item>
        <item name="colorControlActivated">@color/colorAccent</item>
        <item name="android:textColorPrimary">#FFFFFFFF</item>
        <item name="android:textColorSecondary">#FFBEBEBE</item>
        <item name="android:textColorAlertDialogListItem">#FFFFFFFF</item>
        <item name="buttonBarButtonStyle">@style/Widget.Eggster.Material.Button.Borderless</item>
        <item name="buttonBarPositiveButtonStyle">@style/Widget.Eggster.Material.Button.Borderless</item>
        <item name="buttonBarNegativeButtonStyle">@style/Widget.Eggster.Material.Button.Borderless</item>
        <item name="buttonBarNeutralButtonStyle">@style/Widget.Eggster.Material.Button.Borderless</item>
    </style>

    <style name="Widget.Eggster.Material.Button.Borderless" parent="Widget.AppCompat.Button.Borderless">
        <item name="android:textColor">@color/colorAccent</item>
        <item name="android:textAllCaps">true</item>
        <item name="android:textSize">14sp</item>
    </style>
</resources>
""")

write("drawable/material_dialog_bg.xml", """<?xml version="1.0" encoding="utf-8"?>
<shape xmlns:android="http://schemas.android.com/apk/res/android" android:shape="rectangle">
    <solid android:color="#FF212121"/>
    <corners android:radius="2dp"/>
    <padding android:left="1dp" android:right="1dp" android:top="1dp" android:bottom="1dp"/>
</shape>
""")

write("drawable/material_divider.xml", """<?xml version="1.0" encoding="utf-8"?>
<shape xmlns:android="http://schemas.android.com/apk/res/android" android:shape="rectangle">
    <size android:height="1dp"/>
    <solid android:color="#FF333333"/>
</shape>
""")

theme_manager = '''package Boffyz.xposed.EggsterReACTV;

import android.app.Activity;
import android.content.Context;
import android.graphics.Color;
import android.graphics.drawable.Drawable;
import android.view.View;
import android.widget.ImageView;
import android.widget.LinearLayout;
import android.widget.TextView;

import androidx.appcompat.widget.Toolbar;
import androidx.core.content.ContextCompat;

import com.google.android.material.color.DynamicColors;
import com.google.android.material.color.MaterialColors;

public final class ThemeManager {

    public static final String PREF_NAME = "theme_prefs";
    public static final String KEY_THEME = "theme";

    public static final String GINGERBREAD = "gingerbread";
    public static final String HOLO = "holo";
    public static final String CYANOGENMOD = "cyanogenmod";
    public static final String MATERIAL = "material";
    public static final String MATERIAL_YOU = "material_you";
    public static final String CANDYCANE = "candycane";

    private ThemeManager() {}

    private static String normalize(String id) {
        if (id == null || id.isEmpty()) return MATERIAL;
        if ("modern".equals(id)) return MATERIAL_YOU;
        if ("default".equals(id)) return MATERIAL;
        return id;
    }

    public static String[] labels() {
        return new String[]{
                "Gingerbread",
                "Holo",
                "CyanogenMod Holo",
                "Material Design",
                "Material You",
                "Candy Cane"
        };
    }

    public static String[] ids() {
        return new String[]{
                GINGERBREAD,
                HOLO,
                CYANOGENMOD,
                MATERIAL,
                MATERIAL_YOU,
                CANDYCANE
        };
    }

    public static String getThemeId(Context context) {
        String raw = context.getSharedPreferences(PREF_NAME, Context.MODE_PRIVATE)
                .getString(KEY_THEME, MATERIAL);
        return normalize(raw);
    }

    public static void setThemeId(Context context, String id) {
        context.getSharedPreferences(PREF_NAME, Context.MODE_PRIVATE)
                .edit().putString(KEY_THEME, normalize(id)).apply();
    }

    public static int currentIndex(Context context) {
        String current = getThemeId(context);
        String[] all = ids();
        for (int i = 0; i < all.length; i++) {
            if (all[i].equals(current)) return i;
        }
        for (int i = 0; i < all.length; i++) {
            if (MATERIAL.equals(all[i])) return i;
        }
        return 0;
    }

    public static void apply(Activity activity) {
        String id = getThemeId(activity);
        if (GINGERBREAD.equals(id)) {
            activity.setTheme(R.style.Theme_Eggster_Gingerbread);
        } else if (HOLO.equals(id)) {
            activity.setTheme(R.style.Theme_Eggster_Holo);
        } else if (CYANOGENMOD.equals(id)) {
            activity.setTheme(R.style.Theme_Eggster_CyanogenMod);
        } else if (MATERIAL_YOU.equals(id)) {
            activity.setTheme(R.style.Theme_Eggster_MaterialYou);
            DynamicColors.applyToActivityIfAvailable(activity);
        } else if (CANDYCANE.equals(id)) {
            activity.setTheme(R.style.AppTheme_NoActionBar_Candycane);
        } else {
            activity.setTheme(R.style.Theme_Eggster_Material);
        }
    }

    private static int safeColor(View view, int attr, int fallback) {
        try {
            return MaterialColors.getColor(view, attr);
        } catch (Throwable t) {
            return fallback;
        }
    }

    public static void styleToolbar(Toolbar toolbar) {
        if (toolbar == null) return;
        Context context = toolbar.getContext();
        String id = getThemeId(context);
        int overflowTint = Color.WHITE;

        if (GINGERBREAD.equals(id)) {
            toolbar.setBackgroundResource(R.drawable.gb_toolbar);
            toolbar.setTitleTextColor(Color.WHITE);
            toolbar.setElevation(0f);
        } else if (HOLO.equals(id)) {
            toolbar.setBackgroundResource(R.drawable.holo_toolbar);
            toolbar.setTitleTextColor(Color.WHITE);
            toolbar.setElevation(0f);
        } else if (CYANOGENMOD.equals(id)) {
            toolbar.setBackgroundResource(R.drawable.cm_toolbar);
            toolbar.setTitleTextColor(Color.WHITE);
            toolbar.setElevation(0f);
        } else if (MATERIAL.equals(id)) {
            toolbar.setBackgroundResource(R.drawable.toolbar_bg);
            toolbar.setTitleTextColor(Color.WHITE);
        } else if (MATERIAL_YOU.equals(id)) {
            int surface = safeColor(toolbar,
                    com.google.android.material.R.attr.colorSurface, 0xFFFFFBFE);
            int onSurface = safeColor(toolbar,
                    com.google.android.material.R.attr.colorOnSurface, 0xFF1C1B1F);
            toolbar.setBackgroundColor(surface);
            toolbar.setTitleTextColor(onSurface);
            toolbar.setElevation(0f);
            overflowTint = onSurface;
        } else if (CANDYCANE.equals(id)) {
            toolbar.setBackgroundResource(R.drawable.candy_toolbar);
            toolbar.setTitleTextColor(Color.WHITE);
            toolbar.setElevation(0f);
        }

        Drawable overflow = toolbar.getOverflowIcon();
        if (overflow != null) {
            overflow.setTint(overflowTint);
            toolbar.setOverflowIcon(overflow);
        }
    }

    public static void styleAboutDialog(View root, Context context) {
        if (root == null) return;
        String id = getThemeId(context);

        View scroll = root.findViewById(R.id.scroll);
        View contacts = root.findViewById(R.id.contactPanel);
        TextView langRow = (TextView) root.findViewById(R.id.languageRow);
        TextView themeRow = (TextView) root.findViewById(R.id.themeRow);

        int iconTint = 0xFFBEBEBE;

        if (GINGERBREAD.equals(id)) {
            if (scroll != null) scroll.setBackgroundResource(R.drawable.gb_dialog_bg);
            if (contacts != null) contacts.setBackgroundResource(R.drawable.gb_dialog_bg);
            if (langRow != null) { langRow.setBackgroundColor(0xFF1A1A1A); langRow.setTextColor(Color.WHITE); }
            if (themeRow != null) { themeRow.setBackgroundColor(0xFF1A1A1A); themeRow.setTextColor(Color.WHITE); }
            iconTint = 0xFFBEBEBE;
        } else if (HOLO.equals(id)) {
            if (scroll != null) scroll.setBackgroundResource(R.drawable.holo_dialog_bg);
            if (contacts != null) contacts.setBackgroundResource(R.drawable.holo_dialog_bg);
            if (langRow != null) { langRow.setBackgroundColor(0xFF111111); langRow.setTextColor(Color.WHITE); }
            if (themeRow != null) { themeRow.setBackgroundColor(0xFF111111); themeRow.setTextColor(Color.WHITE); }
            iconTint = 0xFF33B5E5;
        } else if (CYANOGENMOD.equals(id)) {
            if (scroll != null) scroll.setBackgroundResource(R.drawable.cm_dialog_bg);
            if (contacts != null) contacts.setBackgroundResource(R.drawable.cm_dialog_bg);
            if (langRow != null) { langRow.setBackgroundColor(0xFF111111); langRow.setTextColor(0xFF00B4FF); }
            if (themeRow != null) { themeRow.setBackgroundColor(0xFF111111); themeRow.setTextColor(0xFF00B4FF); }
            iconTint = 0xFF00B4FF;
        } else if (MATERIAL.equals(id)) {
            int primary = ContextCompat.getColor(context, R.color.colorPrimary);
            int accent = ContextCompat.getColor(context, R.color.colorAccent);
            if (langRow != null) { langRow.setBackgroundColor(primary); langRow.setTextColor(Color.WHITE); }
            if (themeRow != null) { themeRow.setBackgroundColor(primary); themeRow.setTextColor(Color.WHITE); }
            iconTint = accent;
        } else if (MATERIAL_YOU.equals(id)) {
            if (scroll != null) scroll.setBackgroundResource(R.drawable.m3_dialog_bg);
            if (contacts != null) contacts.setBackgroundResource(R.drawable.m3_dialog_bg);
            int surfaceVariant = safeColor(root,
                    com.google.android.material.R.attr.colorSurfaceVariant, 0xFFE7E0EC);
            int onSurface = safeColor(root,
                    com.google.android.material.R.attr.colorOnSurface, 0xFF1C1B1F);
            int onSurfaceVariant = safeColor(root,
                    com.google.android.material.R.attr.colorOnSurfaceVariant, 0xFF49454F);
            if (langRow != null) { langRow.setBackgroundColor(surfaceVariant); langRow.setTextColor(onSurface); }
            if (themeRow != null) { themeRow.setBackgroundColor(surfaceVariant); themeRow.setTextColor(onSurface); }
            iconTint = onSurfaceVariant;
        } else if (CANDYCANE.equals(id)) {
            if (scroll != null) scroll.setBackgroundResource(R.drawable.candy_dialog_bg);
            if (contacts != null) contacts.setBackgroundResource(R.drawable.candy_contact_bg);
            if (langRow != null) { langRow.setBackgroundColor(0xFFD32F2F); langRow.setTextColor(Color.WHITE); }
            if (themeRow != null) { themeRow.setBackgroundColor(0xFFD32F2F); themeRow.setTextColor(Color.WHITE); }
            iconTint = Color.WHITE;
        }

        if (contacts instanceof LinearLayout) {
            LinearLayout ll = (LinearLayout) contacts;
            for (int i = 0; i < ll.getChildCount(); i++) {
                View child = ll.getChildAt(i);
                if (child instanceof ImageView) {
                    ((ImageView) child).setColorFilter(iconTint);
                }
            }
        }
    }
}
'''

with open(os.path.join(ROOT, "ThemeManager.java"), "w", encoding="utf-8") as f:
    f.write(theme_manager)
print("wrote ThemeManager.java")

for f in glob.glob("app/src/main/res/**/*.xml", recursive=True):
    ET.parse(f)
print("all XML valid")

if theme_manager.count('{') != theme_manager.count('}'):
    print("IMBALANCED ThemeManager"); sys.exit(1)
print("braces OK")
print("DONE")
