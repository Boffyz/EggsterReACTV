import os

RES = "app/src/main/res"

def write(rel, text):
    full = os.path.join(RES, rel)
    os.makedirs(os.path.dirname(full), exist_ok=True)
    open(full, "w", encoding="utf-8").write(text)
    print("wrote", full)

write("drawable/ios6_navbar.xml", '''<?xml version="1.0" encoding="utf-8"?>
<layer-list xmlns:android="http://schemas.android.com/apk/res/android">
    <item>
        <shape android:shape="rectangle">
            <solid android:color="#FF2B4A6F"/>
        </shape>
    </item>
    <item android:bottom="1dp">
        <shape android:shape="rectangle">
            <gradient
                android:startColor="#FF8AB0D4"
                android:centerColor="#FF5A87B8"
                android:endColor="#FF3A6B9E"
                android:angle="270"/>
        </shape>
    </item>
</layer-list>
''')

write("drawable/ios6_btn.xml", '''<?xml version="1.0" encoding="utf-8"?>
<selector xmlns:android="http://schemas.android.com/apk/res/android">
    <item android:state_pressed="true">
        <shape android:shape="rectangle">
            <corners android:radius="8dp"/>
            <gradient android:startColor="#FF2B5A87" android:endColor="#FF1F3F5F" android:angle="270"/>
        </shape>
    </item>
    <item android:state_enabled="false">
        <shape android:shape="rectangle">
            <corners android:radius="8dp"/>
            <solid android:color="#FFC8C8C8"/>
            <stroke android:width="1dp" android:color="#FFA0A0A0"/>
        </shape>
    </item>
    <item>
        <shape android:shape="rectangle">
            <corners android:radius="8dp"/>
            <gradient android:startColor="#FFB5D5F0" android:centerColor="#FF5A87B8" android:endColor="#FF3A6B9E" android:angle="270"/>
            <stroke android:width="1dp" android:color="#FF2B4A6F"/>
        </shape>
    </item>
</selector>
''')

write("drawable/ios6_switch_track.xml", '''<?xml version="1.0" encoding="utf-8"?>
<selector xmlns:android="http://schemas.android.com/apk/res/android">
    <item android:state_checked="true">
        <shape android:shape="rectangle">
            <size android:width="51dp" android:height="31dp"/>
            <corners android:radius="16dp"/>
            <gradient android:startColor="#FF4A8BC0" android:endColor="#FF2B5A87" android:angle="270"/>
            <stroke android:width="1dp" android:color="#FF1F3F5F"/>
        </shape>
    </item>
    <item>
        <shape android:shape="rectangle">
            <size android:width="51dp" android:height="31dp"/>
            <corners android:radius="16dp"/>
            <solid android:color="#FFE8E8E8"/>
            <stroke android:width="1dp" android:color="#FFB0B0B0"/>
        </shape>
    </item>
</selector>
''')

write("drawable/ios6_switch_thumb.xml", '''<?xml version="1.0" encoding="utf-8"?>
<selector xmlns:android="http://schemas.android.com/apk/res/android">
    <item>
        <shape android:shape="oval">
            <size android:width="27dp" android:height="27dp"/>
            <gradient android:startColor="#FFFFFFFF" android:endColor="#FFE0E0E0" android:angle="270"/>
            <stroke android:width="1dp" android:color="#FF909090"/>
        </shape>
    </item>
</selector>
''')

write("drawable/ios6_dialog_bg.xml", '''<?xml version="1.0" encoding="utf-8"?>
<shape xmlns:android="http://schemas.android.com/apk/res/android" android:shape="rectangle">
    <solid android:color="#FFF0F0F0"/>
    <corners android:radius="10dp"/>
    <stroke android:width="1dp" android:color="#FF808080"/>
    <padding android:left="2dp" android:right="2dp" android:top="2dp" android:bottom="2dp"/>
</shape>
''')

write("drawable/ios6_divider.xml", '''<?xml version="1.0" encoding="utf-8"?>
<shape xmlns:android="http://schemas.android.com/apk/res/android" android:shape="rectangle">
    <size android:height="1dp"/>
    <solid android:color="#FFC8C8C8"/>
</shape>
''')

write("drawable/ios6_row_selector.xml", '''<?xml version="1.0" encoding="utf-8"?>
<selector xmlns:android="http://schemas.android.com/apk/res/android">
    <item android:state_pressed="true">
        <shape android:shape="rectangle">
            <solid android:color="#FF3078CC"/>
        </shape>
    </item>
    <item>
        <shape android:shape="rectangle">
            <solid android:color="#FFFFFFFF"/>
        </shape>
    </item>
</selector>
''')

write("layout/item_easter_egg_ios6.xml", '''<?xml version="1.0" encoding="utf-8"?>
<LinearLayout xmlns:android="http://schemas.android.com/apk/res/android"
    android:layout_width="match_parent"
    android:layout_height="wrap_content"
    android:orientation="horizontal"
    android:gravity="center_vertical"
    android:minHeight="60dp"
    android:padding="12dp">

    <ImageView
        android:id="@+id/egg_image"
        android:layout_width="44dp"
        android:layout_height="44dp"
        android:layout_marginEnd="12dp"
        android:scaleType="fitCenter"
        android:contentDescription="@null" />

    <TextView
        android:id="@+id/egg_title"
        android:layout_width="0dp"
        android:layout_height="wrap_content"
        android:layout_weight="1"
        android:textColor="#FF000000"
        android:textSize="17sp"
        android:maxLines="1"
        android:ellipsize="end" />

    <androidx.appcompat.widget.SwitchCompat
        android:id="@+id/egg_select"
        android:layout_width="wrap_content"
        android:layout_height="wrap_content"
        android:layout_marginStart="8dp" />
</LinearLayout>
''')

write("values/themes_ios6.xml", '''<?xml version="1.0" encoding="utf-8"?>
<resources>
    <style name="Theme.Eggster.iOS6" parent="Theme.AppCompat.Light.NoActionBar">
        <item name="android:windowBackground">#FFE8E8E8</item>
        <item name="colorPrimary">#FF3A6B9E</item>
        <item name="colorPrimaryDark">#FF2B4A6F</item>
        <item name="colorAccent">#FF007AFF</item>
        <item name="colorControlNormal">#FF9A9A9A</item>
        <item name="colorControlActivated">#FF3A6B9E</item>
        <item name="colorControlHighlight">#FF3078CC</item>
        <item name="android:textColorPrimary">#FF000000</item>
        <item name="android:textColorSecondary">#FF505050</item>
        <item name="android:textColorHint">#FF909090</item>
        <item name="android:listDivider">@drawable/ios6_divider</item>
        <item name="android:alertDialogTheme">@style/Theme.Eggster.iOS6.Dialog</item>
        <item name="buttonStyle">@style/Widget.Eggster.iOS6.Button</item>
        <item name="switchStyle">@style/Widget.Eggster.iOS6.Switch</item>
        <item name="android:statusBarColor">#FF2B4A6F</item>
        <item name="android:navigationBarColor">#FF2B4A6F</item>
    </style>

    <style name="Theme.Eggster.iOS6.Dialog" parent="Theme.AppCompat.Dialog.Alert">
        <item name="android:windowBackground">@drawable/ios6_dialog_bg</item>
        <item name="colorAccent">#FF007AFF</item>
        <item name="colorControlNormal">#FF9A9A9A</item>
        <item name="colorControlActivated">#FF3A6B9E</item>
        <item name="android:textColorPrimary">#FF000000</item>
        <item name="android:textColorSecondary">#FF505050</item>
        <item name="android:textColorAlertDialogListItem">#FF000000</item>
        <item name="buttonBarPositiveButtonStyle">@style/Widget.Eggster.iOS6.DialogButton</item>
        <item name="buttonBarNegativeButtonStyle">@style/Widget.Eggster.iOS6.DialogButton</item>
        <item name="buttonBarNeutralButtonStyle">@style/Widget.Eggster.iOS6.DialogButton</item>
        <item name="buttonBarButtonStyle">@style/Widget.Eggster.iOS6.DialogButton</item>
    </style>

    <style name="Widget.Eggster.iOS6.Button" parent="Widget.AppCompat.Button">
        <item name="android:background">@drawable/ios6_btn</item>
        <item name="android:textColor">#FFFFFFFF</item>
        <item name="android:textAllCaps">false</item>
        <item name="android:textSize">17sp</item>
        <item name="android:minHeight">44dp</item>
    </style>

    <style name="Widget.Eggster.iOS6.DialogButton" parent="Widget.AppCompat.Button">
        <item name="android:background">@drawable/ios6_btn</item>
        <item name="android:textColor">#FFFFFFFF</item>
        <item name="android:textAllCaps">false</item>
        <item name="android:textSize">17sp</item>
        <item name="android:minHeight">36dp</item>
        <item name="android:minWidth">72dp</item>
    </style>

    <style name="Widget.Eggster.iOS6.Switch" parent="Widget.AppCompat.CompoundButton.Switch">
        <item name="android:track">@drawable/ios6_switch_track</item>
        <item name="android:thumb">@drawable/ios6_switch_thumb</item>
    </style>
</resources>
''')
print("IOS6 DONE")
