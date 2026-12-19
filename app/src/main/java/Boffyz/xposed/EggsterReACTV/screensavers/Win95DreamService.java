package Boffyz.xposed.EggsterReACTV.screensavers;

import android.service.dreams.DreamService;

public class Win95DreamService extends DreamService {
    public static final String EXTRA_MODE = "win95_mode";
    public static final int MODE_MYSTIFY = 0;
    public static final int MODE_PIPES = 1;
    public static final int MODE_FLOWERBOX = 2;

    protected int getMode() { return MODE_MYSTIFY; }

    @Override
    public void onAttachedToWindow() {
        super.onAttachedToWindow();
        setFullscreen(true);
        setInteractive(false);
        setContentView(Win95Views.create(this, getMode()));
    }
}
