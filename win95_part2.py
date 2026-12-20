import os, re, glob
import xml.etree.ElementTree as ET

RES = "app/src/main/res"
JAVA = "app/src/main/java/Boffyz/xposed/EggsterReACTV"

# 1. Manifest
mp = "app/src/main/AndroidManifest.xml"
m = open(mp, encoding="utf-8").read()
if "Win95MystifyService" not in m:
    block = '''
        <activity
                android:name=".screensavers.Win95PreviewActivity"
                android:exported="false"
                android:configChanges="orientation|screenSize|keyboardHidden"
                android:theme="@android:style/Theme.DeviceDefault.NoActionBar.Fullscreen" />

        <service android:name=".screensavers.Win95MystifyService"
                android:exported="true"
                android:icon="@mipmap/ic_launcher"
                android:label="@string/win95_mystify"
                android:permission="android.permission.BIND_DREAM_SERVICE">
            <intent-filter><action android:name="android.service.dreams.DreamService"/><category android:name="android.intent.category.DEFAULT"/></intent-filter>
            <meta-data android:name="android.service.dream" android:resource="@xml/mystify_dream"/>
        </service>

        <service android:name=".screensavers.Win95PipesService"
                android:exported="true"
                android:icon="@mipmap/ic_launcher"
                android:label="@string/win95_pipes"
                android:permission="android.permission.BIND_DREAM_SERVICE">
            <intent-filter><action android:name="android.service.dreams.DreamService"/><category android:name="android.intent.category.DEFAULT"/></intent-filter>
            <meta-data android:name="android.service.dream" android:resource="@xml/pipes_dream"/>
        </service>

        <service android:name=".screensavers.Win95FlowerBoxService"
                android:exported="true"
                android:icon="@mipmap/ic_launcher"
                android:label="@string/win95_flowerbox"
                android:permission="android.permission.BIND_DREAM_SERVICE">
            <intent-filter><action android:name="android.service.dreams.DreamService"/><category android:name="android.intent.category.DEFAULT"/></intent-filter>
            <meta-data android:name="android.service.dream" android:resource="@xml/flowerbox_dream"/>
        </service>
'''
    m = m.replace("    </application>", block + "    </application>", 1)
    open(mp, "w", encoding="utf-8").write(m)
    print("manifest patched")
else:
    print("manifest already patched")

# 2. Strings
sp = os.path.join(RES, "values/screensaver_strings.xml")
s = open(sp, encoding="utf-8").read()
if "win95_mystify" not in s:
    add = '''    <string name="win95_mystify">Mystify (Windows 95)</string>
    <string name="win95_pipes">3D Pipes (Windows 95)</string>
    <string name="win95_flowerbox">3D FlowerBox (Windows 95)</string>
</resources>'''
    s = s.replace("</resources>", add)
    open(sp, "w", encoding="utf-8").write(s)
    print("strings added")
else:
    print("strings already present")

# 3. activity_screensaver_hub.xml rows
hp = os.path.join(RES, "layout/activity_screensaver_hub.xml")
h = open(hp, encoding="utf-8").read()
if "ss_win95_mystify" not in h:
    rows = '''
    <LinearLayout
        android:id="@+id/ss_win95_mystify"
        android:layout_width="match_parent"
        android:layout_height="wrap_content"
        android:orientation="horizontal"
        android:gravity="center_vertical"
        android:padding="16dp"
        android:clickable="true"
        android:background="?attr/selectableItemBackground">
        <ImageView android:layout_width="40dp" android:layout_height="40dp"
            android:src="@drawable/logo_screensavers" android:contentDescription="@null"/>
        <TextView android:layout_width="wrap_content" android:layout_height="wrap_content"
            android:layout_marginStart="16dp" android:textSize="16sp"
            android:text="@string/win95_mystify"/>
    </LinearLayout>

    <LinearLayout
        android:id="@+id/ss_win95_pipes"
        android:layout_width="match_parent"
        android:layout_height="wrap_content"
        android:orientation="horizontal"
        android:gravity="center_vertical"
        android:padding="16dp"
        android:clickable="true"
        android:background="?attr/selectableItemBackground">
        <ImageView android:layout_width="40dp" android:layout_height="40dp"
            android:src="@drawable/logo_screensavers" android:contentDescription="@null"/>
        <TextView android:layout_width="wrap_content" android:layout_height="wrap_content"
            android:layout_marginStart="16dp" android:textSize="16sp"
            android:text="@string/win95_pipes"/>
    </LinearLayout>

    <LinearLayout
        android:id="@+id/ss_win95_flowerbox"
        android:layout_width="match_parent"
        android:layout_height="wrap_content"
        android:orientation="horizontal"
        android:gravity="center_vertical"
        android:padding="16dp"
        android:clickable="true"
        android:background="?attr/selectableItemBackground">
        <ImageView android:layout_width="40dp" android:layout_height="40dp"
            android:src="@drawable/logo_screensavers" android:contentDescription="@null"/>
        <TextView android:layout_width="wrap_content" android:layout_height="wrap_content"
            android:layout_marginStart="16dp" android:textSize="16sp"
            android:text="@string/win95_flowerbox"/>
    </LinearLayout>
'''
    idx = h.rfind("</")
    if idx != -1:
        h = h[:idx] + rows + h[idx:]
        open(hp, "w", encoding="utf-8").write(h)
        print("hub rows added")
else:
    print("hub rows already present")

# 4. ScreensaversActivity.java bindings
ap = os.path.join(JAVA, "screensavers/ScreensaversActivity.java")
a = open(ap, encoding="utf-8").read()
if "bindWin95Screensavers" not in a:
    # insert call after setContentView statement
    m2 = re.search(r'setContentView\([^;]+\);', a)
    if m2:
        a = a[:m2.end()] + "\n        bindWin95Screensavers();" + a[m2.end():]
    helper = '''
    private void bindWin95Screensavers() {
        int[][] ids = {
            { R.id.ss_win95_mystify, Win95DreamService.MODE_MYSTIFY },
            { R.id.ss_win95_pipes, Win95DreamService.MODE_PIPES },
            { R.id.ss_win95_flowerbox, Win95DreamService.MODE_FLOWERBOX }
        };
        for (final int[] pair : ids) {
            View v = findViewById(pair[0]);
            if (v != null) {
                v.setOnClickListener(new View.OnClickListener() {
                    @Override public void onClick(View view) {
                        startActivity(new android.content.Intent(
                                ScreensaversActivity.this, Win95PreviewActivity.class)
                                .putExtra(Win95DreamService.EXTRA_MODE, pair[1]));
                    }
                });
            }
        }
    }
'''
    # ensure import View
    if "import android.view.View;" not in a:
        a = a.replace("import android.os.Bundle;", "import android.os.Bundle;\nimport android.view.View;", 1)
    last = a.rstrip().rfind("}")
    a = a[:last] + helper + "\n" + a[last:]
    open(ap, "w", encoding="utf-8").write(a)
    print("ScreensaversActivity patched")
else:
    print("ScreensaversActivity already patched")

# validate
for f in glob.glob(os.path.join(RES, "**/*.xml"), recursive=True):
    ET.parse(f)
print("XML valid")
print("PART 2 DONE")
