import os, re, glob, sys
import xml.etree.ElementTree as ET

RES = "app/src/main/res"

def write(rel, text):
    p = os.path.join(RES, rel)
    os.makedirs(os.path.dirname(p), exist_ok=True)
    open(p, "w", encoding="utf-8").write(text)
    print("wrote", rel)

# ---------- HOLO (TouchWiz S5 / KitKat Holo inspiration) ----------
write("drawable/holo_toolbar.xml", """<?xml version="1.0" encoding="utf-8"?>
<layer-list xmlns:android="http://schemas.android.com/apk/res/android">
    <item android:height="1dp" android:gravity="top">
        <shape android:shape="rectangle">
            <solid android:color="#22FFFFFF"/>
        </shape>
    </item>
    <item android:top="1dp" android:bottom="2dp">
        <shape android:shape="rectangle">
            <gradient
                android:startColor="#FF252525"
                android:centerColor="#FF1C1C1C"
                android:endColor="#FF121212"
                android:angle="270"/>
        </shape>
    </item>
    <item android:height="2dp" android:gravity="bottom">
        <shape android:shape="rectangle">
            <solid android:color="#FF33B5E5"/>
        </shape>
    </item>
</layer-list>
""")

write("drawable/holo_btn.xml", """<?xml version="1.0" encoding="utf-8"?>
<selector xmlns:android="http://schemas.android.com/apk/res/android">
    <item android:state_pressed="true">
        <shape android:shape="rectangle">
            <corners android:radius="2dp"/>
            <gradient android:startColor="#FF444444" android:endColor="#FF2A2A2A" android:angle="270"/>
            <stroke android:width="1dp" android:color="#FF33B5E5"/>
        </shape>
    </item>
    <item>
        <shape android:shape="rectangle">
            <corners android:radius="2dp"/>
            <gradient android:startColor="#FF333333" android:endColor="#FF1E1E1E" android:angle="270"/>
            <stroke android:width="1dp" android:color="#FF33B5E5"/>
        </shape>
    </item>
</selector>
""")

write("drawable/holo_list_selector.xml", """<?xml version="1.0" encoding="utf-8"?>
<selector xmlns:android="http://schemas.android.com/apk/res/android">
    <item android:state_activated="true">
        <shape android:shape="rectangle">
            <solid android:color="#FF00DDFF"/>
        </shape>
    </item>
    <item android:state_pressed="true">
        <shape android:shape="rectangle">
            <solid android:color="#6633B5E5"/>
        </shape>
    </item>
    <item android:state_selected="true">
        <shape android:shape="rectangle">
            <solid android:color="#3333B5E5"/>
        </shape>
    </item>
    <item>
        <shape android:shape="rectangle">
            <solid android:color="#FF111111"/>
        </shape>
    </item>
</selector>
""")

write("drawable/holo_switch_track.xml", """<?xml version="1.0" encoding="utf-8"?>
<selector xmlns:android="http://schemas.android.com/apk/res/android">
    <item android:state_checked="true">
        <shape android:shape="rectangle">
            <size android:width="40dp" android:height="16dp"/>
            <corners android:radius="2dp"/>
            <solid android:color="#FF00B4FF"/>
        </shape>
    </item>
    <item>
        <shape android:shape="rectangle">
            <size android:width="40dp" android:height="16dp"/>
            <corners android:radius="2dp"/>
            <solid android:color="#FF333333"/>
        </shape>
    </item>
</selector>
""")

write("drawable/holo_checkbox_off.xml", """<?xml version="1.0" encoding="utf-8"?>
<shape xmlns:android="http://schemas.android.com/apk/res/android" android:shape="rectangle">
    <size android:width="20dp" android:height="20dp"/>
    <corners android:radius="2dp"/>
    <solid android:color="#FF222222"/>
    <stroke android:width="1dp" android:color="#FF666666"/>
</shape>
""")
write("drawable/holo_checkbox_on.xml", """<?xml version="1.0" encoding="utf-8"?>
<layer-list xmlns:android="http://schemas.android.com/apk/res/android">
    <item>
        <shape android:shape="rectangle">
            <size android:width="20dp" android:height="20dp"/>
            <corners android:radius="2dp"/>
            <solid android:color="#FF33B5E5"/>
        </shape>
    </item>
    <item android:top="4dp" android:bottom="4dp" android:left="5dp" android:right="5dp">
        <vector android:width="10dp" android:height="12dp" android:viewportWidth="12" android:viewportHeight="16">
            <path android:fillColor="#FFFFFFFF" android:pathData="M4.5,11.5L1,8l1.4,-1.4L4.5,8.7l5.1,-5.1L11,5z"/>
        </vector>
    </item>
</layer-list>
""")
write("drawable/holo_checkbox_selector.xml", """<?xml version="1.0" encoding="utf-8"?>
<selector xmlns:android="http://schemas.android.com/apk/res/android">
    <item android:state_checked="true" android:drawable="@drawable/holo_checkbox_on"/>
    <item android:drawable="@drawable/holo_checkbox_off"/>
</selector>
""")

# Update Holo theme styles
def add_items(path, style_name, items):
    s = open(path, encoding="utf-8").read()
    m = re.search(r'(<style name="' + re.escape(style_name) + r'"[^>]*>)([\s\S]*?)(</style>)', s)
    if not m:
        print("WARN missing style", style_name, "in", path); return
    body = m.group(2)
    added = []
    for it in items:
        key = it.split('>')[0].strip()
        if key not in body:
            body = it + "\n" + body
            added.append(it.split('name="')[1].split('"')[0])
    s = s[:m.start(2)] + body + s[m.end(2):]
    open(path, "w", encoding="utf-8").write(s)
    print("patched", style_name, "with", added or "(nothing new)")

add_items(os.path.join(RES, "values/themes_holo.xml"), "Theme.Eggster.Holo", [
    '        <item name="android:listSelector">@drawable/holo_list_selector</item>',
    '        <item name="selectableItemBackground">@drawable/holo_list_selector</item>',
    '        <item name="selectableItemBackgroundBorderless">@drawable/holo_list_selector</item>',
    '        <item name="android:selectableItemBackground">@drawable/holo_list_selector</item>',
    '        <item name="android:selectableItemBackgroundBorderless">@drawable/holo_list_selector</item>',
    '        <item name="checkboxStyle">@style/Widget.Eggster.Holo.CheckBox</item>',
    '        <item name="radioButtonStyle">@style/Widget.Eggster.Holo.RadioButton</item>',
    '        <item name="colorControlHighlight">#6633B5E5</item>',
])

# Ensure Holo dialog has cyan divider etc. already exists; add widget styles to themes_holo.xml if missing
p = os.path.join(RES, "values/themes_holo.xml")
s = open(p, encoding="utf-8").read()
extra = '''
    <style name="Widget.Eggster.Holo.CheckBox" parent="Widget.AppCompat.CompoundButton.CheckBox">
        <item name="android:button">@drawable/holo_checkbox_selector</item>
        <item name="buttonTint">@null</item>
    </style>
    <style name="Widget.Eggster.Holo.RadioButton" parent="Widget.AppCompat.CompoundButton.RadioButton">
        <item name="android:button">@drawable/holo_radio_selector</item>
        <item name="buttonTint">@null</item>
    </style>
'''
if '<style name="Widget.Eggster.Holo.CheckBox"' not in s:
    s = s.replace("</resources>", extra + "</resources>")
    open(p, "w", encoding="utf-8").write(s)
    print("added Holo CheckBox/RadioButton styles")

# GB / CM selectableItemBackground so hub foregrounds use selectors not ripple
add_items(os.path.join(RES, "values/themes_gingerbread.xml"), "Theme.Eggster.Gingerbread", [
    '        <item name="selectableItemBackground">@drawable/gb_row_selector</item>',
    '        <item name="selectableItemBackgroundBorderless">@drawable/gb_row_selector</item>',
    '        <item name="android:selectableItemBackground">@drawable/gb_row_selector</item>',
    '        <item name="android:selectableItemBackgroundBorderless">@drawable/gb_row_selector</item>',
])
add_items(os.path.join(RES, "values/themes_cyanogenmod.xml"), "Theme.Eggster.CyanogenMod", [
    '        <item name="selectableItemBackground">@drawable/cm_list_selector</item>',
    '        <item name="selectableItemBackgroundBorderless">@drawable/cm_list_selector</item>',
    '        <item name="android:selectableItemBackground">@drawable/cm_list_selector</item>',
    '        <item name="android:selectableItemBackgroundBorderless">@drawable/cm_list_selector</item>',
])

# iOS themes: enforce transparent selectable backgrounds & highlights
for fname, style in [
    ("themes_ios6.xml", "Theme.Eggster.iOS6"),
    ("themes_ios6.xml", "Theme.Eggster.iOS6.Dialog"),
    ("themes_ios7.xml", "Theme.Eggster.iOS7"),
    ("themes_ios7.xml", "Theme.Eggster.iOS7.Dialog"),
    ("themes_ios7_dark.xml", "Theme.Eggster.iOS7Dark"),
    ("themes_ios7_dark.xml", "Theme.Eggster.iOS7Dark.Dialog"),
]:
    add_items(os.path.join(RES, "values", fname), style, [
        '        <item name="colorControlHighlight">@android:color/transparent</item>',
        '        <item name="android:colorControlHighlight">@android:color/transparent</item>',
        '        <item name="selectableItemBackground">@android:color/transparent</item>',
        '        <item name="selectableItemBackgroundBorderless">@android:color/transparent</item>',
        '        <item name="android:selectableItemBackground">@android:color/transparent</item>',
        '        <item name="android:selectableItemBackgroundBorderless">@android:color/transparent</item>',
    ])

# Add backgroundTint=null to iOS button styles so AppCompat doesn't wrap in RippleDrawable
for fname, style in [
    ("themes_ios6.xml", "Widget.Eggster.iOS6.Button"),
    ("themes_ios6.xml", "Widget.Eggster.iOS6.DialogButton"),
    ("themes_ios7.xml", "Widget.Eggster.iOS7.Button"),
    ("themes_ios7_dark.xml", "Widget.Eggster.iOS7Dark.Button"),
]:
    add_items(os.path.join(RES, "values", fname), style, [
        '        <item name="backgroundTint">@null</item>',
        '        <item name="android:backgroundTint">@null</item>',
    ])

# Validate XML
for f in glob.glob(os.path.join(RES, "**/*.xml"), recursive=True):
    ET.parse(f)
print("all XML valid")
print("SCRIPT 1 DONE")
