import os, re, sys

BASE = "app/src/main/res"
ROOT = "app/src/main/java/Boffyz/xposed/EggsterReACTV"

def write(path, text):
    full = os.path.join(BASE, path)
    os.makedirs(os.path.dirname(full), exist_ok=True)
    with open(full, "w", encoding="utf-8") as f:
        f.write(text)
    print("wrote", full)

GB = '''<?xml version="1.0" encoding="utf-8"?>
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
        android:textColor="#FFFFFFFF"
        android:textSize="18sp"
        android:maxLines="1"
        android:ellipsize="end" />

    <androidx.appcompat.widget.SwitchCompat
        android:id="@+id/egg_select"
        android:layout_width="wrap_content"
        android:layout_height="wrap_content"
        android:layout_marginStart="8dp" />
</LinearLayout>
'''

CM = '''<?xml version="1.0" encoding="utf-8"?>
<LinearLayout xmlns:android="http://schemas.android.com/apk/res/android"
    android:layout_width="match_parent"
    android:layout_height="wrap_content"
    android:orientation="horizontal"
    android:gravity="center_vertical"
    android:minHeight="72dp"
    android:padding="12dp"
    android:background="?attr/selectableItemBackground">

    <ImageView
        android:id="@+id/egg_image"
        android:layout_width="48dp"
        android:layout_height="48dp"
        android:layout_marginEnd="16dp"
        android:scaleType="fitCenter"
        android:contentDescription="@null" />

    <LinearLayout
        android:layout_width="0dp"
        android:layout_height="wrap_content"
        android:layout_weight="1"
        android:orientation="vertical">

        <TextView
            android:id="@+id/egg_title"
            android:layout_width="match_parent"
            android:layout_height="wrap_content"
            android:textColor="#FFFFFFFF"
            android:textSize="22sp"
            android:maxLines="1"
            android:ellipsize="end" />

        <TextView
            android:id="@+id/egg_subtitle"
            android:layout_width="match_parent"
            android:layout_height="wrap_content"
            android:layout_marginTop="2dp"
            android:textColor="#FFB3B3B3"
            android:textSize="14sp"
            android:maxLines="1"
            android:ellipsize="end" />
    </LinearLayout>

    <androidx.appcompat.widget.SwitchCompat
        android:id="@+id/egg_select"
        android:layout_width="wrap_content"
        android:layout_height="wrap_content"
        android:layout_marginStart="8dp" />
</LinearLayout>
'''

MATERIAL = '''<?xml version="1.0" encoding="utf-8"?>
<LinearLayout xmlns:android="http://schemas.android.com/apk/res/android"
    android:layout_width="match_parent"
    android:layout_height="wrap_content"
    android:orientation="horizontal"
    android:gravity="center_vertical"
    android:minHeight="72dp"
    android:padding="16dp"
    android:background="?attr/selectableItemBackground">

    <ImageView
        android:id="@+id/egg_image"
        android:layout_width="24dp"
        android:layout_height="24dp"
        android:layout_marginEnd="16dp"
        android:scaleType="fitCenter"
        android:contentDescription="@null" />

    <TextView
        android:id="@+id/egg_title"
        android:layout_width="0dp"
        android:layout_height="wrap_content"
        android:layout_weight="1"
        android:textColor="#FF212121"
        android:textSize="16sp"
        android:maxLines="1"
        android:ellipsize="end" />

    <androidx.appcompat.widget.SwitchCompat
        android:id="@+id/egg_select"
        android:layout_width="wrap_content"
        android:layout_height="wrap_content"
        android:layout_marginStart="8dp" />
</LinearLayout>
'''

MATERIAL_YOU = MATERIAL.replace('android:textColor="#FF212121"',
                                 'android:textColor="?android:attr/textColorPrimary"')

write("layout/item_easter_egg_gb.xml", GB)
write("layout/item_easter_egg_holo.xml", GB)
write("layout/item_easter_egg_cm.xml", CM)
write("layout/item_easter_egg_material.xml", MATERIAL)
write("layout/item_easter_egg_material_you.xml", MATERIAL_YOU)

# Subtitle string
strings_path = "app/src/main/res/values/strings.xml"
with open(strings_path, encoding="utf-8") as f:
    s = f.read()
if "cm_egg_subtitle" not in s:
    s = s.replace("</resources>",
                  '    <string name="cm_egg_subtitle">Preview this Android Easter egg</string>\n</resources>')
    with open(strings_path, "w", encoding="utf-8") as f:
        f.write(s)
    print("added cm_egg_subtitle")

# Patch EggAdapter
adapter_path = os.path.join(ROOT, "ui/list/EggAdapter.java")
with open(adapter_path, encoding="utf-8") as f:
    adapter = f.read()

new_getview = '''public View getView(int position, View convertView, ViewGroup parent) {
        final Egg egg = getItem(position);
        String themeId = ThemeManager.getThemeId(context);

        int layoutRes = R.layout.item_easter_egg_material;
        if (ThemeManager.GINGERBREAD.equals(themeId)) {
            layoutRes = R.layout.item_easter_egg_gb;
        } else if (ThemeManager.HOLO.equals(themeId)) {
            layoutRes = R.layout.item_easter_egg_holo;
        } else if (ThemeManager.CYANOGENMOD.equals(themeId)) {
            layoutRes = R.layout.item_easter_egg_cm;
        } else if (ThemeManager.MATERIAL_YOU.equals(themeId)) {
            layoutRes = R.layout.item_easter_egg_material_you;
        }

        if (convertView == null) {
            convertView = LayoutInflater.from(context).inflate(layoutRes, parent, false);
        }

        if (ThemeManager.HOLO.equals(themeId)) {
            convertView.setBackgroundResource(R.drawable.holo_list_selector);
            if (Build.VERSION.SDK_INT >= Build.VERSION_CODES.M) {
                convertView.setForeground(null);
            }
        } else if (ThemeManager.GINGERBREAD.equals(themeId)) {
            convertView.setBackgroundResource(0);
            if (Build.VERSION.SDK_INT >= Build.VERSION_CODES.M) {
                convertView.setForeground(null);
            }
        } else if (ThemeManager.CYANOGENMOD.equals(themeId)) {
            convertView.setBackgroundResource(R.drawable.holo_list_selector);
            if (Build.VERSION.SDK_INT >= Build.VERSION_CODES.M) {
                convertView.setForeground(null);
            }
        }

        switchHandler(convertView, position);
        itemHandler(convertView, egg);

        return convertView;
    }'''

match = re.search(r'public View getView\(int position, View convertView, ViewGroup parent\)\s*\{', adapter)
if not match:
    print("WARNING: getView not found")
    sys.exit(1)

start = match.start()
depth = 0
i = match.end() - 1
while i < len(adapter):
    if adapter[i] == '{':
        depth += 1
    elif adapter[i] == '}':
        depth -= 1
        if depth == 0:
            break
    i += 1
end = i + 1

adapter = adapter[:start] + new_getview + adapter[end:]
print("replaced getView")

if "egg_subtitle" not in adapter:
    old_line = "textView.setText(name);"
    new_line = '''textView.setText(name);
        TextView subtitle = (TextView) convertView.findViewById(R.id.egg_subtitle);
        if (subtitle != null) {
            subtitle.setText(R.string.cm_egg_subtitle);
        }'''
    if old_line in adapter:
        adapter = adapter.replace(old_line, new_line, 1)
        print("added subtitle to itemHandler")
    else:
        print("WARNING: textView.setText(name) not found")
        sys.exit(1)

with open(adapter_path, "w", encoding="utf-8") as f:
    f.write(adapter)
print("EggAdapter.java patched")

# Validate
import glob, xml.etree.ElementTree as ET
for f in glob.glob("app/src/main/res/**/*.xml", recursive=True):
    ET.parse(f)
print("all XML valid")

for f in [adapter_path]:
    c = open(f, encoding="utf-8").read()
    if c.count("{") != c.count("}"):
        print("IMBALANCED: %s {=%d }=%d" % (f, c.count("{"), c.count("}")))
        sys.exit(1)
    print("braces OK")

print("DONE")
