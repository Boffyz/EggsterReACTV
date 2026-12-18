#!/bin/bash
set -e
cd ~/EggsterReACTV

echo "===> Checking Python..."
if ! command -v python3 >/dev/null 2>&1 && ! command -v python >/dev/null 2>&1; then
    pkg install -y python
fi
PY=$(command -v python3 || command -v python)
echo "Using: $PY"

echo "===> Creating/updating drawables..."
mkdir -p app/src/main/res/drawable app/src/main/res/drawable-night

cat > app/src/main/res/drawable/gb_dialog_bg.xml <<'XML'
<?xml version="1.0" encoding="utf-8"?>
<shape xmlns:android="http://schemas.android.com/apk/res/android" android:shape="rectangle">
    <solid android:color="#FF1A1A1A"/>
    <stroke android:width="1dp" android:color="#FF8F8F8F"/>
    <corners android:radius="4dp"/>
    <padding android:left="2dp" android:right="2dp" android:top="2dp" android:bottom="2dp"/>
</shape>
XML

cat > app/src/main/res/drawable/gb_toolbar.xml <<'XML'
<?xml version="1.0" encoding="utf-8"?>
<layer-list xmlns:android="http://schemas.android.com/apk/res/android">
    <item>
        <shape android:shape="rectangle">
            <solid android:color="#FF8F8F8F"/>
        </shape>
    </item>
    <item android:bottom="1dp">
        <shape android:shape="rectangle">
            <gradient android:startColor="#FF3A3A3A" android:endColor="#FF1E1E1E" android:angle="270"/>
        </shape>
    </item>
</layer-list>
XML

cat > app/src/main/res/drawable/gb_divider.xml <<'XML'
<?xml version="1.0" encoding="utf-8"?>
<shape xmlns:android="http://schemas.android.com/apk/res/android" android:shape="rectangle">
    <size android:height="1dp"/>
    <solid android:color="#FF333333"/>
</shape>
XML

cat > app/src/main/res/drawable/gb_switch_track.xml <<'XML'
<?xml version="1.0" encoding="utf-8"?>
<selector xmlns:android="http://schemas.android.com/apk/res/android">
    <item android:state_checked="true">
        <shape android:shape="rectangle">
            <size android:width="40dp" android:height="16dp"/>
            <corners android:radius="2dp"/>
            <solid android:color="#FFFF9C00"/>
        </shape>
    </item>
    <item>
        <shape android:shape="rectangle">
            <size android:width="40dp" android:height="16dp"/>
            <corners android:radius="2dp"/>
            <solid android:color="#FF555555"/>
        </shape>
    </item>
</selector>
XML

cat > app/src/main/res/drawable/gb_switch_thumb.xml <<'XML'
<?xml version="1.0" encoding="utf-8"?>
<selector xmlns:android="http://schemas.android.com/apk/res/android">
    <item android:state_checked="true">
        <shape android:shape="rectangle">
            <size android:width="18dp" android:height="22dp"/>
            <corners android:radius="2dp"/>
            <solid android:color="#FFFFFFFF"/>
            <stroke android:width="1dp" android:color="#FFFF9C00"/>
        </shape>
    </item>
    <item>
        <shape android:shape="rectangle">
            <size android:width="18dp" android:height="22dp"/>
            <corners android:radius="2dp"/>
            <solid android:color="#FFCCCCCC"/>
            <stroke android:width="1dp" android:color="#FF1E1E1E"/>
        </shape>
    </item>
</selector>
XML

cat > app/src/main/res/drawable/gb_btn.xml <<'XML'
<?xml version="1.0" encoding="utf-8"?>
<selector xmlns:android="http://schemas.android.com/apk/res/android">
    <item android:state_pressed="true" android:drawable="@drawable/btn_default_pressed" />
    <item android:state_selected="true" android:drawable="@drawable/btn_default_selected" />
    <item android:state_enabled="false" android:state_focused="true" android:drawable="@drawable/btn_default_normal_disable_focused" />
    <item android:state_enabled="false" android:drawable="@drawable/btn_default_normal_disable" />
    <item android:drawable="@drawable/btn_default_normal" />
</selector>
XML

cat > app/src/main/res/drawable/gb_checkbox.xml <<'XML'
<?xml version="1.0" encoding="utf-8"?>
<selector xmlns:android="http://schemas.android.com/apk/res/android">
    <item android:state_checked="true" android:state_pressed="true" android:drawable="@drawable/btn_check_on_pressed" />
    <item android:state_checked="true" android:drawable="@drawable/btn_check_on" />
    <item android:state_pressed="true" android:drawable="@drawable/btn_check_off_pressed" />
    <item android:state_enabled="false" android:state_checked="true" android:drawable="@drawable/btn_check_on_disable" />
    <item android:state_enabled="false" android:drawable="@drawable/btn_check_off_disable" />
    <item android:drawable="@drawable/btn_check_off" />
</selector>
XML

cat > app/src/main/res/drawable/gb_radio.xml <<'XML'
<?xml version="1.0" encoding="utf-8"?>
<selector xmlns:android="http://schemas.android.com/apk/res/android">
    <item android:state_checked="true" android:state_pressed="true" android:drawable="@drawable/btn_radio_on_pressed" />
    <item android:state_checked="true" android:drawable="@drawable/btn_radio_on" />
    <item android:state_pressed="true" android:drawable="@drawable/btn_radio_off_pressed" />
    <item android:drawable="@drawable/btn_radio_off" />
</selector>
XML

cat > app/src/main/res/drawable/gb_edittext.xml <<'XML'
<?xml version="1.0" encoding="utf-8"?>
<selector xmlns:android="http://schemas.android.com/apk/res/android">
    <item android:state_focused="true">
        <shape android:shape="rectangle">
            <solid android:color="#FFFFFF"/>
            <stroke android:width="2dp" android:color="#FF9C00"/>
            <corners android:radius="0dp"/>
        </shape>
    </item>
    <item>
        <shape android:shape="rectangle">
            <solid android:color="#FFFFFF"/>
            <stroke android:width="1dp" android:color="#999999"/>
            <corners android:radius="0dp"/>
        </shape>
    </item>
</selector>
XML

cat > app/src/main/res/drawable/gb_list_selector.xml <<'XML'
<?xml version="1.0" encoding="utf-8"?>
<selector xmlns:android="http://schemas.android.com/apk/res/android">
    <item android:state_pressed="true" android:drawable="@drawable/list_selector_background_pressed" />
    <item android:drawable="@android:color/transparent" />
</selector>
XML

cat > app/src/main/res/drawable/holo_radio_off.xml <<'XML'
<?xml version="1.0" encoding="utf-8"?>
<shape xmlns:android="http://schemas.android.com/apk/res/android" android:shape="oval">
    <size android:width="20dp" android:height="20dp"/>
    <stroke android:width="2dp" android:color="#FFBEBEBE"/>
    <solid android:color="#00000000"/>
</shape>
XML

cat > app/src/main/res/drawable/holo_radio_on.xml <<'XML'
<?xml version="1.0" encoding="utf-8"?>
<layer-list xmlns:android="http://schemas.android.com/apk/res/android">
    <item>
        <shape android:shape="oval">
            <size android:width="20dp" android:height="20dp"/>
            <stroke android:width="2dp" android:color="#FFBEBEBE"/>
            <solid android:color="#00000000"/>
        </shape>
    </item>
    <item android:top="5dp" android:bottom="5dp" android:left="5dp" android:right="5dp">
        <shape android:shape="oval">
            <solid android:color="#FF33B5E5"/>
        </shape>
    </item>
</layer-list>
XML

cat > app/src/main/res/drawable/holo_radio_selector.xml <<'XML'
<?xml version="1.0" encoding="utf-8"?>
<selector xmlns:android="http://schemas.android.com/apk/res/android">
    <item android:state_checked="true" android:drawable="@drawable/holo_radio_on"/>
    <item android:drawable="@drawable/holo_radio_off"/>
</selector>
XML

cat > app/src/main/res/drawable/holo_dialog_bg.xml <<'XML'
<?xml version="1.0" encoding="utf-8"?>
<shape xmlns:android="http://schemas.android.com/apk/res/android" android:shape="rectangle">
    <solid android:color="#FF1A1A1A"/>
    <stroke android:width="1dp" android:color="#FF33B5E5"/>
    <corners android:radius="0dp"/>
    <padding android:left="1dp" android:right="1dp" android:top="1dp" android:bottom="1dp"/>
</shape>
XML

cat > app/src/main/res/drawable/m3_dialog_bg.xml <<'XML'
<?xml version="1.0" encoding="utf-8"?>
<shape xmlns:android="http://schemas.android.com/apk/res/android" android:shape="rectangle">
    <solid android:color="#FFFFFBFE"/>
    <corners android:radius="24dp"/>
    <padding android:left="4dp" android:right="4dp" android:top="4dp" android:bottom="4dp"/>
</shape>
XML

cat > app/src/main/res/drawable-night/m3_dialog_bg.xml <<'XML'
<?xml version="1.0" encoding="utf-8"?>
<shape xmlns:android="http://schemas.android.com/apk/res/android" android:shape="rectangle">
    <solid android:color="#FF1C1B1F"/>
    <corners android:radius="24dp"/>
    <padding android:left="4dp" android:right="4dp" android:top="4dp" android:bottom="4dp"/>
</shape>
XML

echo "===> Writing ThemeManager.java..."
cat > app/src/main/java/Boffyz/xposed/EggsterReACTV/ThemeManager.java <<'JAVA'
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
JAVA

echo "===> Updating styles.xml..."
$PY - <<'PY'
import re

path = "app/src/main/res/values/styles.xml"
with open(path) as f:
    content = f.read()

styles_to_replace = [
    'AppTheme.NoActionBar.Gingerbread',
    'AppTheme.NoActionBar.Holo',
    'AppTheme.NoActionBar.MaterialYou',
    'GingerbreadDialog',
    'HoloDialog',
    'Widget.Eggster.Button.Gingerbread',
    'Widget.Eggster.Button.Gingerbread.Dialog',
    'Widget.Eggster.CheckBox.Gingerbread',
    'Widget.Eggster.RadioButton.Gingerbread',
    'Widget.Eggster.EditText.Gingerbread',
    'Widget.Eggster.Switch.Gingerbread',
    'Widget.Eggster.Button.Holo',
    'Widget.Eggster.Button.Holo.Borderless',
    'Widget.Eggster.Switch.Holo',
    'Widget.Eggster.PopupMenu.Holo',
]

def delete_style(content, name):
    esc = re.escape(name)
    pat = (
        r'<style\s+'
        r'(?:[^>]*?name="' + esc + r'")[^>]*?'
        r'(?:/>|>.*?</style>)'
    )
    return re.sub(pat, '', content, flags=re.DOTALL)

for name in styles_to_replace:
    content = delete_style(content, name)

new_blocks = '''
    <style name="AppTheme.NoActionBar.Gingerbread" parent="Theme.AppCompat.NoActionBar">
        <item name="android:windowBackground">#FF000000</item>
        <item name="colorPrimary">#FF1A1A1A</item>
        <item name="colorPrimaryDark">#FF000000</item>
        <item name="colorAccent">#FFFF9C00</item>
        <item name="colorControlNormal">#FFBEBEBE</item>
        <item name="colorControlActivated">#FFFF9C00</item>
        <item name="colorControlHighlight">#33FF9C00</item>
        <item name="android:textColorPrimary">#FFFFFFFF</item>
        <item name="android:textColorSecondary">#FFBEBEBE</item>
        <item name="android:textColorHint">#FF808080</item>
        <item name="android:listDivider">@drawable/gb_divider</item>
        <item name="android:alertDialogTheme">@style/GingerbreadDialog</item>
        <item name="buttonStyle">@style/Widget.Eggster.Button.Gingerbread</item>
        <item name="checkboxStyle">@style/Widget.Eggster.CheckBox.Gingerbread</item>
        <item name="radioButtonStyle">@style/Widget.Eggster.RadioButton.Gingerbread</item>
        <item name="editTextStyle">@style/Widget.Eggster.EditText.Gingerbread</item>
        <item name="switchStyle">@style/Widget.Eggster.Switch.Gingerbread</item>
        <item name="android:statusBarColor">#FF000000</item>
        <item name="android:navigationBarColor">#FF000000</item>
    </style>

    <style name="GingerbreadDialog" parent="Theme.AppCompat.Dialog.Alert">
        <item name="android:windowBackground">@drawable/gb_dialog_bg</item>
        <item name="android:windowNoTitle">true</item>
        <item name="colorAccent">#FFFF9C00</item>
        <item name="colorControlNormal">#FFBEBEBE</item>
        <item name="colorControlActivated">#FFFF9C00</item>
        <item name="android:textColorPrimary">#FFFFFFFF</item>
        <item name="android:textColorSecondary">#FFBEBEBE</item>
        <item name="android:textColorAlertDialogListItem">#FFFFFFFF</item>
        <item name="android:listChoiceIndicatorSingle">@drawable/gb_radio</item>
        <item name="buttonBarButtonStyle">@style/Widget.Eggster.Button.Gingerbread.Dialog</item>
        <item name="buttonBarPositiveButtonStyle">@style/Widget.Eggster.Button.Gingerbread.Dialog</item>
        <item name="buttonBarNegativeButtonStyle">@style/Widget.Eggster.Button.Gingerbread.Dialog</item>
        <item name="buttonBarNeutralButtonStyle">@style/Widget.Eggster.Button.Gingerbread.Dialog</item>
    </style>

    <style name="Widget.Eggster.Button.Gingerbread" parent="Widget.AppCompat.Button">
        <item name="android:background">@drawable/gb_btn</item>
        <item name="android:textColor">#FF222222</item>
        <item name="android:textAllCaps">false</item>
        <item name="android:textSize">14sp</item>
        <item name="android:minHeight">48dp</item>
        <item name="android:minWidth">88dp</item>
        <item name="backgroundTint">@null</item>
    </style>

    <style name="Widget.Eggster.Button.Gingerbread.Dialog" parent="Widget.Eggster.Button.Gingerbread">
        <item name="android:minHeight">36dp</item>
        <item name="android:minWidth">64dp</item>
    </style>

    <style name="Widget.Eggster.CheckBox.Gingerbread" parent="Widget.AppCompat.CompoundButton.CheckBox">
        <item name="android:button">@drawable/gb_checkbox</item>
        <item name="android:textColor">#FFFFFFFF</item>
        <item name="buttonTint">@null</item>
    </style>

    <style name="Widget.Eggster.RadioButton.Gingerbread" parent="Widget.AppCompat.CompoundButton.RadioButton">
        <item name="android:button">@drawable/gb_radio</item>
        <item name="android:textColor">#FFFFFFFF</item>
        <item name="buttonTint">@null</item>
    </style>

    <style name="Widget.Eggster.EditText.Gingerbread" parent="Widget.AppCompat.EditText">
        <item name="android:background">@drawable/gb_edittext</item>
        <item name="android:textColor">#FF222222</item>
        <item name="android:textColorHint">#FF888888</item>
    </style>

    <style name="Widget.Eggster.Switch.Gingerbread" parent="Widget.AppCompat.CompoundButton.Switch">
        <item name="android:track">@drawable/gb_switch_track</item>
        <item name="android:thumb">@drawable/gb_switch_thumb</item>
    </style>

    <style name="AppTheme.NoActionBar.Holo" parent="Theme.AppCompat.NoActionBar">
        <item name="android:windowBackground">#FF000000</item>
        <item name="colorPrimary">#FF111111</item>
        <item name="colorPrimaryDark">#FF000000</item>
        <item name="colorAccent">#FF33B5E5</item>
        <item name="colorControlNormal">#FFBEBEBE</item>
        <item name="colorControlActivated">#FF33B5E5</item>
        <item name="colorControlHighlight">#3333B5E5</item>
        <item name="android:textColorPrimary">#FFFFFFFF</item>
        <item name="android:textColorSecondary">#FFBEBEBE</item>
        <item name="android:textColorHint">#FF808080</item>
        <item name="android:listDivider">@drawable/holo_list_divider</item>
        <item name="android:alertDialogTheme">@style/HoloDialog</item>
        <item name="buttonStyle">@style/Widget.Eggster.Button.Holo</item>
        <item name="switchStyle">@style/Widget.Eggster.Switch.Holo</item>
        <item name="android:statusBarColor">#FF000000</item>
        <item name="android:navigationBarColor">#FF000000</item>
    </style>

    <style name="HoloDialog" parent="Theme.AppCompat.Dialog.Alert">
        <item name="android:windowBackground">@drawable/holo_dialog_panel</item>
        <item name="android:windowNoTitle">true</item>
        <item name="colorPrimary">#FF33B5E5</item>
        <item name="colorAccent">#FF33B5E5</item>
        <item name="colorControlNormal">#FF9A9A9A</item>
        <item name="colorControlActivated">#FF33B5E5</item>
        <item name="android:textColorPrimary">#FFFFFFFF</item>
        <item name="android:textColorSecondary">#FFBEBEBE</item>
        <item name="android:textColorHint">#FF808080</item>
        <item name="android:textColorAlertDialogListItem">#FFFFFFFF</item>
        <item name="android:listChoiceIndicatorSingle">@drawable/holo_radio_selector</item>
        <item name="buttonBarButtonStyle">@style/Widget.Eggster.Button.Holo.Borderless</item>
        <item name="buttonBarPositiveButtonStyle">@style/Widget.Eggster.Button.Holo.Borderless</item>
        <item name="buttonBarNegativeButtonStyle">@style/Widget.Eggster.Button.Holo.Borderless</item>
        <item name="buttonBarNeutralButtonStyle">@style/Widget.Eggster.Button.Holo.Borderless</item>
    </style>

    <style name="Widget.Eggster.Button.Holo" parent="Widget.AppCompat.Button">
        <item name="android:background">@drawable/holo_btn</item>
        <item name="android:textColor">#FFFFFFFF</item>
        <item 
