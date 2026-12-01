package areeb.xposed.eggster.ui.list;

import areeb.xposed.eggster.R;

public class Contact {
    public String url, description;
    public int resId;

    public Contact(String url, String description, int resId) {
        this.url = url;
        this.description = description;
        this.resId = resId;
    }

    public static Contact[] getContacts() {
        Contact[] contacts = {
                new Contact("https://github.com/Boffyz/EggsterReACTV",
                        "Source Code (this fork)", R.drawable.ic_git),          // this app's github source
                new Contact("https://boffy.neocities.org",
                        "my website :3", R.drawable.ic_website),              // my website :3
                new Contact("https://github.com/iamareebjamal/eggster_xposed",
                        "original project source", R.drawable.ic_git),                 // source code
                new Contact("https://xdaforums.com/t/xposed-eggster-3-replace-easter-eggs-on-your-android.3826805/",
                        "original thread", R.drawable.ic_xda),            // original xda thread
        };

        return contacts;
    }
}

