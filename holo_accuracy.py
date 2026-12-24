import os, re, subprocess, sys, glob
import xml.etree.ElementTree as ET

RES = "app/src/main/res"
BASE = "https://raw.githubusercontent.com/aosp-mirror/platform_frameworks_base/android-4.4.4_r1/core/res/res"

# remote name -> local name (rename list selectors so they don't collide with Gingerbread assets)
ASSETS = [
    ("btn_default_normal_holo_dark.9.png", "btn_default_normal_holo_dark.9.png"),
    ("btn_default_pressed_holo_dark.9.png", "btn_default_pressed_holo_dark.9.png"),
    ("btn_default_focused_holo_dark.9.png", "btn_default_focused_holo_dark.9.png"),
    ("btn_default_disabled_holo_dark.9.png", "btn_default_disabled_holo_dark.9.png"),
    ("btn_default_disabled_focused_holo_dark.9.png", "btn_default_disabled_focused_holo_dark.9.png"),

    ("btn_check_off_holo_dark.png", "btn_check_off_holo_dark.png"),
    ("btn_check_off_pressed_holo_dark.png", "btn_check_off_pressed_holo_dark.png"),
    ("btn_check_on_holo_dark.png", "btn_check_on_holo_dark.png"),
    ("btn_check_on_pressed_holo_dark.png", "btn_check_on_pressed_holo_dark.png"),
    ("btn_check_off_disabled_holo_dark.png", "btn_check_off_disabled_holo_dark.png"),
    ("btn_check_on_disabled_holo_dark.png", "btn_check_on_disabled_holo_dark.png"),

    ("btn_radio_off_holo_dark.png", "btn_radio_off_holo_dark.png"),
    ("btn_radio_off_pressed_holo_dark.png", "btn_radio_off_pressed_holo_dark.png"),
    ("btn_radio_on_holo_dark.png", "btn_radio_on_holo_dark.png"),
    ("btn_radio_on_pressed_holo_dark.png", "btn_radio_on_pressed_holo_dark.png"),
    ("btn_radio_off_disabled_holo_dark.png", "btn_radio_off_disabled_holo_dark.png"),
    ("btn_radio_on_disabled_holo_dark.png", "btn_radio_on_disabled_holo_dark.png"),

    ("switch_bg_holo_dark.9.png", "switch_bg_holo_dark.9.png"),
    ("switch_bg_focused_holo_dark.9.png", "switch_bg_focused_holo_dark.9.png"),
    ("switch_bg_disabled_holo_dark.9.png", "switch_bg_disabled_holo_dark.9.png"),
    ("switch_thumb_holo_dark.9.png", "switch_thumb_holo_dark.9.png"),
    ("switch_thumb_pressed_holo_dark.9.png", "switch_thumb_pressed_holo_dark.9.png"),
    ("switch_thumb_activated_holo_dark.9.png", "switch_thumb_activated_holo_dark.9.png"),
    ("switch_thumb_disabled_holo_dark.9.png", "switch_thumb_disabled_holo_dark.9.png"),

    ("dialog_full_holo_dark.9.png", "dialog_full_holo_dark.9.png"),
    ("ab_solid_dark_holo.9.png", "ab_solid_dark_holo.9.png"),

    ("list_selector_background_pressed.9.png", "holo_list_selector_pressed.9.png"),
    ("list_selector_background_longpress.9.png", "holo_list_selector_longpress.9.png"),
]

DENSITIES = ["drawable-xxhdpi", "drawable-xhdpi", "drawable-hdpi"]

def download():
    missing = []
    for remote, local in ASSETS:
        ok = False
        for d in DENSITIES:
            ddir = os.path.join(RES, d)
            os.makedirs(ddir, exist_ok=True)
            dest = os.path.join(ddir, local)
            url = "%s/%s/%s" % (BASE, d, remote)
            r = subprocess.run(["curl", "-fsSL", "-o", dest, url],
                               stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
            if r.returncode == 0 and os.path.exists(dest) and os.path.getsize(dest) > 100:
                print("ok  %s/%s" % (d, local))
                ok = True
                break
            if os.path.exists(dest):
                os.remove(dest)
        if not ok:
            missing.append(remote)
            print("FAIL", remote)
    if missing:
        print("Missing assets, aborting before XML changes:", missing)
        sys.exit(1)

download()

def write(rel, text):
    p = os.path.join(RES, rel)
    os.makedirs(os.path.dirname(p), exist_ok=True)
    open(p, "w", encoding="utf-8").write(text)
    print("wrote", rel)

# --- Holo button (authentic 9-patch states) ---
write("drawable/holo_btn.xml", """<?xml version="1.0" encoding="utf-8"?>
<selector xmlns:android="http://schemas.android.com/apk/res/android">
    <item android:state_enabled="false" android:state_focused="true" android:drawable="@drawable/btn_default_disabled_focused_holo_dark"/>
    <item android:state_enabled="false" android:drawable="@drawable/btn_default_disabled_holo_dark"/>
    <item android:state_pressed="true" android:drawable="@drawable/btn_default_pressed_holo_dark"/>
    <item android:state_focused="true" android:drawable="@drawable/btn_default_focused_holo_dark"/>
    <item android:drawable="@drawable/btn_default_normal_holo_dark"/>
</selector>
""")

# --- Holo checkbox ---
write("drawable/holo_checkbox_selector.xml", """<?xml version="1.0" encoding="utf-8"?>
<selector xmlns:android="http://schemas.android.com/apk/res/android">
    <item android:state_enabled="false" android:state_checked="true" android:drawable="@drawable/btn_check_on_disabled_holo_dark"/>
    <item android:state_enabled="false" android:drawable="@drawable/btn_check_off_disabled_holo_dark"/>
    <item android:state_checked="true" android:state_pressed="true" android:drawable="@drawable/btn_check_on_pressed_holo_dark"/>
    <item android:state_checked="true" android:drawable="@drawable/btn_check_on_holo_dark"/>
    <item android:state_pressed="true" android:drawable="@drawable/btn_check_off_pressed_holo_dark"/>
    <item android:drawable="@drawable/btn_check_off_holo_dark"/>
</selector>
""")

# --- Holo radio (also used by CyanogenMod dialog list) ---
write("drawable/holo_radio_selector.xml", """<?xml version="1.0" encoding="utf-8"?>
<selector xmlns:android="http://schemas.android.com/apk/res/android">
    <item android:state_enabled="false" android:state_checked="true" android:drawable="@drawable/btn_radio_on_disabled_holo_dark"/>
    <item android:state_enabled="false" android:drawable="@drawable/btn_radio_off_disabled_holo_dark"/>
    <item android:state_checked="true" android:state_pressed="true" android:drawable="@drawable/btn_radio_on_pressed_holo_dark"/>
    <item android:state_checked="true" android:drawable="@drawable/btn_radio_on_holo_dark"/>
    <item android:state_pressed="true" android:drawable="@drawable/btn_radio_off_pressed_holo_dark"/>
    <item android:drawable="@drawable/btn_radio_off_holo_dark"/>
</selector>
""")

# --- Holo Switch (Jelly Bean style track + thumb) ---
write("drawable/holo_switch_track.xml", """<?xml version="1.0" encoding="utf-8"?>
<selector xmlns:android="http://schemas.android.com/apk/res/android">
    <item android:state_focused="true" android:drawable="@drawable/switch_bg_focused_holo_dark"/>
    <item android:state_enabled="false" android:drawable="@drawable/switch_bg_disabled_holo_dark"/>
    <item android:drawable="@drawable/switch_bg_holo_dark"/>
</selector>
""")

write("drawable/holo_switch_thumb.xml", """<?xml version="1.0" encoding="utf-8"?>
<selector xmlns:android="http://schemas.android.com/apk/res/android">
    <item android:state_enabled="false" android:drawable="@drawable/switch_thumb_disabled_holo_dark"/>
    <item android:state_pressed="true" android:drawable="@drawable/switch_thumb_pressed_holo_dark"/>
    <item android:state_checked="true" android:drawable="@drawable/switch_thumb_activated_holo_dark"/>
    <item android:drawable="@drawable/switch_thumb_holo_dark"/>
</selector>
""")

# --- Holo action bar (real 9-patch) ---
write("drawable/holo_toolbar.xml", """<?xml version="1.0" encoding="utf-8"?>
<layer-list xmlns:android="http://schemas.android.com/apk/res/android">
    <item android:drawable="@drawable/ab_solid_dark_holo"/>
</layer-list>
""")

# --- Holo dialog frame (real 9-patch) ---
write("drawable/holo_dialog_panel.xml", """<?xml version="1.0" encoding="utf-8"?>
<layer-list xmlns:android="http://schemas.android.com/apk/res/android">
    <item android:drawable="@drawable/dialog_full_holo_dark"/>
</layer-list>
""")
write("drawable/holo_dialog_bg.xml", """<?xml version="1.0" encoding="utf-8"?>
<layer-list xmlns:android="http://schemas.android.com/apk/res/android">
    <item android:drawable="@drawable/dialog_full_holo_dark"/>
</layer-list>
""")

# --- Holo list pressed highlight (real 9-patch) ---
write("drawable/holo_list_selector.xml", """<?xml version="1.0" encoding="utf-8"?>
<selector xmlns:android="http://schemas.android.com/apk/res/android">
    <item android:state_pressed="true" android:drawable="@drawable/holo_list_selector_pressed"/>
    <item android:state_activated="true" android:drawable="@drawable/holo_list_selector_longpress"/>
    <item android:drawable="@android:color/transparent"/>
</selector>
""")

def set_style(file_rel, name, body, parent=None):
    p = os.path.join(RES, "values", file_rel)
    s = open(p, encoding="utf-8").read()
    pat = re.compile(r'<style\s+name="' + re.escape(name) + r'"[^>]*>[\s\S]*?</style>')
    if pat.search(s):
        s = pat.sub('<style name="%s"%s>\n%s</style>' % (
            name, (' parent="%s"' % parent) if parent else "", body), s, count=1)
    else:
        block = '<style name="%s"%s>\n%s</style>\n' % (
            name, (' parent="%s"' % parent) if parent else "", body)
        s = s.replace("</resources>", block + "</resources>")
    open(p, "w", encoding="utf-8").write(s)

def add_items(file_rel, style_name, items):
    p = os.path.join(RES, "values", file_rel)
    s = open(p, encoding="utf-8").read()
    m = re.search(r'(<style name="' + re.escape(style_name) + r'"[^>]*>)([\s\S]*?)(</style>)', s)
    if not m:
        print("WARN missing style", style_name, "in", file_rel); return
    body = m.group(2)
    for it in items:
        key = it.split('>')[0].strip()
        if key not in body:
            body = it + "\n" + body
    s = s[:m.start(2)] + body + s[m.end(2):]
    open(p, "w", encoding="utf-8").write(s)

# Rewrite Holo widget styles (correct AppCompat track/thumb attrs, real 9-patch button)
set_style("themes_holo.xml", "Widget.Eggster.Holo.Button", '''        <item name="android:background">@drawable/holo_btn</item>
        <item name="android:textColor">#FFFFFFFF</item>
        <item name="android:textAllCaps">false</item>
        <item name="android:textSize">14sp</item>
        <item name="android:minHeight">48dp</item>
        <item name="backgroundTint">@null</item>
        <item name="android:backgroundTint">@null</item>
''', parent="Widget.AppCompat.Button")

set_style("themes_holo.xml", "Widget.Eggster.Holo.CheckBox", '''        <item name="android:button">@drawable/holo_checkbox_selector</item>
        <item name="android:textColor">#FFFFFFFF</item>
        <item name="buttonTint">@null</item>
''', parent="Widget.AppCompat.CompoundButton.CheckBox")

set_style("themes_holo.xml", "Widget.Eggster.Holo.RadioButton", '''        <item name="android:button">@drawable/holo_radio_selector</item>
        <item name="android:textColor">#FFFFFFFF</item>
        <item name="buttonTint">@null</item>
''', parent="Widget.AppCompat.CompoundButton.RadioButton")

set_style("themes_holo.xml", "Widget.Eggster.Holo.Switch", '''        <item name="track">@drawable/holo_switch_track</item>
        <item name="thumb">@drawable/holo_switch_thumb</item>
        <item name="android:background">@null</item>
''', parent="Widget.AppCompat.CompoundButton.Switch")

set_style("themes_cyanogenmod.xml", "Widget.Eggster.CM.Switch", '''        <item name="track">@drawable/holo_switch_track</item>
        <item name="thumb">@drawable/holo_switch_thumb</item>
        <item name="android:background">@null</item>
''', parent="Widget.AppCompat.CompoundButton.Switch")

add_items("themes_holo.xml", "Theme.Eggster.Holo", [
    '        <item name="buttonStyle">@style/Widget.Eggster.Holo.Button</item>',
    '        <item name="checkboxStyle">@style/Widget.Eggster.Holo.CheckBox</item>',
    '        <item name="radioButtonStyle">@style/Widget.Eggster.Holo.RadioButton</item>',
    '        <item name="switchStyle">@style/Widget.Eggster.Holo.Switch</item>',
    '        <item name="android:listSelector">@drawable/holo_list_selector</item>',
    '        <item name="selectableItemBackground">@drawable/holo_selectable_bg</item>',
    '        <item name="selectableItemBackgroundBorderless">@drawable/holo_selectable_bg</item>',
    '        <item name="android:selectableItemBackground">@drawable/holo_selectable_bg</item>',
    '        <item name="android:selectableItemBackgroundBorderless">@drawable/holo_selectable_bg</item>',
])

# Ensure dialog frame points at the 9-patch
p = os.path.join(RES, "values/themes_holo.xml")
s = open(p, encoding="utf-8").read()
s = re.sub(r'(<style name="Theme\.Eggster\.Holo\.Dialog"[^>]*>[\s\S]*?)<item name="android:windowBackground">[^<]*</item>',
           r'\1<item name="android:windowBackground">@drawable/holo_dialog_panel</item>', s)
open(p, "w", encoding="utf-8").write(s)

# Notice: credit AOSP Holo drawables
np = os.path.join(RES, "raw/notices.xml")
n = open(np, encoding="utf-8").read()
if "Holo framework drawables" not in n:
    notice = '''    <notice>
        <name>Android Open Source Project — Holo framework drawables (android-4.4.4_r1)</name>
        <url>https://github.com/aosp-mirror/platform_frameworks_base/tree/android-4.4.4_r1/core/res/res</url>
        <copyright>The Android Open Source Project</copyright>
        <license>Apache License 2.0</license>
    </notice>
'''
    n = n.replace("</notices>", notice + "</notices>")
    open(np, "w", encoding="utf-8").write(n)
    print("notices: added AOSP Holo drawables credit")

for f in glob.glob(os.path.join(RES, "**/*.xml"), recursive=True):
    ET.parse(f)
print("all XML valid")
print("HOLO ACCURACY DONE")
