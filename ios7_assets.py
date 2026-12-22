import os

RES = "app/src/main/res"

def write(rel, text):
    full = os.path.join(RES, rel)
    os.makedirs(os.path.dirname(full), exist_ok=True)
    open(full, "w", encoding="utf-8").write(text)
    print("wrote", full)

write("drawable/ios7_navbar.xml", '''<?xml version="1.0" encoding="utf-8"?>
<layer-list xmlns:android="http://schemas.android.com/apk/res/android">
    <item>
        <shape android:shape="rectangle">
            <solid android:color="#FFC7C7CC"/>
        </shape>
    </item>
    <item android:bottom="1dp">
        <shape android:shape="rectangle">
            <solid android:color="#FFF8F8F8"/>
        </shape>
    </item>
</layer-list>
''')

write("drawable/ios7_btn.xml", '''<?xml version="1.0" encoding="utf-8"?>
<selector xmlns:android="http://schemas.android.com/apk/res/android">
    <item android:state_pressed="true">
        <shape android:shape="rectangle">
            <solid android:color="#FFE0E0E0"/>
            <corners android:radius="8dp"/>
        </shape>
    </item>
    <item>
        <shape android:shape="rectangle">
            <solid android:color="#FF007AFF"/>
            <corners android:radius="8dp"/>
        </shape>
    </item>
</selector>
''')

write("drawable/ios7_switch_track.xml", '''<?xml version="1.0" encoding="utf-8"?>
<selector xmlns:android="http://schemas.android.com/apk/res/android">
    <item android:state_checked="true">
        <shape android:shape="rectangle">
            <size android:width="51dp" android:height="31dp"/>
            <corners android:radius="16dp"/>
            <solid android:color="#FF4CD964"/>
        </shape>
    </item>
    <item>
        <shape android:shape="rectangle">
            <size android:width="51dp" android:height="31dp"/>
            <corners android:radius="16dp"/>
            <solid android:color="#FFE5E5E5"/>
        </shape>
    </item>
</selector>
''')

write("drawable/ios7_switch_thumb.xml", '''<?xml version="1.0" encoding="utf-8"?>
<shape xmlns:android="http://schemas.android.com/apk/res/android" android:shape="oval">
    <size android:width="27dp" android:height="27dp"/>
    <solid android:color="#FFFFFFFF"/>
</shape>
''')

write("drawable/ios7_dialog_bg.xml", '''<?xml version="1.0" encoding="utf-8"?>
<shape xmlns:android="http://schemas.android.com/apk/res/android" android:shape="rectangle">
    <solid android:color="#FFFFFFFF"/>
    <corners android:radius="12dp"/>
    <padding android:left="2dp" android:right="2dp" android:top="2dp" android:bottom="2dp"/>
</shape>
''')

write("drawable/ios7_divider.xml", '''<?xml version="1.0" encoding="utf-8"?>
<shape xmlns:android="http://schemas.android.com/apk/res/android" android:shape="rectangle">
    <size android:height="0.5dp"/>
    <solid android:color="#FFC7C7CC"/>
</shape>
''')

write("drawable/ios7_row_selector.xml", '''<?xml version="1.0" encoding="utf-8"?>
<selector xmlns:android="http://schemas.android.com/apk/res/android">
    <item android:state_pressed="true">
        <shape android:shape="rectangle">
            <solid android:color="#FFD9D9D9"/>
        </shape>
    </item>
    <item>
        <shape android:shape="rectangle">
            <solid android:color="#FFFFFFFF"/>
        </shape>
    </item>
</selector>
''')

write("layout/item_easter_egg_ios7.xml", '''<?xml version="1.0" encoding="utf-8"?>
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

write("values/themes_ios7.xml", '''<?xml version="1.0" encoding="utf-8"?>
<resources>
    <style name="Theme.Eggster.iOS7" parent="Theme.AppCompat.Light.NoActionBar">
        <item name="android:windowBackground">#FFEFEFF4</item>
        <item name="colorPrimary">#FFF8F8F8</item>
        <item name="colorPrimaryDark">#FFC7C7CC</item>
        <item name="colorAccent">#FF007AFF</item>
        <item name="colorControlNormal">#FFC7C7CC</item>
        <item name="colorControlActivated">#FF4CD964</item>
        <item name="colorControlHighlight">#FFD9D9D9</item>
        <item name="android:textColorPrimary">#FF000000</item>
        <item name="android:textColorSecondary">#FF8E8E93</item>
        <item name="android:textColorHint">#FFC7C7CC</item>
        <item name="android:listDivider">@drawable/ios7_divider</item>
        <item name="android:alertDialogTheme">@style/Theme.Eggster.iOS7.Dialog</item>
        <item name="buttonStyle">@style/Widget.Eggster.iOS7.Button</item>
        <item name="switchStyle">@style/Widget.Eggster.iOS7.Switch</item>
        <item name="android:statusBarColor">#FFC7C7CC</item>
        <item name="android:navigationBarColor">#FFEFEFF4</item>
    </style>

    <style name="Theme.Eggster.iOS7.Dialog" parent="Theme.AppCompat.Dialog.Alert">
        <item name="android:windowBackground">@drawable/ios7_dialog_bg</item>
        <item name="colorAccent">#FF007AFF</item>
        <item name="colorControlNormal">#FFC7C7CC</item>
        <item name="colorControlActivated">#FF4CD964</item>
        <item name="android:textColorPrimary">#FF000000</item>
        <item name="android:textColorSecondary">#FF8E8E93</item>
        <item name="android:textColorAlertDialogListItem">#FF000000</item>
        <item name="buttonBarPositiveButtonStyle">@style/Widget.Eggster.iOS7.DialogButton</item>
        <item name="buttonBarNegativeButtonStyle">@style/Widget.Eggster.iOS7.DialogButton</item>
        <item name="buttonBarNeutralButtonStyle">@style/Widget.Eggster.iOS7.DialogButton</item>
        <item name="buttonBarButtonStyle">@style/Widget.Eggster.iOS7.DialogButton</item>
    </style>

    <style name="Widget.Eggster.iOS7.Button" parent="Widget.AppCompat.Button">
        <item name="android:background">@drawable/ios7_btn</item>
        <item name="android:textColor">#FFFFFFFF</item>
        <item name="android:textAllCaps">false</item>
        <item name="android:textSize">17sp</item>
        <item name="android:minHeight">44dp</item>
    </style>

    <style name="Widget.Eggster.iOS7.DialogButton" parent="Widget.AppCompat.Button.Borderless">
        <item name="android:textColor">#FF007AFF</item>
        <item name="android:textAllCaps">false</item>
        <item name="android:textSize">17sp</item>
        <item name="android:minHeight">36dp</item>
    </style>

    <style name="Widget.Eggster.iOS7.Switch" parent="Widget.AppCompat.CompoundButton.Switch">
        <item name="android:track">@drawable/ios7_switch_track</item>
        <item name="android:thumb">@drawable/ios7_switch_thumb</item>
    </style>
</resources>
''')
print("IOS7 DONE")
