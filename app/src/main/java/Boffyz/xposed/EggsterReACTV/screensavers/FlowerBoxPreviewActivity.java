package Boffyz.xposed.EggsterReACTV.screensavers;

import android.app.Activity;
import android.os.Bundle;

public class FlowerBoxPreviewActivity extends Activity {
    @Override protected void onCreate(Bundle b) {
        super.onCreate(b);
        setContentView(new FlowerBoxView(this));
    }
}
