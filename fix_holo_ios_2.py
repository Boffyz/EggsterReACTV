import os, re, sys

JAVA = "app/src/main/java/Boffyz/xposed/EggsterReACTV"
TM = os.path.join(JAVA, "ThemeManager.java")
MA = os.path.join(JAVA, "ui/MainActivity.java")

# ---- ThemeManager: add imports, fix iOS7 About boxes, add styleAboutRipple ----
s = open(TM, encoding="utf-8").read()

imports = [
    "import android.content.res.ColorStateList;",
    "import android.graphics.ColorDrawable;",
    "import android.graphics.drawable.RippleDrawable;",
    "import android.view.ViewGroup;",
]
for imp in imports:
    if imp not in s:
        s = s.replace("import android.view.View;", "import android.view.View;\n" + imp, 1)

# Replace iOS7 / iOS7Dark About branches
old_ios7 = '''} else if (IOS7.equals(id)) {
            if (scroll != null) scroll.setBackgroundResource(R.drawable.ios7_dialog_bg);
            if (contacts != null) contacts.setBackgroundResource(R.drawable.ios7_dialog_bg);
            if (langRow != null) { langRow.setBackgroundColor(0xFFFFFFFF); langRow.setTextColor(0xFF007AFF); }
            if (themeRow != null) { themeRow.setBackgroundColor(0xFFFFFFFF); themeRow.setTextColor(0xFF007AFF); }
            iconTint = 0xFF007AFF;
        } else if (IOS7_DARK.equals(id)) {
            if (scroll != null) scroll.setBackgroundResource(R.drawable.ios7_dark_dialog_bg);
            if (contacts != null) contacts.setBackgroundResource(R.drawable.ios7_dark_dialog_bg);
            if (langRow != null) { langRow.setBackgroundColor(0xFF1C1C1E); langRow.setTextColor(0xFF0A84FF); }
            if (themeRow != null) { themeRow.setBackgroundColor(0xFF1C1C1E); themeRow.setTextColor(0xFF0A84FF); }
            iconTint = 0xFF0A84FF;
        }'''

new_ios7 = '''} else if (IOS7.equals(id)) {
            root.setBackgroundResource(R.drawable.ios7_dialog_bg);
            if (scroll != null) scroll.setBackground(null);
            if (contacts != null) contacts.setBackground(null);
            if (langRow != null) { langRow.setBackgroundColor(0x00000000); langRow.setTextColor(0xFF007AFF); }
            if (themeRow != null) { themeRow.setBackgroundColor(0x00000000); themeRow.setTextColor(0xFF007AFF); }
            TextView aboutTv = (TextView) root.findViewById(R.id.aboutTv);
            if (aboutTv != null) aboutTv.setTextColor(0xFF000000);
            iconTint = 0xFF007AFF;
        } else if (IOS7_DARK.equals(id)) {
            root.setBackgroundResource(R.drawable.ios7_dark_dialog_bg);
            if (scroll != null) scroll.setBackground(null);
            if (contacts != null) contacts.setBackground(null);
            if (langRow != null) { langRow.setBackgroundColor(0x00000000); langRow.setTextColor(0xFF0A84FF); }
            if (themeRow != null) { themeRow.setBackgroundColor(0x00000000); themeRow.setTextColor(0xFF0A84FF); }
            TextView aboutTv = (TextView) root.findViewById(R.id.aboutTv);
            if (aboutTv != null) aboutTv.setTextColor(0xFFFFFFFF);
            iconTint = 0xFF0A84FF;
        }'''

if old_ios7 in s:
    s = s.replace(old_ios7, new_ios7, 1)
    print("ThemeManager: iOS7 About unified card fix")
else:
    print("WARN: iOS7 About branch pattern not found")

# Add styleAboutRipple helper before final closing brace
if "styleAboutRipple" not in s:
    helper = '''
    public static void styleAboutRipple(View root) {
        if (root == null) return;
        String id = getThemeId(root.getContext());
        if (!HOLO.equals(id)) return;
        int rippleColor = 0x4033B5E5;
        applyRipple(root.findViewById(R.id.imageView), rippleColor, false);
        applyRipple(root.findViewById(R.id.aboutTv), rippleColor, false);
        applyRipple(root.findViewById(R.id.languageRow), rippleColor, true);
        applyRipple(root.findViewById(R.id.themeRow), rippleColor, true);
        View contacts = root.findViewById(R.id.contactPanel);
        if (contacts instanceof ViewGroup) {
            ViewGroup g = (ViewGroup) contacts;
            for (int i = 0; i < g.getChildCount(); i++) applyRipple(g.getChildAt(i), rippleColor, false);
        }
    }

    private static void applyRipple(View v, int rippleColor, boolean keepBackground) {
        if (v == null) return;
        if (android.os.Build.VERSION.SDK_INT < 21) return;
        android.graphics.drawable.Drawable existing = keepBackground ? v.getBackground() : null;
        RippleDrawable rd = new RippleDrawable(
                ColorStateList.valueOf(rippleColor),
                existing,
                new ColorDrawable(0xFFFFFFFF));
        v.setBackground(rd);
    }
'''
    idx = s.rstrip().rfind("}")
    s = s[:idx] + helper + "\n" + s[idx:]
    print("ThemeManager: styleAboutRipple added")

if s.count("{") != s.count("}"):
    print("IMBALANCED ThemeManager", s.count("{"), s.count("}")); sys.exit(1)
open(TM, "w", encoding="utf-8").write(s)

# ---- MainActivity: call styleAboutRipple after styleAboutDialog ----
s = open(MA, encoding="utf-8").read()
needle = "ThemeManager.styleAboutDialog(root, MainActivity.this);"
if needle in s and "styleAboutRipple" not in s:
    s = s.replace(needle, needle + "\n        ThemeManager.styleAboutRipple(root);", 1)
    open(MA, "w", encoding="utf-8").write(s)
    print("MainActivity: styleAboutRipple called")
elif "styleAboutRipple" not in s:
    # try alternate call style
    s2 = re.sub(r'(ThemeManager\.styleAboutDialog\(root,\s*[^;]+\);)', r'\1\n        ThemeManager.styleAboutRipple(root);', s, count=1)
    if s2 != s:
        open(MA, "w", encoding="utf-8").write(s2)
        print("MainActivity: styleAboutRipple called (regex)")
    else:
        print("WARN: styleAboutDialog call not found")
else:
    print("MainActivity: styleAboutRipple already called")

if s.count("{") != s.count("}"):
    print("IMBALANCED MainActivity", s.count("{"), s.count("}")); sys.exit(1)
print("FIX2 DONE")
