import re, sys, os, glob
import xml.etree.ElementTree as ET

RES = "app/src/main/res"
JAVA = "app/src/main/java/Boffyz/xposed/EggsterReACTV"

# ---------- 1. styles.xml: real white popup text appearance ----------
p = os.path.join(RES, "values/styles.xml")
s = open(p, encoding="utf-8").read()

pat = re.compile(r'(<style name="ThemeOverlay\.Eggster\.Popup\.Holo"[^>]*>)([\s\S]*?)(</style>)')
m = pat.search(s)
if m:
    body = m.group(2)
    if "textAppearanceLargePopupMenu" not in body:
        body += '''
        <item name="textAppearanceLargePopupMenu">@style/TextAppearance.Eggster.Popup.Holo.Large</item>
        <item name="textAppearanceSmallPopupMenu">@style/TextAppearance.Eggster.Popup.Holo.Small</item>
        <item name="android:textAppearanceLargePopupMenu">@style/TextAppearance.Eggster.Popup.Holo.Large</item>
        <item name="android:textAppearanceSmallPopupMenu">@style/TextAppearance.Eggster.Popup.Holo.Small</item>
'''
    s = s[:m.start(2)] + body + s[m.end(2):]
    print("styles.xml: popup textAppearance items added")
else:
    print("ERROR: ThemeOverlay.Eggster.Popup.Holo not found"); sys.exit(1)

if '<style name="TextAppearance.Eggster.Popup.Holo.Large"' not in s:
    s = s.replace("</resources>", '''
    <style name="TextAppearance.Eggster.Popup.Holo.Large" parent="TextAppearance.AppCompat">
        <item name="android:textColor">#FFFFFFFF</item>
        <item name="android:textSize">16sp</item>
    </style>

    <style name="TextAppearance.Eggster.Popup.Holo.Small" parent="TextAppearance.AppCompat">
        <item name="android:textColor">#FFFFFFFF</item>
        <item name="android:textSize">14sp</item>
    </style>
</resources>''')
    print("styles.xml: TextAppearance.Eggster.Popup.Holo.Large/Small added")
else:
    print("styles.xml: TextAppearance styles already present")

open(p, "w", encoding="utf-8").write(s)

# ---------- 2. ThemeManager: use getPopupTheme() instead of hardcoded overlays ----------
tm = os.path.join(JAVA, "ThemeManager.java")
s = open(tm, encoding="utf-8").read()
s = re.sub(
    r'        // Per-theme popup menu text color.*?        \} catch \(Throwable ignored\) \{\}\n',
    '        toolbar.setPopupTheme(getPopupTheme(context));\n',
    s, flags=re.DOTALL)
if "toolbar.setPopupTheme(getPopupTheme(context));" not in s:
    print("WARN: popup theme block not replaced in ThemeManager")
else:
    print("ThemeManager: popup theme now uses getPopupTheme(context)")
if s.count("{") != s.count("}"):
    print("IMBALANCED ThemeManager"); sys.exit(1)
open(tm, "w", encoding="utf-8").write(s)

# ---------- 3. MainActivity: setPopupTheme BEFORE setSupportActionBar ----------
ma = os.path.join(JAVA, "ui/MainActivity.java")
s = open(ma, encoding="utf-8").read()
# remove existing setPopupTheme line(s)
s = re.sub(r'\n\s*toolbar\.setPopupTheme\(ThemeManager\.getPopupTheme\(this\)\);', '', s)
# insert before setSupportActionBar
if "setSupportActionBar(toolbar);" not in s:
    print("ERROR: setSupportActionBar(toolbar); not found"); sys.exit(1)
s = s.replace("setSupportActionBar(toolbar);",
              "toolbar.setPopupTheme(ThemeManager.getPopupTheme(this));\n        setSupportActionBar(toolbar);", 1)
if s.count("{") != s.count("}"):
    print("IMBALANCED MainActivity"); sys.exit(1)
open(ma, "w", encoding="utf-8").write(s)
print("MainActivity: setPopupTheme moved before setSupportActionBar")

for f in glob.glob(os.path.join(RES, "**/*.xml"), recursive=True):
    ET.parse(f)
print("all XML valid")
print("DONE")
