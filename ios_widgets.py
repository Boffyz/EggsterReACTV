import os, re

RES = "app/src/main/res"
def write(rel, text):
    full = os.path.join(RES, rel)
    os.makedirs(os.path.dirname(full), exist_ok=True)
    open(full, "w", encoding="utf-8").write(text)
    print("wrote", full)

# ---- iOS 6 SeekBar: gray track, glossy circular thumb
write("drawable/ios6_seekbar_track.xml", '''<?xml version="1.0" encoding="utf-8"?>
<layer-list xmlns:android="http://schemas.android.com/apk/res/android">
    <item android:id="@android:id/background">
        <shape android:shape="rectangle">
            <corners android:radius="4dp"/>
            <solid android:color="#FFE0E0E0"/>
            <stroke android:width="1dp" android:color="#FFB0B0B0"/>
        </shape>
    </item>
</layer-list>
''')

write("drawable/ios6_seekbar_thumb.xml", '''<?xml version="1.0" encoding="utf-8"?>
<shape xmlns:android="http://schemas.android.com/apk/res/android" android:shape="oval">
    <size android:width="27dp" android:height="27dp"/>
    <gradient android:startColor="#FFFFFFFF" android:endColor="#FFD8D8D8" android:angle="270"/>
    <stroke android:width="1dp" android:color="#FF909090"/>
</shape>
''')

# ---- iOS 7 SeekBar: thin gray track with blue fill, white thumb
write("drawable/ios7_seekbar_track.xml", '''<?xml version="1.0" encoding="utf-8"?>
<layer-list xmlns:android="http://schemas.android.com/apk/res/android">
    <item android:id="@android:id/background">
        <shape android:shape="rectangle">
            <corners android:radius="1dp"/>
            <solid android:color="#FFC7C7CC"/>
        </shape>
    </item>
    <item android:id="@android:id/progress">
        <clip>
            <shape android:shape="rectangle">
                <corners android:radius="1dp"/>
                <solid android:color="#FF007AFF"/>
            </shape>
        </clip>
    </item>
</layer-list>
''')

write("drawable/ios7_seekbar_thumb.xml", '''<?xml version="1.0" encoding="utf-8"?>
<shape xmlns:android="http://schemas.android.com/apk/res/android" android:shape="oval">
    <size android:width="27dp" android:height="27dp"/>
    <solid android:color="#FFFFFFFF"/>
</shape>
''')

# ---- iOS 6 Checkbox (glossy blue square)
write("drawable/ios6_checkbox_off.xml", '''<?xml version="1.0" encoding="utf-8"?>
<shape xmlns:android="http://schemas.android.com/apk/res/android" android:shape="rectangle">
    <size android:width="22dp" android:height="22dp"/>
    <corners android:radius="4dp"/>
    <gradient android:startColor="#FFFFFFFF" android:endColor="#FFE0E0E0" android:angle="270"/>
    <stroke android:width="1dp" android:color="#FF909090"/>
</shape>
''')

write("drawable/ios6_checkbox_on.xml", '''<?xml version="1.0" encoding="utf-8"?>
<layer-list xmlns:android="http://schemas.android.com/apk/res/android">
    <item>
        <shape android:shape="rectangle">
            <size android:width="22dp" android:height="22dp"/>
            <corners android:radius="4dp"/>
            <gradient android:startColor="#FF6AA6DA" android:endColor="#FF2B5A87" android:angle="270"/>
            <stroke android:width="1dp" android:color="#FF1F3F5F"/>
        </shape>
    </item>
    <item android:top="5dp" android:bottom="5dp" android:left="7dp" android:right="7dp">
        <vector android:width="8dp" android:height="12dp" android:viewportWidth="12" android:viewportHeight="16">
            <path android:fillColor="#FFFFFFFF"
                android:pathData="M4.5,11.5L1,8l1.4,-1.4L4.5,8.7l5.1,-5.1L11,5z"/>
        </vector>
    </item>
</layer-list>
''')

write("drawable/ios6_checkbox_selector.xml", '''<?xml version="1.0" encoding="utf-8"?>
<selector xmlns:android="http://schemas.android.com/apk/res/android">
    <item android:state_checked="true" android:drawable="@drawable/ios6_checkbox_on"/>
    <item android:drawable="@drawable/ios6_checkbox_off"/>
</selector>
''')

# ---- iOS 6 Radio (glossy blue dot)
write("drawable/ios6_radio_off.xml", '''<?xml version="1.0" encoding="utf-8"?>
<shape xmlns:android="http://schemas.android.com/apk/res/android" android:shape="oval">
    <size android:width="22dp" android:height="22dp"/>
    <gradient android:startColor="#FFFFFFFF" android:endColor="#FFE0E0E0" android:angle="270"/>
    <stroke android:width="1dp" android:color="#FF909090"/>
</shape>
''')

write("drawable/ios6_radio_on.xml", '''<?xml version="1.0" encoding="utf-8"?>
<layer-list xmlns:android="http://schemas.android.com/apk/res/android">
    <item>
        <shape android:shape="oval">
            <size android:width="22dp" android:height="22dp"/>
            <gradient android:startColor="#FFFFFFFF" android:endColor="#FFE0E0E0" android:angle="270"/>
            <stroke android:width="1dp" android:color="#FF909090"/>
        </shape>
    </item>
    <item android:top="6dp" android:bottom="6dp" android:left="6dp" android:right="6dp">
        <shape android:shape="oval">
            <gradient android:startColor="#FF6AA6DA" android:endColor="#FF2B5A87" android:angle="270"/>
        </shape>
    </item>
</layer-list>
''')

write("drawable/ios6_radio_selector.xml", '''<?xml version="1.0" encoding="utf-8"?>
<selector xmlns:android="http://schemas.android.com/apk/res/android">
    <item android:state_checked="true" android:drawable="@drawable/ios6_radio_on"/>
    <item android:drawable="@drawable/ios6_radio_off"/>
</selector>
''')

# ---- iOS 7 Checkbox (flat blue square w/ white check)
write("drawable/ios7_checkbox_off.xml", '''<?xml version="1.0" encoding="utf-8"?>
<shape xmlns:android="http://schemas.android.com/apk/res/android" android:shape="rectangle">
    <size android:width="22dp" android:height="22dp"/>
    <corners android:radius="3dp"/>
    <solid android:color="#FFFFFFFF"/>
    <stroke android:width="1dp" android:color="#FFC7C7CC"/>
</shape>
''')

write("drawable/ios7_checkbox_on.xml", '''<?xml version="1.0" encoding="utf-8"?>
<layer-list xmlns:android="http://schemas.android.com/apk/res/android">
    <item>
        <shape android:shape="rectangle">
            <size android:width="22dp" android:height="22dp"/>
            <corners android:radius="3dp"/>
            <solid android:color="#FF007AFF"/>
        </shape>
    </item>
    <item android:top="4dp" android:bottom="4dp" android:left="6dp" android:right="6dp">
        <vector android:width="10dp" android:height="14dp" android:viewportWidth="12" android:viewportHeight="16">
            <path android:fillColor="#FFFFFFFF"
                android:pathData="M4.5,11.5L1,8l1.4,-1.4L4.5,8.7l5.1,-5.1L11,5z"/>
        </vector>
    </item>
</layer-list>
''')

write("drawable/ios7_checkbox_selector.xml", '''<?xml version="1.0" encoding="utf-8"?>
<selector xmlns:android="http://schemas.android.com/apk/res/android">
    <item android:state_checked="true" android:drawable="@drawable/ios7_checkbox_on"/>
    <item android:drawable="@drawable/ios7_checkbox_off"/>
</selector>
''')

# ---- iOS 7 Radio (flat blue dot)
write("drawable/ios7_radio_off.xml", '''<?xml version="1.0" encoding="utf-8"?>
<shape xmlns:android="http://schemas.android.com/apk/res/android" android:shape="oval">
    <size android:width="22dp" android:height="22dp"/>
    <solid android:color="#FFFFFFFF"/>
    <stroke android:width="1dp" android:color="#FFC7C7CC"/>
</shape>
''')

write("drawable/ios7_radio_on.xml", '''<?xml version="1.0" encoding="utf-8"?>
<layer-list xmlns:android="http://schemas.android.com/apk/res/android">
    <item>
        <shape android:shape="oval">
            <size android:width="22dp" android:height="22dp"/>
            <solid android:color="#FFFFFFFF"/>
            <stroke android:width="1dp" android:color="#FFC7C7CC"/>
        </shape>
    </item>
    <item android:top="6dp" android:bottom="6dp" android:left="6dp" android:right="6dp">
        <shape android:shape="oval">
            <solid android:color="#FF007AFF"/>
        </shape>
    </item>
</layer-list>
''')

write("drawable/ios7_radio_selector.xml", '''<?xml version="1.0" encoding="utf-8"?>
<selector xmlns:android="http://schemas.android.com/apk/res/android">
    <item android:state_checked="true" android:drawable="@drawable/ios7_radio_on"/>
    <item android:drawable="@drawable/ios7_radio_off"/>
</selector>
''')

def patch_theme(fname, theme_name, items, extra_styles):
    path = os.path.join(RES, "values", fname)
    s = open(path, encoding="utf-8").read()
    if "@style/Widget.Eggster.iOS" in s and "SeekBar" in s:
        print("already patched", fname); return
    pat = re.compile(r'(<style name="' + re.escape(theme_name) + r'"[^>]*>[\s\S]*?)(</style>)')
    s = pat.sub(lambda m: m.group(1) + items + "\n    " + m.group(2), s, count=1)
    s = s.replace("</resources>", extra_styles + "</resources>")
    open(path, "w", encoding="utf-8").write(s)
    print("patched", fname)

patch_theme(
    "themes_ios6.xml", "Theme.Eggster.iOS6",
    '        <item name="android:seekBarStyle">@style/Widget.Eggster.iOS6.SeekBar</item>\n'
    '        <item name="android:checkboxStyle">@style/Widget.Eggster.iOS6.CheckBox</item>\n'
    '        <item name="android:radioButtonStyle">@style/Widget.Eggster.iOS6.RadioButton</item>\n    ',
    '''    <style name="Widget.Eggster.iOS6.SeekBar" parent="@android:style/Widget.SeekBar">
        <item name="android:progressDrawable">@drawable/ios6_seekbar_track</item>
        <item name="android:thumb">@drawable/ios6_seekbar_thumb</item>
        <item name="android:maxHeight">8dp</item>
        <item name="android:minHeight">8dp</item>
        <item name="android:thumbOffset">13dp</item>
    </style>
    <style name="Widget.Eggster.iOS6.CheckBox" parent="Widget.AppCompat.CompoundButton.CheckBox">
        <item name="android:button">@drawable/ios6_checkbox_selector</item>
        <item name="buttonTint">@null</item>
    </style>
    <style name="Widget.Eggster.iOS6.RadioButton" parent="Widget.AppCompat.CompoundButton.RadioButton">
        <item name="android:button">@drawable/ios6_radio_selector</item>
        <item name="buttonTint">@null</item>
    </style>
''')

patch_theme(
    "themes_ios7.xml", "Theme.Eggster.iOS7",
    '        <item name="android:seekBarStyle">@style/Widget.Eggster.iOS7.SeekBar</item>\n'
    '        <item name="android:checkboxStyle">@style/Widget.Eggster.iOS7.CheckBox</item>\n'
    '        <item name="android:radioButtonStyle">@style/Widget.Eggster.iOS7.RadioButton</item>\n    ',
    '''    <style name="Widget.Eggster.iOS7.SeekBar" parent="@android:style/Widget.SeekBar">
        <item name="android:progressDrawable">@drawable/ios7_seekbar_track</item>
        <item name="android:thumb">@drawable/ios7_seekbar_thumb</item>
        <item name="android:maxHeight">4dp</item>
        <item name="android:minHeight">4dp</item>
        <item name="android:thumbOffset">13dp</item>
    </style>
    <style name="Widget.Eggster.iOS7.CheckBox" parent="Widget.AppCompat.CompoundButton.CheckBox">
        <item name="android:button">@drawable/ios7_checkbox_selector</item>
        <item name="buttonTint">@null</item>
    </style>
    <style name="Widget.Eggster.iOS7.RadioButton" parent="Widget.AppCompat.CompoundButton.RadioButton">
        <item name="android:button">@drawable/ios7_radio_selector</item>
        <item name="buttonTint">@null</item>
    </style>
''')
print("WIDGETS DONE")
