import os, re, glob, sys
import xml.etree.ElementTree as ET

RES = "app/src/main/res"
JAVA = "app/src/main/java/Boffyz/xposed/EggsterReACTV"
SCREEN = os.path.join(JAVA, "screensavers")

# ---------- 1. Strings ----------
sp = os.path.join(RES, "values/screensaver_strings.xml")
s = open(sp, encoding="utf-8").read()
s = re.sub(r'\s*<string name="win95_[^"]*">[^<]*</string>', '', s)

new_strings = '''    <string name="ss_mystify_name">Mystify (Windows 95)</string>
    <string name="ss_mystify_summary">Classic bouncing lines with fading trails</string>
    <string name="ss_mystify_desc">Recreates the classic Windows 95 Mystify screensaver: colourful polygons bounce around and leave fading trails.</string>
    <string name="ss_mystify_speed">Speed: %1$d</string>
    <string name="ss_mystify_shapes">Shapes: %1$d</string>
    <string name="ss_mystify_trail">Trail length: %1$d</string>
    <string name="ss_mystify_palette_header">Colours</string>
    <string name="ss_mystify_palette_classic">Classic (cyan &amp; magenta)</string>
    <string name="ss_mystify_palette_terminal">Terminal green</string>
    <string name="ss_mystify_palette_fire">Fire (orange &amp; yellow)</string>
    <string name="ss_mystify_palette_rainbow">Rainbow</string>
    <string name="ss_dream_unavailable">Could not open screen saver settings</string>
'''
if 'name="ss_mystify_name"' not in s:
    s = s.replace('</resources>', new_strings + '</resources>')
open(sp, "w", encoding="utf-8").write(s)
print("strings patched")

# ---------- 2. Hub layout (Flying-style row for Mystify) ----------
hub = '''<?xml version="1.0" encoding="utf-8"?>
<LinearLayout xmlns:android="http://schemas.android.com/apk/res/android"
              xmlns:app="http://schemas.android.com/apk/res-auto"
              android:layout_width="match_parent"
              android:layout_height="match_parent"
              android:orientation="vertical">

    <androidx.appcompat.widget.Toolbar
            android:id="@+id/toolbar"
            android:layout_width="match_parent"
            android:layout_height="?attr/actionBarSize"
            android:background="?attr/colorPrimary"
            android:theme="@style/AppTheme.AppBarOverlay"
            app:popupTheme="@style/AppTheme.PopupOverlay"/>

    <LinearLayout
            android:layout_width="match_parent"
            android:layout_height="wrap_content"
            android:orientation="vertical"
            android:padding="12dp">

        <RelativeLayout
                android:id="@+id/hub_flying"
                android:layout_width="match_parent"
                android:layout_height="wrap_content"
                android:layout_marginBottom="8dp"
                android:clickable="true"
                android:foreground="?attr/selectableItemBackground"
                android:padding="14dp">

            <ImageView
                    android:id="@+id/hub_flying_image"
                    android:layout_width="56dp"
                    android:layout_height="56dp"
                    android:contentDescription="@string/ss_saver_name"
                    android:scaleType="fitCenter"
                    android:src="@drawable/logo_screensavers"/>

            <LinearLayout
                    android:layout_width="wrap_content"
                    android:layout_height="wrap_content"
                    android:layout_centerVertical="true"
                    android:layout_toEndOf="@+id/hub_flying_image"
                    android:layout_toRightOf="@+id/hub_flying_image"
                    android:orientation="vertical"
                    android:paddingLeft="14dp"
                    android:paddingRight="14dp">

                <TextView
                        android:layout_width="wrap_content"
                        android:layout_height="wrap_content"
                        android:text="@string/ss_saver_name"
                        android:textSize="17sp"
                        android:textStyle="bold"/>

                <TextView
                        android:layout_width="wrap_content"
                        android:layout_height="wrap_content"
                        android:text="@string/ss_flying_summary"
                        android:textSize="13sp"/>
            </LinearLayout>
        </RelativeLayout>

        <RelativeLayout
                android:id="@+id/hub_maze"
                android:layout_width="match_parent"
                android:layout_height="wrap_content"
                android:layout_marginBottom="8dp"
                android:clickable="true"
                android:foreground="?attr/selectableItemBackground"
                android:padding="14dp">

            <ImageView
                    android:id="@+id/hub_maze_image"
                    android:layout_width="56dp"
                    android:layout_height="56dp"
                    android:contentDescription="@string/ss_maze_name"
                    android:scaleType="fitCenter"
                    android:src="@drawable/logo_maze"/>

            <LinearLayout
                    android:layout_width="wrap_content"
                    android:layout_height="wrap_content"
                    android:layout_centerVertical="true"
                    android:layout_toEndOf="@+id/hub_maze_image"
                    android:layout_toRightOf="@+id/hub_maze_image"
                    android:orientation="vertical"
                    android:paddingLeft="14dp"
                    android:paddingRight="14dp">

                <TextView
                        android:layout_width="wrap_content"
                        android:layout_height="wrap_content"
                        android:text="@string/ss_maze_name"
                        android:textSize="17sp"
                        android:textStyle="bold"/>

                <TextView
                        android:layout_width="wrap_content"
                        android:layout_height="wrap_content"
                        android:text="@string/ss_maze_summary"
                        android:textSize="13sp"/>
            </LinearLayout>
        </RelativeLayout>

        <RelativeLayout
                android:id="@+id/hub_mystify"
                android:layout_width="match_parent"
                android:layout_height="wrap_content"
                android:layout_marginBottom="8dp"
                android:clickable="true"
                android:foreground="?attr/selectableItemBackground"
                android:padding="14dp">

            <ImageView
                    android:id="@+id/hub_mystify_image"
                    android:layout_width="56dp"
                    android:layout_height="56dp"
                    android:contentDescription="@string/ss_mystify_name"
                    android:scaleType="fitCenter"
                    android:src="@drawable/logo_screensavers"/>

            <LinearLayout
                    android:layout_width="wrap_content"
                    android:layout_height="wrap_content"
                    android:layout_centerVertical="true"
                    android:layout_toEndOf="@+id/hub_mystify_image"
                    android:layout_toRightOf="@+id/hub_mystify_image"
                    android:orientation="vertical"
                    android:paddingLeft="14dp"
                    android:paddingRight="14dp">

                <TextView
                        android:layout_width="wrap_content"
                        android:layout_height="wrap_content"
                        android:text="@string/ss_mystify_name"
                        android:textSize="17sp"
                        android:textStyle="bold"/>

                <TextView
                        android:layout_width="wrap_content"
                        android:layout_height="wrap_content"
                        android:text="@string/ss_mystify_summary"
                        android:textSize="13sp"/>
            </LinearLayout>
        </RelativeLayout>

    </LinearLayout>
</LinearLayout>
'''
open(os.path.join(RES, "layout/activity_screensaver_hub.xml"), "w", encoding="utf-8").write(hub)
print("hub layout rewritten")

# ---------- 3. ScreensaversActivity ----------
sa = os.path.join(SCREEN, "ScreensaversActivity.java")
s = open(sa, encoding="utf-8").read()
s = s.replace("        bindWin95Screensavers();\n", "")
s = re.sub(r'\n    private void bindWin95Screensavers\(\) \{[\s\S]*?\n    \}\n', '\n', s)

old_maze = '''        findViewById(R.id.hub_maze).setOnClickListener(new View.OnClickListener() {
            @Override
            public void onClick(View v) {
                startActivity(new Intent(ScreensaversActivity.this, MazeSettingsActivity.class));
            }
        });'''
new_maze = old_maze + '''

        findViewById(R.id.hub_mystify).setOnClickListener(new View.OnClickListener() {
            @Override
            public void onClick(View v) {
                startActivity(new Intent(ScreensaversActivity.this, MystifySettingsActivity.class));
            }
        });'''
if old_maze in s:
    s = s.replace(old_maze, new_maze, 1)
    print("ScreensaversActivity wired")
else:
    print("WARN: hub_maze block not found")
open(sa, "w", encoding="utf-8").write(s)

# ---------- 4. Manifest ----------
mp = "app/src/main/AndroidManifest.xml"
m = open(mp, encoding="utf-8").read()
m = re.sub(r'\s*<activity[^>]*Win95PreviewActivity[^>]*/>', '', m)
m = re.sub(r'\s*<service[^>]*Win95[^>]*>[\s\S]*?</service>', '', m)

if "MystifyDreamService" not in m:
    block = '''
        <activity
                android:name=".screensavers.MystifySettingsActivity"
                android:exported="false"
                android:label="@string/ss_mystify_name"
                android:theme="@style/AppTheme.NoActionBar" />

        <activity
                android:name=".screensavers.MystifyPreviewActivity"
                android:exported="false"
                android:configChanges="orientation|screenSize|keyboardHidden"
                android:theme="@android:style/Theme.DeviceDefault.NoActionBar.Fullscreen" />

        <service
                android:name=".screensavers.MystifyDreamService"
                android:exported="true"
                android:icon="@mipmap/ic_launcher"
                android:label="@string/ss_mystify_name"
                android:permission="android.permission.BIND_DREAM_SERVICE">
            <intent-filter>
                <action android:name="android.service.dreams.DreamService"/>
                <category android:name="android.intent.category.DEFAULT"/>
            </intent-filter>
            <meta-data android:name="android.service.dream" android:resource="@xml/mystify_dream"/>
        </service>
'''
    m = m.replace("    </application>", block + "    </application>", 1)
    print("manifest patched")
else:
    print("manifest already has MystifyDreamService")
open(mp, "w", encoding="utf-8").write(m)

# ---------- 5. Delete old Win95 files ----------
for p in [
    os.path.join(SCREEN, "Win95Views.java"),
    os.path.join(SCREEN, "Win95DreamService.java"),
    os.path.join(SCREEN, "Win95MystifyService.java"),
    os.path.join(SCREEN, "Win95PipesService.java"),
    os.path.join(SCREEN, "Win95FlowerBoxService.java"),
    os.path.join(SCREEN, "Win95PreviewActivity.java"),
    os.path.join(RES, "xml/pipes_dream.xml"),
    os.path.join(RES, "xml/flowerbox_dream.xml"),
]:
    if os.path.exists(p):
        os.remove(p)
        print("removed", p)

# ---------- 6. Validate ----------
for f in glob.glob(os.path.join(RES, "**/*.xml"), recursive=True):
    ET.parse(f)
print("XML valid")

bad = []
for root, dirs, files in os.walk("app/src"):
    for fn in files:
        if fn.endswith((".java", ".kt", ".xml")):
            p = os.path.join(root, fn)
            try:
                data = open(p, encoding="utf-8", errors="ignore").read()
            except Exception:
                continue
            if "Win95" in data:
                bad.append(p)
if bad:
    print("LEFTOVER Win95 references:", bad)
    sys.exit(1)
print("no leftover Win95 references")

for f in [
    os.path.join(SCREEN, "MystifyView.java"),
    os.path.join(SCREEN, "MystifyPrefs.java"),
    os.path.join(SCREEN, "MystifySettingsActivity.java"),
    os.path.join(SCREEN, "MystifyDreamService.java"),
    os.path.join(SCREEN, "MystifyPreviewActivity.java"),
    sa,
]:
    c = open(f, encoding="utf-8").read()
    if c.count("{") != c.count("}"):
        print("IMBALANCED", f, c.count("{"), c.count("}"))
        sys.exit(1)
print("braces OK")
print("WIRE DONE")
