import os

JAVA = "app/src/main/java/Boffyz/xposed/EggsterReACTV/screensavers"
RES = "app/src/main/res"
os.makedirs(JAVA, exist_ok=True)
os.makedirs(os.path.join(RES, "layout"), exist_ok=True)
os.makedirs(os.path.join(RES, "xml"), exist_ok=True)

def write_java(name, text):
    p = os.path.join(JAVA, name)
    open(p, "w", encoding="utf-8").write(text)
    print("wrote", p)

def write_res(rel, text):
    p = os.path.join(RES, rel)
    open(p, "w", encoding="utf-8").write(text)
    print("wrote", p)

write_java("MystifyDreamService.java", '''package Boffyz.xposed.EggsterReACTV.screensavers;

import android.service.dreams.DreamService;

public class MystifyDreamService extends DreamService {
    @Override
    public void onAttachedToWindow() {
        super.onAttachedToWindow();
        setInteractive(false);
        setFullscreen(true);
        setContentView(new MystifyView(this));
    }
}
''')

write_java("MystifyPreviewActivity.java", '''package Boffyz.xposed.EggsterReACTV.screensavers;

import android.app.Activity;
import android.os.Bundle;

public class MystifyPreviewActivity extends Activity {
    @Override
    protected void onCreate(Bundle savedInstanceState) {
        super.onCreate(savedInstanceState);
        setContentView(new MystifyView(this));
    }
}
''')

write_java("MystifySettingsActivity.java", '''package Boffyz.xposed.EggsterReACTV.screensavers;

import android.content.ActivityNotFoundException;
import android.content.Intent;
import android.os.Bundle;
import android.provider.Settings;
import android.view.View;
import android.widget.RadioGroup;
import android.widget.SeekBar;
import android.widget.TextView;
import android.widget.Toast;

import androidx.appcompat.app.AppCompatActivity;
import androidx.appcompat.widget.Toolbar;

import Boffyz.xposed.EggsterReACTV.R;
import Boffyz.xposed.EggsterReACTV.ThemeManager;

public class MystifySettingsActivity extends AppCompatActivity {
    private static final int SPEED_MIN = 1;
    private static final int SPEED_MAX = 30;
    private static final int SHAPES_MIN = 1;
    private static final int SHAPES_MAX = 4;
    private static final int TRAIL_MIN = 5;
    private static final int TRAIL_MAX = 40;

    private android.content.res.Resources localizedResources;

    @Override
    public android.content.res.Resources getResources() {
        if (getBaseContext() == null) return super.getResources();
        if (localizedResources == null) {
            localizedResources = Boffyz.xposed.EggsterReACTV.Languages.localize(super.getResources(), this);
        }
        return localizedResources;
    }

    private MystifyPrefs prefs;
    private MystifyView preview;

    private abstract static class SliderListener implements SeekBar.OnSeekBarChangeListener {
        abstract void onValue(int progress);
        @Override public void onProgressChanged(SeekBar seekBar, int progress, boolean fromUser) { onValue(progress); }
        @Override public void onStartTrackingTouch(SeekBar seekBar) {}
        @Override public void onStopTrackingTouch(SeekBar seekBar) {}
    }

    @Override
    protected void onCreate(Bundle savedInstanceState) {
        ThemeManager.apply(this);
        super.onCreate(savedInstanceState);
        setContentView(R.layout.activity_mystify);
        prefs = new MystifyPrefs(this);

        Toolbar toolbar = (Toolbar) findViewById(R.id.toolbar);
        setSupportActionBar(toolbar);
        if (getSupportActionBar() != null) {
            getSupportActionBar().setDisplayHomeAsUpEnabled(true);
            getSupportActionBar().setTitle(R.string.ss_mystify_name);
        }

        preview = (MystifyView) findViewById(R.id.preview);

        setupSliders();
        setupPalette();
        setupButtons();
    }

    @Override
    protected void onResume() {
        super.onResume();
        if (preview != null) preview.reload();
    }

    @Override
    public boolean onSupportNavigateUp() {
        finish();
        return true;
    }

    private void setupSliders() {
        final TextView speedLabel = (TextView) findViewById(R.id.speed_label);
        final SeekBar speedSeek = (SeekBar) findViewById(R.id.speed_seek);
        speedSeek.setMax(SPEED_MAX - SPEED_MIN);
        speedSeek.setProgress(prefs.getSpeed() - SPEED_MIN);
        speedLabel.setText(getString(R.string.ss_mystify_speed, prefs.getSpeed()));
        speedSeek.setOnSeekBarChangeListener(new SliderListener() {
            @Override void onValue(int progress) {
                int value = SPEED_MIN + progress;
                prefs.setSpeed(value);
                speedLabel.setText(getString(R.string.ss_mystify_speed, value));
                preview.reload();
            }
        });

        final TextView shapesLabel = (TextView) findViewById(R.id.shapes_label);
        final SeekBar shapesSeek = (SeekBar) findViewById(R.id.shapes_seek);
        shapesSeek.setMax(SHAPES_MAX - SHAPES_MIN);
        shapesSeek.setProgress(prefs.getShapes() - SHAPES_MIN);
        shapesLabel.setText(getString(R.string.ss_mystify_shapes, prefs.getShapes()));
        shapesSeek.setOnSeekBarChangeListener(new SliderListener() {
            @Override void onValue(int progress) {
                int value = SHAPES_MIN + progress;
                prefs.setShapes(value);
                shapesLabel.setText(getString(R.string.ss_mystify_shapes, value));
                preview.reload();
            }
        });

        final TextView trailLabel = (TextView) findViewById(R.id.trail_label);
        final SeekBar trailSeek = (SeekBar) findViewById(R.id.trail_seek);
        trailSeek.setMax(TRAIL_MAX - TRAIL_MIN);
        trailSeek.setProgress(prefs.getTrail() - TRAIL_MIN);
        trailLabel.setText(getString(R.string.ss_mystify_trail, prefs.getTrail()));
        trailSeek.setOnSeekBarChangeListener(new SliderListener() {
            @Override void onValue(int progress) {
                int value = TRAIL_MIN + progress;
                prefs.setTrail(value);
                trailLabel.setText(getString(R.string.ss_mystify_trail, value));
                preview.reload();
            }
        });
    }

    private void setupPalette() {
        final RadioGroup group = (RadioGroup) findViewById(R.id.palette_group);
        int p = prefs.getPalette();
        int id = R.id.palette_classic;
        if (p == 1) id = R.id.palette_terminal;
        else if (p == 2) id = R.id.palette_fire;
        else if (p == 3) id = R.id.palette_rainbow;
        group.check(id);
        group.setOnCheckedChangeListener(new RadioGroup.OnCheckedChangeListener() {
            @Override public void onCheckedChanged(RadioGroup radioGroup, int checkedId) {
                int val = 0;
                if (checkedId == R.id.palette_terminal) val = 1;
                else if (checkedId == R.id.palette_fire) val = 2;
                else if (checkedId == R.id.palette_rainbow) val = 3;
                prefs.setPalette(val);
                preview.reload();
            }
        });
    }

    private void setupButtons() {
        findViewById(R.id.preview_button).setOnClickListener(new View.OnClickListener() {
            @Override public void onClick(View v) {
                startActivity(new Intent(MystifySettingsActivity.this, MystifyPreviewActivity.class));
            }
        });
        findViewById(R.id.dream_button).setOnClickListener(new View.OnClickListener() {
            @Override public void onClick(View v) {
                try {
                    startActivity(new Intent(Settings.ACTION_DREAM_SETTINGS));
                } catch (ActivityNotFoundException e) {
                    Toast.makeText(MystifySettingsActivity.this, R.string.ss_dream_unavailable, Toast.LENGTH_SHORT).show();
                }
            }
        });
    }
}
''')

write_res("layout/activity_mystify.xml", '''<?xml version="1.0" encoding="utf-8"?>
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

    <ScrollView
        android:layout_width="match_parent"
        android:layout_height="0dp"
        android:layout_weight="1"
        android:fillViewport="true">

        <LinearLayout
            android:layout_width="match_parent"
            android:layout_height="wrap_content"
            android:orientation="vertical"
            android:padding="16dp">

            <Boffyz.xposed.EggsterReACTV.screensavers.MystifyView
                android:id="@+id/preview"
                android:layout_width="match_parent"
                android:layout_height="220dp"/>

            <TextView
                android:layout_width="match_parent"
                android:layout_height="wrap_content"
                android:layout_marginTop="16dp"
                android:text="@string/ss_mystify_name"
                android:textSize="18sp"
                android:textStyle="bold"/>

            <TextView
                android:layout_width="match_parent"
                android:layout_height="wrap_content"
                android:layout_marginTop="4dp"
                android:text="@string/ss_mystify_desc"
                android:textSize="14sp"/>

            <TextView
                android:layout_width="wrap_content"
                android:layout_height="wrap_content"
                android:layout_marginTop="20dp"
                android:text="@string/ss_settings_header"
                android:textColor="@color/colorAccent"
                android:textSize="15sp"
                android:textStyle="bold"/>

            <TextView
                android:id="@+id/speed_label"
                android:layout_width="match_parent"
                android:layout_height="wrap_content"
                android:layout_marginTop="8dp"
                android:textSize="14sp"/>

            <SeekBar
                android:id="@+id/speed_seek"
                android:layout_width="match_parent"
                android:layout_height="wrap_content"/>

            <TextView
                android:id="@+id/shapes_label"
                android:layout_width="match_parent"
                android:layout_height="wrap_content"
                android:layout_marginTop="8dp"
                android:textSize="14sp"/>

            <SeekBar
                android:id="@+id/shapes_seek"
                android:layout_width="match_parent"
                android:layout_height="wrap_content"/>

            <TextView
                android:id="@+id/trail_label"
                android:layout_width="match_parent"
                android:layout_height="wrap_content"
                android:layout_marginTop="8dp"
                android:textSize="14sp"/>

            <SeekBar
                android:id="@+id/trail_seek"
                android:layout_width="match_parent"
                android:layout_height="wrap_content"/>

            <TextView
                android:layout_width="wrap_content"
                android:layout_height="wrap_content"
                android:layout_marginTop="20dp"
                android:text="@string/ss_mystify_palette_header"
                android:textColor="@color/colorAccent"
                android:textSize="15sp"
                android:textStyle="bold"/>

            <RadioGroup
                android:id="@+id/palette_group"
                android:layout_width="match_parent"
                android:layout_height="wrap_content"
                android:orientation="vertical">

                <RadioButton
                    android:id="@+id/palette_classic"
                    android:layout_width="match_parent"
                    android:layout_height="wrap_content"
                    android:text="@string/ss_mystify_palette_classic"/>

                <RadioButton
                    android:id="@+id/palette_terminal"
                    android:layout_width="match_parent"
                    android:layout_height="wrap_content"
                    android:text="@string/ss_mystify_palette_terminal"/>

                <RadioButton
                    android:id="@+id/palette_fire"
                    android:layout_width="match_parent"
                    android:layout_height="wrap_content"
                    android:text="@string/ss_mystify_palette_fire"/>

                <RadioButton
                    android:id="@+id/palette_rainbow"
                    android:layout_width="match_parent"
                    android:layout_height="wrap_content"
                    android:text="@string/ss_mystify_palette_rainbow"/>
            </RadioGroup>

            <Button
                android:id="@+id/preview_button"
                android:layout_width="match_parent"
                android:layout_height="wrap_content"
                android:layout_marginTop="20dp"
                android:text="@string/ss_preview_button"/>

            <Button
                android:id="@+id/dream_button"
                android:layout_width="match_parent"
                android:layout_height="wrap_content"
                android:text="@string/ss_dream_button"/>

            <TextView
                android:layout_width="match_parent"
                android:layout_height="wrap_content"
                android:layout_marginTop="8dp"
                android:text="@string/ss_dream_hint"
                android:textSize="12sp"/>

            <TextView
                android:layout_width="match_parent"
                android:layout_height="wrap_content"
                android:layout_marginTop="24dp"
                android:layout_marginBottom="8dp"
                android:gravity="center"
                android:text="@string/ss_more_soon"
                android:textSize="13sp"/>
        </LinearLayout>
    </ScrollView>
</LinearLayout>
''')

dream_xml = os.path.join(RES, "xml/mystify_dream.xml")
if not os.path.exists(dream_xml):
    open(dream_xml, "w", encoding="utf-8").write(
        '<?xml version="1.0" encoding="utf-8"?>\n<dream xmlns:android="http://schemas.android.com/apk/res/android" />\n')
    print("wrote", dream_xml)

print("SETTINGS DONE")
