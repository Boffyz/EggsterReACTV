package Boffyz.xposed.EggsterReACTV.screensavers;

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
    private static final int SPEED_MAX = 20;
    private static final int SHAPES_MIN = 1;
    private static final int SHAPES_MAX = 2;
    private static final int TRAIL_MIN = 5;
    private static final int TRAIL_MAX = 16;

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
        Boffyz.xposed.EggsterReACTV.ThemeManager.styleIosGroupedHeaders(getWindow().getDecorView());
        ThemeManager.killIosRipples(getWindow().getDecorView());
        getWindow().getDecorView().post(new Runnable() { @Override public void run() { ThemeManager.killIosRipples(getWindow().getDecorView()); } });
        findViewById(android.R.id.content).post(new Runnable() {
            @Override public void run() { ThemeManager.stripRipples(findViewById(android.R.id.content)); }
        });
        prefs = new MystifyPrefs(this);

        Toolbar toolbar = (Toolbar) findViewById(R.id.toolbar);
        setSupportActionBar(toolbar);
        ThemeManager.styleToolbar(toolbar);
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
