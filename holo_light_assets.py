import os, sys, glob, subprocess
import xml.etree.ElementTree as ET

RES = "app/src/main/res"
BASE = "https://raw.githubusercontent.com/aosp-mirror/platform_frameworks_base/android-4.4.4_r1/core/res/res"
DENS = ["drawable-xxhdpi", "drawable-xhdpi", "drawable-hdpi"]

def fetch(remote, local):
    for d in DENS:
        dest = os.path.join(RES, d, local)
        os.makedirs(os.path.dirname(dest), exist_ok=True)
        url = "%s/%s/%s" % (BASE, d, remote)
        r = subprocess.run(["curl", "-fsSL", "-o", dest, url],
                           stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
        if r.returncode == 0 and os.path.exists(dest) and os.path.getsize(dest) > 100:
            print("ok  %s/%s" % (d, local))
            return True
        if os.path.exists(dest):
            os.remove(dest)
    print("FAIL", remote)
    return False

CORE = [
    ("btn_default_normal_holo_light.9.png", "btn_default_normal_holo_light.9.png"),
    ("btn_default_pressed_holo_light.9.png", "btn_default_pressed_holo_light.9.png"),
    ("btn_default_focused_holo_light.9.png", "btn_default_focused_holo_light.9.png"),
    ("btn_default_disabled_holo_light.9.png", "btn_default_disabled_holo_light.9.png"),
    ("btn_default_disabled_focused_holo_light.9.png", "btn_default_disabled_focused_holo_light.9.png"),
    ("btn_check_off_holo_light.png", "btn_check_off_holo_light.png"),
    ("btn_check_off_pressed_holo_light.png", "btn_check_off_pressed_holo_light.png"),
    ("btn_check_on_holo_light.png", "btn_check_on_holo_light.png"),
    ("btn_check_on_pressed_holo_light.png", "btn_check_on_pressed_holo_light.png"),
    ("btn_check_off_disabled_holo_light.png", "btn_check_off_disabled_holo_light.png"),
    ("btn_check_on_disabled_holo_light.png", "btn_check_on_disabled_holo_light.png"),
    ("btn_radio_off_holo_light.png", "btn_radio_off_holo_light.png"),
    ("btn_radio_off_pressed_holo_light.png", "btn_radio_off_pressed_holo_light.png"),
    ("btn_radio_on_holo_light.png", "btn_radio_on_holo_light.png"),
    ("btn_radio_on_pressed_holo_light.png", "btn_radio_on_pressed_holo_light.png"),
    ("btn_radio_off_disabled_holo_light.png", "btn_radio_off_disabled_holo_light.png"),
    ("btn_radio_on_disabled_holo_light.png", "btn_radio_on_disabled_holo_light.png"),
    ("switch_bg_holo_light.9.png", "switch_bg_holo_light.9.png"),
    ("switch_bg_focused_holo_light.9.png", "switch_bg_focused_holo_light.9.png"),
    ("switch_bg_disabled_holo_light.9.png", "switch_bg_disabled_holo_light.9.png"),
    ("switch_thumb_holo_light.9.png", "switch_thumb_holo_light.9.png"),
    ("switch_thumb_pressed_holo_light.9.png", "switch_thumb_pressed_holo_light.9.png"),
    ("switch_thumb_activated_holo_light.9.png", "switch_thumb_activated_holo_light.9.png"),
    ("switch_thumb_disabled_holo_light.9.png", "switch_thumb_disabled_holo_light.9.png"),
    ("ab_solid_light_holo.9.png", "ab_solid_light_holo.9.png"),
    ("dialog_full_holo_light.9.png", "dialog_full_holo_light.9.png"),
]

missing = []
for remote, local in CORE:
    if not fetch(remote, local):
        missing.append(remote)
if missing:
    print("MISSING core:", missing)
    sys.exit(1)
print("all core holo_light PNGs downloaded")

# --- Popup 9-patches (best effort, multiple candidate names) ---
DARK_CAND = ["menu_popup_panel_holo_dark.9.png", "popup_holo_dark.9.png", "menu_popup_panel_dark.9.png"]
LIGHT_CAND = ["menu_popup_panel_holo_light.9.png", "popup_holo_light.9.png", "menu_popup_panel_light.9.png"]

def fetch_any(cands, local):
    for r in cands:
        if fetch(r, local):
            return True
    return False

pd_ok = fetch_any(DARK_CAND, "holo_popup_menu_panel_dark.9.png")
pl_ok = fetch_any(LIGHT_CAND, "holo_popup_menu_panel_light.9.png")
print("popup dark ok:", pd_ok, "| light ok:", pl_ok)

def write(rel, text):
    p = os.path.join(RES, rel)
    os.makedirs(os.path.dirname(p), exist_ok=True)
    open(p, "w", encoding="utf-8").write(text)
    print("wrote", rel)

# ---------- Holo Light drawable wrappers ----------
write("drawable/holo_light_btn.xml", """<?xml version="1.0" encoding="utf-8"?>
<selector xmlns:android="http://schemas.android.com/apk/res/android">
    <item android:state_enabled="false" android:state_focused="true" android:drawable="@drawable/btn_default_disabled_focused_holo_light"/>
    <item android:state_enabled="false" android:drawable="@drawable/btn_default_disabled_holo_light"/>
    <item android:state_pressed="true" android:drawable="@drawable/btn_default_pressed_holo_light"/>
    <item android:state_focused="true" android:drawable="@drawable/btn_default_focused_holo_light"/>
    <item android:drawable="@drawable/btn_default_normal_holo_light"/>
</selector>
""")

write("drawable/holo_light_checkbox_selector.xml", """<?xml version="1.0" encoding="utf-8"?>
<selector xmlns:android="http://schemas.android.com/apk/res/android">
    <item android:state_enabled="false" android:state_checked="true" android:drawable="@drawable/btn_check_on_disabled_holo_light"/>
    <item android:state_enabled="false" android:drawable="@drawable/btn_check_off_disabled_holo_light"/>
    <item android:state_checked="true" android:state_pressed="true" android:drawable="@drawable/btn_check_on_pressed_holo_light"/>
    <item android:state_checked="true" android:drawable="@drawable/btn_check_on_holo_light"/>
    <item android:state_pressed="true" android:drawable="@drawable/btn_check_off_pressed_holo_light"/>
    <item android:drawable="@drawable/btn_check_off_holo_light"/>
</selector>
""")

write("drawable/holo_light_radio_selector.xml", """<?xml version="1.0" encoding="utf-8"?>
<selector xmlns:android="http://schemas.android.com/apk/res/android">
    <item android:state_enabled="false" android:state_checked="true" android:drawable="@drawable/btn_radio_on_disabled_holo_light"/>
    <item android:state_enabled="false" android:drawable="@drawable/btn_radio_off_disabled_holo_light"/>
    <item android:state_checked="true" android:state_pressed="true" android:drawable="@drawable/btn_radio_on_pressed_holo_light"/>
    <item android:state_checked="true" android:drawable="@drawable/btn_radio_on_holo_light"/>
    <item android:state_pressed="true" android:drawable="@drawable/btn_radio_off_pressed_holo_light"/>
    <item android:drawable="@drawable/btn_radio_off_holo_light"/>
</selector>
""")

write("drawable/holo_light_switch_track.xml", """<?xml version="1.0" encoding="utf-8"?>
<selector xmlns:android="http://schemas.android.com/apk/res/android">
    <item android:state_focused="true" android:drawable="@drawable/switch_bg_focused_holo_light"/>
    <item android:state_enabled="false" android:drawable="@drawable/switch_bg_disabled_holo_light"/>
    <item android:drawable="@drawable/switch_bg_holo_light"/>
</selector>
""")

write("drawable/holo_light_switch_thumb.xml", """<?xml version="1.0" encoding="utf-8"?>
<selector xmlns:android="http://schemas.android.com/apk/res/android">
    <item android:state_enabled="false" android:drawable="@drawable/switch_thumb_disabled_holo_light"/>
    <item android:state_pressed="true" android:drawable="@drawable/switch_thumb_pressed_holo_light"/>
    <item android:state_checked="true" android:drawable="@drawable/switch_thumb_activated_holo_light"/>
    <item android:drawable="@drawable/switch_thumb_holo_light"/>
</selector>
""")

write("drawable/holo_light_toolbar.xml", """<?xml version="1.0" encoding="utf-8"?>
<layer-list xmlns:android="http://schemas.android.com/apk/res/android">
    <item android:drawable="@drawable/ab_solid_light_holo"/>
</layer-list>
""")

write("drawable/holo_light_dialog_panel.xml", """<?xml version="1.0" encoding="utf-8"?>
<layer-list xmlns:android="http://schemas.android.com/apk/res/android">
    <item android:drawable="@drawable/dialog_full_holo_light"/>
</layer-list>
""")

write("drawable/holo_light_dialog_bg.xml", """<?xml version="1.0" encoding="utf-8"?>
<layer-list xmlns:android="http://schemas.android.com/apk/res/android">
    <item android:drawable="@drawable/dialog_full_holo_light"/>
</layer-list>
""")

write("drawable/holo_light_divider.xml", """<?xml version="1.0" encoding="utf-8"?>
<shape xmlns:android="http://schemas.android.com/apk/res/android" android:shape="rectangle">
    <size android:height="1dp"/>
    <solid android:color="#FFBEBEBE"/>
</shape>
""")

write("drawable/holo_light_list_selector.xml", """<?xml version="1.0" encoding="utf-8"?>
<selector xmlns:android="http://schemas.android.com/apk/res/android">
    <item android:state_activated="true">
        <shape android:shape="rectangle"><solid android:color="#FF00DDFF"/></shape>
    </item>
    <item android:state_pressed="true">
        <shape android:shape="rectangle"><solid android:color="#6633B5E5"/></shape>
    </item>
    <item android:state_selected="true">
        <shape android:shape="rectangle"><solid android:color="#3333B5E5"/></shape>
    </item>
    <item android:drawable="@android:color/transparent"/>
</selector>
""")

write("drawable/holo_light_selectable_bg.xml", """<?xml version="1.0" encoding="utf-8"?>
<selector xmlns:android="http://schemas.android.com/apk/res/android">
    <item android:state_activated="true">
        <shape android:shape="rectangle"><solid android:color="#FF00DDFF"/></shape>
    </item>
    <item android:state_pressed="true">
        <shape android:shape="rectangle"><solid android:color="#6633B5E5"/></shape>
    </item>
    <item android:state_selected="true">
        <shape android:shape="rectangle"><solid android:color="#3333B5E5"/></shape>
    </item>
    <item android:drawable="@android:color/transparent"/>
</selector>
""")

# ---------- Popup backgrounds ----------
if pd_ok:
    write("drawable/holo_popup_bg.xml", """<?xml version="1.0" encoding="utf-8"?>
<layer-list xmlns:android="http://schemas.android.com/apk/res/android">
    <item android:drawable="@drawable/holo_popup_menu_panel_dark"/>
</layer-list>
""")
    print("holo_popup_bg -> 9-patch")
else:
    print("popup dark not downloaded; keeping existing holo_popup_bg")

if pl_ok:
    write("drawable/holo_light_popup_bg.xml", """<?xml version="1.0" encoding="utf-8"?>
<layer-list xmlns:android="http://schemas.android.com/apk/res/android">
    <item android:drawable="@drawable/holo_popup_menu_panel_light"/>
</layer-list>
""")
    print("holo_light_popup_bg -> 9-patch")
else:
    write("drawable/holo_light_popup_bg.xml", """<?xml version="1.0" encoding="utf-8"?>
<shape xmlns:android="http://schemas.android.com/apk/res/android" android:shape="rectangle">
    <solid android:color="#FFF3F3F3"/>
    <stroke android:width="1dp" android:color="#FF9C9C9C"/>
    <corners android:radius="0dp"/>
</shape>
""")
    print("holo_light_popup_bg -> shape fallback")

# ---------- themes_holo_light.xml ----------
write("values/themes_holo_light.xml", """<?xml version="1.0" encoding="utf-8"?>
<resources>
    <style name="Theme.Eggster.HoloLight" parent="Theme.AppCompat.Light.NoActionBar">
        <item name="android:windowBackground">#FFF3F3F3</item>
        <item name="colorPrimary">#FFDDDDDD</item>
        <item name="colorPrimaryDark">#FFB4B4B4</item>
        <item name="colorAccent">#FF33B5E5</item>
        <item name="colorControlNormal">#FF808080</item>
        <item name="colorControlActivated">#FF33B5E5</item>
        <item name="colorControlHighlight">#6633B5E5</item>
        <item name="android:textColorPrimary">#FF222222</item>
        <item name="android:textColorSecondary">#FF6E6E6E</item>
        <item name="android:textColorHint">#FFB0B0B0</item>
        <item name="android:listDivider">@drawable/holo_light_divider</item>
        <item name="android:listSelector">@drawable/holo_light_list_selector</item>
        <item name="android:alertDialogTheme">@style/Theme.Eggster.HoloLight.Dialog</item>
        <item name="buttonStyle">@style/Widget.Eggster.HoloLight.Button</item>
        <item name="checkboxStyle">@style/Widget.Eggster.HoloLight.CheckBox</item>
        <item name="radioButtonStyle">@style/Widget.Eggster.HoloLight.RadioButton</item>
        <item name="switchStyle">@style/Widget.Eggster.HoloLight.Switch</item>
        <item name="selectableItemBackground">@drawable/holo_light_selectable_bg</item>
        <item name="selectableItemBackgroundBorderless">@drawable/holo_light_selectable_bg</item>
        <item name="android:selectableItemBackground">@drawable/holo_light_selectable_bg</item>
        <item name="android:selectableItemBackgroundBorderless">@drawable/holo_light_selectable_bg</item>
        <item name="popupMenuStyle">@style/Widget.Eggster.PopupMenu.HoloLight</item>
        <item name="actionOverflowMenuStyle">@style/Widget.Eggster.PopupMenu.HoloLight</item>
        <item name="android:statusBarColor">#FF000000</item>
        <item name="android:navigationBarColor">#FF000000</item>
    </style>

    <style name="Theme.Eggster.HoloLight.Dialog" parent="Theme.AppCompat.Light.Dialog.Alert">
        <item name="android:windowBackground">@drawable/holo_light_dialog_panel</item>
        <item name="android:windowNoTitle">true</item>
        <item name="colorAccent">#FF33B5E5</item>
        <item name="colorControlNormal">#FF808080</item>
        <item name="colorControlActivated">#FF33B5E5</item>
        <item name="android:textColorPrimary">#FF222222</item>
        <item name="android:textColorSecondary">#FF6E6E6E</item>
        <item name="android:textColorAlertDialogListItem">#FF222222</item>
        <item name="android:listChoiceIndicatorSingle">@drawable/holo_light_radio_selector</item>
        <item name="buttonBarButtonStyle">@style/Widget.Eggster.HoloLight.DialogButton</item>
        <item name="buttonBarPositiveButtonStyle">@style/Widget.Eggster.HoloLight.DialogButton</item>
        <item name="buttonBarNegativeButtonStyle">@style/Widget.Eggster.HoloLight.DialogButton</item>
        <item name="buttonBarNeutralButtonStyle">@style/Widget.Eggster.HoloLight.DialogButton</item>
    </style>

    <style name="Widget.Eggster.HoloLight.Button" parent="Widget.AppCompat.Button">
        <item name="android:background">@drawable/holo_light_btn</item>
        <item name="android:textColor">#FF222222</item>
        <item name="android:textAllCaps">false</item>
        <item name="android:textSize">14sp</item>
        <item name="android:minHeight">48dp</item>
        <item name="backgroundTint">@null</item>
        <item name="android:backgroundTint">@null</item>
    </style>

    <style name="Widget.Eggster.HoloLight.DialogButton" parent="Widget.AppCompat.Button.Borderless">
        <item name="android:textColor">#FF33B5E5</item>
        <item name="android:textAllCaps">false</item>
        <item name="android:textSize">14sp</item>
    </style>

    <style name="Widget.Eggster.HoloLight.CheckBox" parent="Widget.AppCompat.CompoundButton.CheckBox">
        <item name="android:button">@drawable/holo_light_checkbox_selector</item>
        <item name="android:textColor">#FF222222</item>
        <item name="buttonTint">@null</item>
    </style>

    <style name="Widget.Eggster.HoloLight.RadioButton" parent="Widget.AppCompat.CompoundButton.RadioButton">
        <item name="android:button">@drawable/holo_light_radio_selector</item>
        <item name="android:textColor">#FF222222</item>
        <item name="buttonTint">@null</item>
    </style>

    <style name="Widget.Eggster.HoloLight.Switch" parent="Widget.AppCompat.CompoundButton.Switch">
        <item name="android:track">@drawable/holo_light_switch_track</item>
        <item name="android:thumb">@drawable/holo_light_switch_thumb</item>
        <item name="android:background">@null</item>
    </style>

    <style name="Widget.Eggster.PopupMenu.HoloLight" parent="Widget.AppCompat.PopupMenu">
        <item name="android:popupBackground">@drawable/holo_light_popup_bg</item>
    </style>
</resources>
""")

# ---------- Egg row layout for Holo Light ----------
write("layout/item_easter_egg_holo_light.xml", """<?xml version="1.0" encoding="utf-8"?>
<LinearLayout xmlns:android="http://schemas.android.com/apk/res/android"
    android:layout_width="match_parent"
    android:layout_height="wrap_content"
    android:orientation="horizontal"
    android:gravity="center_vertical"
    android:minHeight="64dp"
    android:padding="8dp"
    android:background="?attr/selectableItemBackground">

    <ImageView
        android:id="@+id/egg_image"
        android:layout_width="40dp"
        android:layout_height="40dp"
        android:layout_marginEnd="16dp"
        android:scaleType="fitCenter"
        android:contentDescription="@null" />

    <TextView
        android:id="@+id/egg_title"
        android:layout_width="0dp"
        android:layout_height="wrap_content"
        android:layout_weight="1"
        android:textColor="#FF222222"
        android:textSize="18sp"
        android:maxLines="1"
        android:ellipsize="end" />

    <androidx.appcompat.widget.SwitchCompat
        android:id="@+id/egg_select"
        android:layout_width="wrap_content"
        android:layout_height="wrap_content"
        android:layout_marginStart="8dp" />
</LinearLayout>
""")

for f in glob.glob(os.path.join(RES, "**/*.xml"), recursive=True):
    ET.parse(f)
print("all XML valid")
print("ASSETS DONE")
