import os, re

RES = "app/src/main/res"
def write(rel, text):
    full = os.path.join(RES, rel)
    os.makedirs(os.path.dirname(full), exist_ok=True)
    open(full, "w", encoding="utf-8").write(text)
    print("wrote", full)

def anim(name, fromX, toX, dur):
    write("anim/" + name, '''<?xml version="1.0" encoding="utf-8"?>
<set xmlns:android="http://schemas.android.com/apk/res/android"
    android:shareInterpolator="true"
    android:interpolator="@android:anim/decelerate_interpolator">
    <translate
        android:fromXDelta="%s"
        android:toXDelta="%s"
        android:duration="%d"/>
</set>
''' % (fromX, toX, dur))

# iOS 6 push/pop (parallax -30%)
anim("ios6_push_in", "100%p", "0", 300)
anim("ios6_push_out", "0", "-30%p", 300)
anim("ios6_pop_in", "-30%p", "0", 300)
anim("ios6_pop_out", "0", "100%p", 300)

# iOS 7 push/pop (slightly faster, less parallax)
anim("ios7_push_in", "100%p", "0", 260)
anim("ios7_push_out", "0", "-25%p", 260)
anim("ios7_pop_in", "-25%p", "0", 260)
anim("ios7_pop_out", "0", "100%p", 260)

def patch_theme(fname, theme_name, items, extra_styles):
    path = os.path.join(RES, "values", fname)
    s = open(path, encoding="utf-8").read()
    if "@style/Animation.Eggster." not in s:
        pat = re.compile(r'(<style name="' + re.escape(theme_name) + r'"[^>]*>[\s\S]*?)(</style>)')
        s = pat.sub(lambda m: m.group(1) + items + "\n    " + m.group(2), s, count=1)
        s = s.replace("</resources>", extra_styles + "</resources>")
        open(path, "w", encoding="utf-8").write(s)
        print("patched", fname)
    else:
        print("already patched", fname)

patch_theme(
    "themes_ios6.xml", "Theme.Eggster.iOS6",
    '        <item name="android:windowAnimationStyle">@style/Animation.Eggster.iOS6</item>\n    ',
    '''    <style name="Animation.Eggster.iOS6" parent="@android:style/Animation.Activity">
        <item name="android:activityOpenEnterAnimation">@anim/ios6_push_in</item>
        <item name="android:activityOpenExitAnimation">@anim/ios6_push_out</item>
        <item name="android:activityCloseEnterAnimation">@anim/ios6_pop_in</item>
        <item name="android:activityCloseExitAnimation">@anim/ios6_pop_out</item>
    </style>
''')

patch_theme(
    "themes_ios7.xml", "Theme.Eggster.iOS7",
    '        <item name="android:windowAnimationStyle">@style/Animation.Eggster.iOS7</item>\n    ',
    '''    <style name="Animation.Eggster.iOS7" parent="@android:style/Animation.Activity">
        <item name="android:activityOpenEnterAnimation">@anim/ios7_push_in</item>
        <item name="android:activityOpenExitAnimation">@anim/ios7_push_out</item>
        <item name="android:activityCloseEnterAnimation">@anim/ios7_pop_in</item>
        <item name="android:activityCloseExitAnimation">@anim/ios7_pop_out</item>
    </style>
''')
print("ANIM DONE")
