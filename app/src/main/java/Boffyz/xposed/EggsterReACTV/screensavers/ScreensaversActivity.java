package Boffyz.xposed.EggsterReACTV.screensavers;

import android.content.DialogInterface;
import android.content.Intent;
import android.os.Bundle;
import android.view.View;
import android.widget.TextView;
import Boffyz.xposed.EggsterReACTV.ThemeManager;
import androidx.appcompat.app.AlertDialog;
import androidx.appcompat.app.AppCompatActivity;
import androidx.appcompat.widget.Toolbar;

import Boffyz.xposed.EggsterReACTV.Languages;
import Boffyz.xposed.EggsterReACTV.R;

/** The Screensavers page: a list of the screensavers; tap one to preview it and change its settings. */
public class ScreensaversActivity extends AppCompatActivity {

    // The Screensavers pages show the language chosen in About (see Languages)
    private android.content.res.Resources localizedResources;

    @Override
    public android.content.res.Resources getResources() {
        if (getBaseContext() == null) {
            return super.getResources(); // still starting up
        }
        if (localizedResources == null) {
            localizedResources = Boffyz.xposed.EggsterReACTV.Languages.localize(super.getResources(), this);
        }
        return localizedResources;
    }

    @Override
    protected void onCreate(Bundle savedInstanceState) {
        ThemeManager.apply(this);
        super.onCreate(savedInstanceState);
        setContentView(R.layout.activity_screensaver_hub);
        bindWin95Screensavers();

        final Toolbar toolbar = (Toolbar) findViewById(R.id.toolbar);
        setSupportActionBar(toolbar);
        if (getSupportActionBar() != null) {
            getSupportActionBar().setDisplayHomeAsUpEnabled(true);
            getSupportActionBar().setTitle(R.string.ss_title);
        }

        findViewById(R.id.hub_flying).setOnClickListener(new View.OnClickListener() {
            @Override
            public void onClick(View v) {
                startActivity(new Intent(ScreensaversActivity.this, FlyingSettingsActivity.class));
            }
        });
        findViewById(R.id.hub_maze).setOnClickListener(new View.OnClickListener() {
            @Override
            public void onClick(View v) {
                startActivity(new Intent(ScreensaversActivity.this, MazeSettingsActivity.class));
            }
        });
    }

    @Override
    public boolean onSupportNavigateUp() {
        finish();
        return true;
    }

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

}
