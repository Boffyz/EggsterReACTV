package areeb.xposed.eggster.screensavers;

import android.content.DialogInterface;
import android.content.Intent;
import android.os.Bundle;
import android.view.View;
import android.widget.TextView;

import androidx.appcompat.app.AlertDialog;
import androidx.appcompat.app.AppCompatActivity;
import androidx.appcompat.widget.Toolbar;

import areeb.xposed.eggster.Languages;
import areeb.xposed.eggster.R;

/** The Screensavers page: a list of the screensavers; tap one to preview it and change its settings. */
public class ScreensaversActivity extends AppCompatActivity {

    // The Screensavers pages use the language chosen in the picker (see Languages)
    @Override
    protected void attachBaseContext(android.content.Context newBase) {
        super.attachBaseContext(areeb.xposed.eggster.Languages.wrap(newBase));
    }

    @Override
    public void applyOverrideConfiguration(android.content.res.Configuration overrideConfiguration) {
        final android.content.Context base = getBaseContext();
        if (overrideConfiguration != null && base != null) {
            final int uiMode = overrideConfiguration.uiMode;
            overrideConfiguration.setTo(base.getResources().getConfiguration());
            overrideConfiguration.uiMode = uiMode;
        }
        super.applyOverrideConfiguration(overrideConfiguration);
    }

    @Override
    protected void onCreate(Bundle savedInstanceState) {
        super.onCreate(savedInstanceState);
        setContentView(R.layout.activity_screensaver_hub);

        final Toolbar toolbar = (Toolbar) findViewById(R.id.toolbar);
        setSupportActionBar(toolbar);
        if (getSupportActionBar() != null) {
            getSupportActionBar().setDisplayHomeAsUpEnabled(true);
            getSupportActionBar().setTitle(R.string.ss_title);
        }

        final TextView languageRow = (TextView) findViewById(R.id.hub_language);
        languageRow.setText(getString(R.string.lang_row, Languages.currentLabel(this)));
        languageRow.setOnClickListener(new View.OnClickListener() {
            @Override
            public void onClick(View v) {
                new AlertDialog.Builder(ScreensaversActivity.this)
                        .setTitle(R.string.lang_dialog_title)
                        .setSingleChoiceItems(Languages.labels(ScreensaversActivity.this),
                                Languages.currentIndex(ScreensaversActivity.this),
                                new DialogInterface.OnClickListener() {
                                    @Override
                                    public void onClick(DialogInterface picker, int which) {
                                        picker.dismiss();
                                        Languages.apply(ScreensaversActivity.this, which);
                                        recreate(); // shows the page in the new language
                                    }
                                })
                        .show();
            }
        });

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
}
