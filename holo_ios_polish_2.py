import os, re, sys

JAVA = "app/src/main/java/Boffyz/xposed/EggsterReACTV"
RES = "app/src/main/res"

# ---------- 1. Activity hub layout: change foreground to background? Keep foreground but also let theme resolve; we use killIosRipples ----------
# Actually change foreground to background so iOS transparent attr truly removes it and Holo selector draws behind content.
hp = os.path.join(RES, "layout/activity_screensaver_hub.xml")
h = open(hp, encoding="utf-8").read()
if 'android:foreground="?attr/selectableItemBackground"' in h:
    h = h.replace('android:foreground="?attr/selectableItemBackground"',
                  'android:background="?attr/selectableItemBackground"')
    open(hp, "w", encoding="utf-8").write(h)
    print("hub layout: foreground -> background")

# ---------- 2. ThemeManager: add killIosRipples recursive helper ----------
tm = os.path.join(JAVA, "ThemeManager.java")
s = open(tm, encoding="utf-8").read()
if "killIosRipples" not in s:
    helper = '''
    public static void killIosRipples(View root) {
        if (root == null) return;
        String id = getThemeId(root.getContext());
        if (IOS6.equals(id) || IOS7.equals(id) || IOS7_DARK.equals(id)) {
            killRipplesRecursive(root);
        }
    }

    private static void killRipplesRecursive(View v) {
        if (v == null) return;
        if (android.os.Build.VERSION.SDK_INT >= 23) {
            v.setForeground(null);
        }
        android.graphics.drawable.Drawable bg = v.getBackground();
        if (bg instanceof android.graphics.drawable.RippleDrawable) {
            v.setBackground(null);
        }
        if (v instanceof android.view.ViewGroup) {
            android.view.ViewGroup g = (android.view.ViewGroup) v;
            for (int i = 0; i < g.getChildCount(); i++) {
                killRipplesRecursive(g.getChildAt(i));
            }
        }
    }
'''
    idx = s.rstrip().rfind("}")
    s = s[:idx] + helper + "\n" + s[idx:]
    if s.count("{") != s.count("}"):
        print("IMBALANCED ThemeManager"); sys.exit(1)
    open(tm, "w", encoding="utf-8").write(s)
    print("ThemeManager: added killIosRipples")
else:
    print("ThemeManager: killIosRipples already present")

# ---------- 3. Screensavers activities: call styleToolbar + killIosRipples ----------
screens = [
    "screensavers/ScreensaversActivity.java",
    "screensavers/FlyingSettingsActivity.java",
    "screensavers/MazeSettingsActivity.java",
    "screensavers/MystifySettingsActivity.java",
]

for rel in screens:
    p = os.path.join(JAVA, rel)
    if not os.path.exists(p):
        print("skip missing", rel); continue
    s = open(p, encoding="utf-8").read()
    if "ThemeManager.killIosRipples" not in s:
        # insert after setContentView(...)
        m = re.search(r'(setContentView\([^;]+\);)', s)
        if m:
            inject = "\n        ThemeManager.killIosRipples(getWindow().getDecorView());\n        getWindow().getDecorView().post(new Runnable() { @Override public void run() { ThemeManager.killIosRipples(getWindow().getDecorView()); } });"
            # if already has ThemeManager.apply(this), fine; ensure call uses full package or imported
            s = s[:m.end()] + inject + s[m.end():]
            # ensure import if not present and not in same package
            if "import Boffyz.xposed.EggsterReACTV.ThemeManager;" not in s and "package Boffyz.xposed.EggsterReACTV.screensavers;" in s:
                s = s.replace("package Boffyz.xposed.EggsterReACTV.screensavers;",
                              "package Boffyz.xposed.EggsterReACTV.screensavers;\n\nimport Boffyz.xposed.EggsterReACTV.ThemeManager;", 1)
            print("patched killIosRipples in", rel)
        else:
            print("WARN no setContentView in", rel)
    else:
        print("killIosRipples already in", rel)

    # ensure styleToolbar called after setSupportActionBar(toolbar)
    if "ThemeManager.styleToolbar(toolbar)" not in s and "setSupportActionBar(toolbar);" in s:
        s = s.replace("setSupportActionBar(toolbar);",
                      "setSupportActionBar(toolbar);\n        ThemeManager.styleToolbar(toolbar);", 1)
        print("patched styleToolbar in", rel)

    if s.count("{") != s.count("}"):
        print("IMBALANCED", rel); sys.exit(1)
    open(p, "w", encoding="utf-8").write(s)

# ---------- 4. MainActivity: killIosRipples on create ----------
ma = os.path.join(JAVA, "ui/MainActivity.java")
s = open(ma, encoding="utf-8").read()
if "ThemeManager.killIosRipples" not in s:
    # add after setContentView(R.layout.activity_main);
    needle = "setContentView(R.layout.activity_main);"
    if needle in s:
        s = s.replace(needle, needle + "\n        ThemeManager.killIosRipples(getWindow().getDecorView());\n        getWindow().getDecorView().post(new Runnable() { @Override public void run() { ThemeManager.killIosRipples(getWindow().getDecorView()); } });", 1)
        open(ma, "w", encoding="utf-8").write(s)
        print("MainActivity: added killIosRipples")
    else:
        print("WARN MainActivity setContentView not found")
else:
    print("MainActivity already has killIosRipples")

print("SCRIPT 2 DONE")
