import os, re, glob
import xml.etree.ElementTree as ET

RES = "app/src/main/res"

def write(rel, text):
    p = os.path.join(RES, rel)
    os.makedirs(os.path.dirname(p), exist_ok=True)
    open(p, "w", encoding="utf-8").write(text)
    print("wrote", rel)

# Explicit Holo blue/cyan selectors (no Gingerbread amber can leak in)
write("drawable/holo_list_selector.xml", """<?xml version="1.0" encoding="utf-8"?>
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

write("drawable/holo_selectable_bg.xml", """<?xml version="1.0" encoding="utf-8"?>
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

# Force Holo theme items to the correct Holo selectors
p = os.path.join(RES, "values/themes_holo.xml")
s = open(p, encoding="utf-8").read()

m = re.search(r'(<style name="Theme\.Eggster\.Holo"[^>]*>)([\s\S]*?)(</style>)', s)
if m:
    body = m.group(2)
    # Remove any stale gb_ references or old selector refs
    body = re.sub(r'\s*<item name="(?:android:)?selectableItemBackground(?:Borderless)?">[^<]*</item>', '', body)
    body = re.sub(r'\s*<item name="android:listSelector">[^<]*</item>', '', body)
    body = re.sub(r'\s*<item name="(?:android:)?colorControlHighlight">[^<]*</item>', '', body)
    add = '''
        <item name="android:listSelector">@drawable/holo_list_selector</item>
        <item name="selectableItemBackground">@drawable/holo_selectable_bg</item>
        <item name="selectableItemBackgroundBorderless">@drawable/holo_selectable_bg</item>
        <item name="android:selectableItemBackground">@drawable/holo_selectable_bg</item>
        <item name="android:selectableItemBackgroundBorderless">@drawable/holo_selectable_bg</item>
        <item name="colorControlHighlight">#6633B5E5</item>
        <item name="android:colorControlHighlight">#6633B5E5</item>
        <item name="android:colorPressedHighlight">#FF33B5E5</item>
        <item name="android:colorLongPressedHighlight">#FF00DDFF</item>
'''
    body = add + body
    s = s[:m.start(2)] + body + s[m.end(2):]
    open(p, "w", encoding="utf-8").write(s)
    print("themes_holo: forced Holo selectors/highlights")
else:
    print("WARN: Theme.Eggster.Holo style not found")

# Also ensure themes_holo has no gb_ drawable refs
s = open(p, encoding="utf-8").read()
if "@drawable/gb_" in s:
    s = re.sub(r'@drawable/gb_[a-zA-Z0-9_]+', '@drawable/holo_selectable_bg', s)
    open(p, "w", encoding="utf-8").write(s)
    print("themes_holo: replaced stray gb_ refs")

for f in glob.glob(os.path.join(RES, "**/*.xml"), recursive=True):
    ET.parse(f)
print("XML valid")
print("FIX1 DONE")
