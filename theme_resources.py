import os

BASE = "app/src/main/res"

def write(path, text):
    full = os.path.join(BASE, path)
    os.makedirs(os.path.dirname(full), exist_ok=True)
    with open(full, "w", encoding="utf-8") as f:
        f.write(text)
    print("wrote", full)

write("values/themes_gingerbread.xml", """<?xml version="1.0" encoding="utf-8"?>
<resources>
    <style name="Theme.Eggster.Gingerbread" parent="Theme.AppCompat.NoActionBar">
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
        <item name="android:alertDialogTheme">@style/Theme.Eggster.Gingerbread.Dialog</item>
        <item name="buttonStyle">@style/Widget.Eggster.GB.Button</item>
        <item name="checkboxStyle">@style/Widget.Eggster.GB.CheckBox</item>
        <item name="radioButtonStyle">@style/Widget.Eggster.GB.RadioButton</item>
        <item name="editTextStyle">@style/Widget.Eggster.GB.EditText</item>
        <item name="switchStyle">@style/Widget.Eggster.GB.Switch</item>
        <item name="android:statusBarColor">#FF000000</item>
        <item name="android:navigationBarColor">#FF000000</item>
    </style>

    <style name="Theme.Eggster.Gingerbread.Dialog" parent="Theme.AppCompat.Dialog.Alert">
        <item name="android:windowBackground">@drawable/gb_dialog_bg</item>
        <item name="android:windowNoTitle">true</item>
        <item name="colorAccent">#FFFF9C00</item>
        <item name="colorControlNormal">#FFBEBEBE</item>
        <item name="colorControlActivated">#FFFF9C00</item>
        <item name="android:textColorPrimary">#FFFFFFFF</item>
        <item name="android:textColorSecondary">#FFBEBEBE</item>
        <item name="android:textColorAlertDialogListItem">#FFFFFFFF</item>
        <item name="android:listChoiceIndicatorSingle">@drawable/gb_radio</item>
        <item name="buttonBarButtonStyle">@style/Widget.Eggster.GB.Button.Dialog</item>
        <item name="buttonBarPositiveButtonStyle">@style/Widget.Eggster.GB.Button.Dialog</item>
        <item name="buttonBarNegativeButtonStyle">@style/Widget.Eggster.GB.Button.Dialog</item>
        <item name="buttonBarNeutralButtonStyle">@style/Widget.Eggster.GB.Button.Dialog</item>
    </style>

    <style name="Widget.Eggster.GB.Button" parent="Widget.AppCompat.Button">
        <item name="android:background">@drawable/gb_btn</item>
        <item name="android:textColor">#FF222222</item>
        <item name="android:textAllCaps">false</item>
        <item name="android:textSize">14sp</item>
        <item name="android:minHeight">48dp</item>
        <item name="android:minWidth">88dp</item>
        <item name="backgroundTint">@null</item>
    </style>

    <style name="Widget.Eggster.GB.Button.Dialog" parent="Widget.Eggster.GB.Button">
        <item name="android:minHeight">36dp</item>
        <item name="android:minWidth">64dp</item>
    </style>

    <style name="Widget.Eggster.GB.CheckBox" parent="Widget.AppCompat.CompoundButton.CheckBox">
        <item name="android:button">@drawable/gb_checkbox</item>
        <item name="android:textColor">#FFFFFFFF</item>
        <item name="buttonTint">@null</item>
    </style>

    <style name="Widget.Eggster.GB.RadioButton" parent="Widget.AppCompat.CompoundButton.RadioButton">
        <item name="android:button">@drawable/gb_radio</item>
        <item name="android:textColor">#FFFFFFFF</item>
        <item name="buttonTint">@null</item>
    </style>

    <style name="Widget.Eggster.GB.EditText" parent="Widget.AppCompat.EditText">
        <item name="android:background">@drawable/gb_edittext</item>
        <item name="android:textColor">#FF222222</item>
        <item name="android:textColorHint">#FF888888</item>
    </style>

    <style name="Widget.Eggster.GB.Switch" parent="Widget.AppCompat.CompoundButton.Switch">
        <item name="android:track">@drawable/gb_switch_track</item>
        <item name="android:thumb">@drawable/gb_switch_thumb</item>
    </style>
</resources>
""")

write("values/themes_holo.xml", """<?xml version="1.0" encoding="utf-8"?>
<resources>
    <style name="Theme.Eggster.Holo" parent="Theme.AppCompat.NoActionBar">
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
        <item name="android:listSelector">@drawable/holo_list_selector</item>
        <item name="android:alertDialogTheme">@style/Theme.Eggster.Holo.Dialog</item>
        <item name="buttonStyle">@style/Widget.Eggster.Holo.Button</item>
        <item name="switchStyle">@style/Widget.Eggster.Holo.Switch</item>
        <item name="android:statusBarColor">#FF000000</item>
        <item name="android:navigationBarColor">#FF000000</item>
    </style>

    <style name="Theme.Eggster.Holo.Dialog" parent="Theme.AppCompat.Dialog.Alert">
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
        <item name="buttonBarButtonStyle">@style/Widget.Eggster.Holo.Button.Borderless</item>
        <item name="buttonBarPositiveButtonStyle">@style/Widget.Eggster.Holo.Button.Borderless</item>
        <item name="buttonBarNegativeButtonStyle">@style/Widget.Eggster.Holo.Button.Borderless</item>
        <item name="buttonBarNeutralButtonStyle">@style/Widget.Eggster.Holo.Button.Borderless</item>
    </style>

    <style name="Widget.Eggster.Holo.Button" parent="Widget.AppCompat.Button">
        <item name="android:background">@drawable/holo_btn</item>
        <item name="android:textColor">#FFFFFFFF</item>
        <item name="android:textAllCaps">false</item>
        <item name="android:minHeight">36dp</item>
        <item name="backgroundTint">@null</item>
    </style>

    <style name="Widget.Eggster.Holo.Button.Borderless" parent="Widget.AppCompat.Button.Borderless">
        <item name="android:textColor">#FF33B5E5</item>
        <item name="android:textAllCaps">false</item>
        <item name="android:textSize">14sp</item>
    </style>

    <style name="Widget.Eggster.Holo.Switch" parent="Widget.AppCompat.CompoundButton.Switch">
        <item name="android:track">@drawable/holo_switch_track</item>
        <item name="android:thumb">@drawable/holo_switch_thumb</item>
    </style>
</resources>
""")

write("values/themes_cyanogenmod.xml", """<?xml version="1.0" encoding="utf-8"?>
<resources>
    <style name="Theme.Eggster.CyanogenMod" parent="Theme.AppCompat.NoActionBar">
        <item name="android:windowBackground">#FF000000</item>
        <item name="colorPrimary">#FF111111</item>
        <item name="colorPrimaryDark">#FF000000</item>
        <item name="colorAccent">#FF00B4FF</item>
        <item name="colorControlNormal">#FFBEBEBE</item>
        <item name="colorControlActivated">#FF00B4FF</item>
        <item name="colorControlHighlight">#3300B4FF</item>
        <item name="android:textColorPrimary">#FFFFFFFF</item>
        <item name="android:textColorSecondary">#FFB3B3B3</item>
        <item name="android:textColorHint">#FF808080</item>
        <item name="android:listDivider">@drawable/cm_divider</item>
        <item name="android:listSelector">@drawable/holo_list_selector</item>
        <item name="android:alertDialogTheme">@style/Theme.Eggster.CyanogenMod.Dialog</item>
        <item name="buttonStyle">@style/Widget.Eggster.CM.Button</item>
        <item name="switchStyle">@style/Widget.Eggster.CM.Switch</item>
        <item name="android:statusBarColor">#FF000000</item>
        <item name="android:navigationBarColor">#FF000000</item>
    </style>

    <style name="Theme.Eggster.CyanogenMod.Dialog" parent="Theme.AppCompat.Dialog.Alert">
        <item name="android:windowBackground">@drawable/cm_dialog_bg</item>
        <item name="android:windowNoTitle">true</item>
        <item name="colorAccent">#FF00B4FF</item>
        <item name="colorControlNormal">#FFBEBEBE</item>
        <item name="colorControlActivated">#FF00B4FF</item>
        <item name="android:textColorPrimary">#FFFFFFFF</item>
        <item name="android:textColorSecondary">#FFB3B3B3</item>
        <item name="android:textColorAlertDialogListItem">#FFFFFFFF</item>
        <item name="android:listChoiceIndicatorSingle">@drawable/holo_radio_selector</item>
        <item name="buttonBarButtonStyle">@style/Widget.Eggster.CM.Button.Borderless</item>
        <item name="buttonBarPositiveButtonStyle">@style/Widget.Eggster.CM.Button.Borderless</item>
        <item name="buttonBarNegativeButtonStyle">@style/Widget.Eggster.CM.Button.Borderless</item>
        <item name="buttonBarNeutralButtonStyle">@style/Widget.Eggster.CM.Button.Borderless</item>
    </style>

    <style name="Widget.Eggster.CM.Button" parent="Widget.AppCompat.Button">
        <item name="android:background">@drawable/holo_btn</item>
        <item name="android:textColor">#FFFFFFFF</item>
        <item name="android:textAllCaps">false</item>
        <item name="android:minHeight">36dp</item>
        <item name="backgroundTint">@null</item>
    </style>

    <style name="Widget.Eggster.CM.Button.Borderless" parent="Widget.AppCompat.Button.Borderless">
        <item name="android:textColor">#FF00B4FF</item>
        <item name="android:textAllCaps">false</item>
        <item name="android:textSize">14sp</item>
    </style>

    <style name="Widget.Eggster.CM.Switch" parent="Widget.AppCompat.CompoundButton.Switch">
        <item name="android:track">@drawable/holo_switch_track</item>
        <item name="android:thumb">@drawable/holo_switch_thumb</item>
    </style>
</resources>
""")

write("values/themes_material.xml", """<?xml version="1.0" encoding="utf-8"?>
<resources>
    <style name="Theme.Eggster.Material" parent="Theme.AppCompat.Light.NoActionBar">
        <item name="android:windowBackground">#FFFAFAFA</item>
        <item name="colorPrimary">#FF009688</item>
        <item name="colorPrimaryDark">#FF00796B</item>
        <item name="colorAccent">#FF009688</item>
        <item name="colorControlNormal">#FF757575</item>
        <item name="colorControlActivated">#FF009688</item>
        <item name="colorControlHighlight">#1F009688</item>
        <item name="android:textColorPrimary">#FF212121</item>
        <item name="android:textColorSecondary">#FF757575</item>
        <item name="android:textColorHint">#FF9E9E9E</item>
        <item name="android:listDivider">@drawable/material_divider</item>
        <item name="android:alertDialogTheme">@style/Theme.Eggster.Material.Dialog</item>
        <item name="android:statusBarColor">#FF00796B</item>
        <item name="android:navigationBarColor">#FF000000</item>
    </style>

    <style name="Theme.Eggster.Material.Dialog" parent="Theme.AppCompat.Dialog.Alert">
        <item name="android:windowBackground">@drawable/material_dialog_bg</item>
        <item name="colorAccent">#FF009688</item>
        <item name="colorControlNormal">#FF757575</item>
        <item name="colorControlActivated">#FF009688</item>
        <item name="android:textColorPrimary">#FF212121</item>
        <item name="android:textColorSecondary">#FF757575</item>
        <item name="android:textColorAlertDialogListItem">#FF212121</item>
        <item name="buttonBarButtonStyle">@style/Widget.Eggster.Material.Button.Borderless</item>
        <item name="buttonBarPositiveButtonStyle">@style/Widget.Eggster.Material.Button.Borderless</item>
        <item name="buttonBarNegativeButtonStyle">@style/Widget.Eggster.Material.Button.Borderless</item>
        <item name="buttonBarNeutralButtonStyle">@style/Widget.Eggster.Material.Button.Borderless</item>
    </style>

    <style name="Widget.Eggster.Material.Button.Borderless" parent="Widget.AppCompat.Button.Borderless">
        <item name="android:textColor">#FF009688</item>
        <item name="android:textAllCaps">true</item>
        <item name="android:textSize">14sp</item>
    </style>
</resources>
""")

write("values/themes_materialyou.xml", """<?xml version="1.0" encoding="utf-8"?>
<resources>
    <style name="Theme.Eggster.MaterialYou" parent="Theme.Material3.DayNight.NoActionBar" />
</resources>
""")

write("drawable/cm_toolbar.xml", """<?xml version="1.0" encoding="utf-8"?>
<layer-list xmlns:android="http://schemas.android.com/apk/res/android">
    <item>
        <shape android:shape="rectangle">
            <gradient android:startColor="#FF0E4B5A" android:endColor="#FF061E25" android:angle="270"/>
        </shape>
    </item>
    <item android:gravity="bottom" android:height="2dp">
        <shape android:shape="rectangle">
            <solid android:color="#FF00B4FF"/>
        </shape>
    </item>
</layer-list>
""")

write("drawable/cm_dialog_bg.xml", """<?xml version="1.0" encoding="utf-8"?>
<shape xmlns:android="http://schemas.android.com/apk/res/android" android:shape="rectangle">
    <solid android:color="#FF111111"/>
    <stroke android:width="1dp" android:color="#FF00B4FF"/>
    <corners android:radius="0dp"/>
    <padding android:left="1dp" android:right="1dp" android:top="1dp" android:bottom="1dp"/>
</shape>
""")

write("drawable/cm_divider.xml", """<?xml version="1.0" encoding="utf-8"?>
<shape xmlns:android="http://schemas.android.com/apk/res/android" android:shape="rectangle">
    <size android:height="1dp"/>
    <solid android:color="#FF222222"/>
</shape>
""")

write("drawable/material_dialog_bg.xml", """<?xml version="1.0" encoding="utf-8"?>
<shape xmlns:android="http://schemas.android.com/apk/res/android" android:shape="rectangle">
    <solid android:color="#FFFFFFFF"/>
    <corners android:radius="2dp"/>
    <padding android:left="1dp" android:right="1dp" android:top="1dp" android:bottom="1dp"/>
</shape>
""")

write("drawable/material_divider.xml", """<?xml version="1.0" encoding="utf-8"?>
<shape xmlns:android="http://schemas.android.com/apk/res/android" android:shape="rectangle">
    <size android:height="1dp"/>
    <solid android:color="#FFE0E0E0"/>
</shape>
""")

if not os.path.exists(os.path.join(BASE, "drawable/m3_dialog_bg.xml")):
    write("drawable/m3_dialog_bg.xml", """<?xml version="1.0" encoding="utf-8"?>
<shape xmlns:android="http://schemas.android.com/apk/res/android" android:shape="rectangle">
    <solid android:color="#FFFFFBFE"/>
    <corners android:radius="24dp"/>
    <padding android:left="4dp" android:right="4dp" android:top="4dp" android:bottom="4dp"/>
</shape>
""")

if not os.path.exists(os.path.join(BASE, "drawable-night/m3_dialog_bg.xml")):
    write("drawable-night/m3_dialog_bg.xml", """<?xml version="1.0" encoding="utf-8"?>
<shape xmlns:android="http://schemas.android.com/apk/res/android" android:shape="rectangle">
    <solid android:color="#FF1C1B1F"/>
    <corners android:radius="24dp"/>
    <padding android:left="4dp" android:right="4dp" android:top="4dp" android:bottom="4dp"/>
</shape>
""")

write("THEMES_LICENSES.md", """# Theme resources and licenses

- AOSP frameworks/base, Apache License 2.0:
  - Android 2.3.7 Gingerbread 9-patch assets already present in `res/drawable-hdpi/`.
  - Android 4.4 Holo theme attributes and color conventions were used as reference.
- CyanogenMod `android_frameworks_base`, Apache License 2.0:
  - CyanogenMod Settings layout and title-bar appearance were used as reference.
  - The `cm_toolbar` and `cm_dialog_bg` drawables are newly created approximations, not copied CM assets.
- Material Components for Android 1.12.0, Apache License 2.0:
  - Material Design 1 theme conventions and Material 3 / Material You dynamic color APIs.
- AndroidX AppCompat, Apache License 2.0.
""")

print("Resources done.")
