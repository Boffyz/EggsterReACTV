import re, sys, glob
import xml.etree.ElementTree as ET

JAVA = "app/src/main/java/Boffyz/xposed/EggsterReACTV"
RES = "app/src/main/res"

# ---------- ThemeManager ----------
tm = JAVA + "/ThemeManager.java"
s = open(tm, encoding="utf-8").read()

if "HOLO_LIGHT" not in s:
    s = s.replace(
        'public static final String HOLO = "holo";',
        'public static final String HOLO = "holo";\n    public static final String HOLO_LIGHT = "holo_light";', 1)
    print("TM: added HOLO_LIGHT constant")

    # labels: insert "Holo Light" after "Holo"
    s = re.sub(r'("Holo",)(\s+)"CyanogenMod Holo"',
               r'\1\2"Holo Light",\2"CyanogenMod Holo"', s, count=1)
    # ids: insert HOLO_LIGHT after HOLO
    s = re.sub(r'(\bHOLO,)(\s+)(CYANOGENMOD,)',
               r'\1\2HOLO_LIGHT,\2\3', s, count=1)

    # apply(): insert after HOLO branch
    marker = "activity.setTheme(R.style.Theme_Eggster_Holo);"
    pos = s.find(marker)
    if pos != -1:
        ne = s.find("} else if", pos)
        if ne != -1:
            ins = ''' else if (HOLO_LIGHT.equals(id)) {
            activity.setTheme(R.style.Theme_Eggster_HoloLight);
        }'''
            s = s[:ne + 1] + ins + s[ne + 1:]
            print("TM: apply() branch added")

    # styleToolbar: insert after HOLO branch
    marker = "toolbar.setBackgroundResource(R.drawable.holo_toolbar);"
    pos = s.find(marker)
    if pos != -1:
        ne = s.find("} else if", pos)
        if ne != -1:
            ins = ''' else if (HOLO_LIGHT.equals(id)) {
            toolbar.setBackgroundResource(R.drawable.holo_light_toolbar);
            toolbar.setTitleTextColor(0xFF222222);
            toolbar.setElevation(0f);
            overflowTint = 0xFF222222;
        }'''
            s = s[:ne + 1] + ins + s[ne + 1:]
            print("TM: styleToolbar() branch added")

    # styleAboutDialog: insert after HOLO branch (uses holo_dialog_bg marker)
    marker = "scroll.setBackgroundResource(R.drawable.holo_dialog_bg);"
    pos = s.find(marker)
    if pos != -1:
        ne = s.find("} else if", pos)
        if ne != -1:
            ins = ''' else if (HOLO_LIGHT.equals(id)) {
            if (scroll != null) scroll.setBackgroundResource(R.drawable.holo_light_dialog_panel);
            if (contacts != null) contacts.setBackgroundResource(R.drawable.holo_light_dialog_panel);
            if (langRow != null) { langRow.setBackgroundColor(0xFFDDDDDD); langRow.setTextColor(0xFF222222); }
            if (themeRow != null) { themeRow.setBackgroundColor(0xFFDDDDDD); themeRow.setTextColor(0xFF222222); }
            iconTint = 0xFF33B5E5;
        }'''
            s = s[:ne + 1] + ins + s[ne + 1:]
            print("TM: styleAboutDialog() branch added")

    # isStockHolo: update if present
    if "isStockHolo" in s:
        m = re.search(r'public static boolean isStockHolo\(String id\) \{[^}]*\}', s, re.DOTALL)
        if m and "HOLO_LIGHT" not in m.group(0):
            s = s[:m.start()] + '''public static boolean isStockHolo(String id) {
        return HOLO.equals(id) || HOLO_LIGHT.equals(id);
    }''' + s[m.end():]
            print("TM: isStockHolo updated")

    if s.count("{") != s.count("}"):
        print("IMBALANCED TM:", s.count("{"), s.count("}")); sys.exit(1)
    open(tm, "w", encoding="utf-8").write(s)
else:
    print("TM: HOLO_LIGHT already present")

# ---------- EggAdapter ----------
ea = JAVA + "/ui/list/EggAdapter.java"
s = open(ea, encoding="utf-8").read()

if "item_easter_egg_holo_light" not in s:
    marker = "layoutRes = R.layout.item_easter_egg_holo;"
    pos = s.find(marker)
    if pos != -1:
        ne = s.find("} else if", pos)
        if ne != -1:
            ins = ''' else if (ThemeManager.HOLO_LIGHT.equals(themeId)) {
            layoutRes = R.layout.item_easter_egg_holo_light;
        }'''
            s = s[:ne + 1] + ins + s[ne + 1:]
            print("EA: HOLO_LIGHT layout branch added")
    else:
        print("WARN: layoutRes holo marker not found")

if "holo_light_list_selector" not in s:
    marker = "convertView.setBackgroundResource(R.drawable.holo_list_selector);"
    pos = s.find(marker)
    if pos != -1:
        ne = s.find("} else if", pos)
        if ne != -1:
            ins = ''' else if (ThemeManager.HOLO_LIGHT.equals(themeId)) {
            convertView.setBackgroundResource(R.drawable.holo_light_list_selector);
        }'''
            s = s[:ne + 1] + ins + s[ne + 1:]
            print("EA: HOLO_LIGHT selector branch added")

if s.count("{") != s.count("}"):
    print("IMBALANCED EA:", s.count("{"), s.count("}")); sys.exit(1)
open(ea, "w", encoding="utf-8").write(s)

# ---------- themes_holo.xml: ensure popup style + wire ----------
p = RES + "/values/themes_holo.xml"
s = open(p, encoding="utf-8").read()

if 'name="Widget.Eggster.PopupMenu.Holo"' not in s:
    st = '''
    <style name="Widget.Eggster.PopupMenu.Holo" parent="Widget.AppCompat.PopupMenu">
        <item name="android:popupBackground">@drawable/holo_popup_bg</item>
    </style>
'''
    s = s.replace("</resources>", st + "</resources>")
    print("themes_holo: PopupMenu.Holo style added")

if 'name="popupMenuStyle"' not in s:
    m = re.search(r'(<style name="Theme\.Eggster\.Holo"[^>]*>)([\s\S]*?)(</style>)', s)
    if m:
        body = m.group(2)
        add = '''        <item name="popupMenuStyle">@style/Widget.Eggster.PopupMenu.Holo</item>
        <item name="actionOverflowMenuStyle">@style/Widget.Eggster.PopupMenu.Holo</item>
'''
        s = s[:m.start(2)] + add + body + s[m.end(2):]
        print("themes_holo: popup items wired to Holo theme")
open(p, "w", encoding="utf-8").write(s)

for f in glob.glob(RES + "/**/*.xml", recursive=True):
    ET.parse(f)
print("XML valid")
print("WIRE DONE")
