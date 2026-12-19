package Boffyz.xposed.EggsterReACTV.screensavers;

import android.app.Activity;
import android.os.Bundle;

public class Win95PreviewActivity extends Activity {
    @Override
    protected void onCreate(Bundle savedInstanceState) {
        super.onCreate(savedInstanceState);
        int mode = getIntent() != null
                ? getIntent().getIntExtra(Win95DreamService.EXTRA_MODE, 0)
                : 0;
        setContentView(Win95Views.create(this, mode));
    }
}
