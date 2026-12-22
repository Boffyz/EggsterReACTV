import re

TM = "app/src/main/java/Boffyz/xposed/EggsterReACTV/ThemeManager.java"
EA = "app/src/main/java/Boffyz/xposed/EggsterReACTV/ui/list/EggAdapter.java"
MA = "app/src/main/java/Boffyz/xposed/EggsterReACTV/ui/MainActivity.java"
NOTICES = "app/src/main/res/raw/notices.xml"

# --- ThemeManager ---
s = open(TM, encoding="utf-8").read()

if "public static final String IOS6" not in s:
    s = s.replace(
        'public static final String CANDYCANE = "candycane";',
        'public static final String CANDYCANE = "candycane";\n    public static final String IOS6 = "ios6";\n    public static final String IOS7 = "ios7";'
    )
    print("TM: added constants")

if '"iOS 6 Skeuomorphic"' not in s:
    s = re.sub(
        r'"Candy Cane"(\s*\};)',
        '"Candy Cane",\n                "iOS 6 Skeuomorphic",\n                "iOS 7 Flat"\\1',
        s, count=1
    )
    print("TM: added labels")

if re.search(r'CANDYCANE\s*\n\s*\};', s) and "CANDYCANE,\n" not in s:
    s = re.sub(
        r'(CANDYCANE)(\s*\n\s*\};)',
        r'\1,\n                IOS6,\n                IOS7\2',
        s, count=1
    )
    print("TM: added ids")

if "IOS6.equals(id)" not in s:
    s = re.sub(
        r'(\} else if \(CANDYCANE\.equals\(id\)\) \{\s*\n\s*activity\.setTheme\(R\.style\.AppTheme_NoActionBar_Candycane\);\s*\n\s*\})',
        r'\1 else if (IOS6.equals(id)) {\n            activity.setTheme(R.style.Theme_Eggster_iOS6);\n        } else if (IOS7.equals(id)) {\n            activity.setTheme(R.style.Theme_Eggster_iOS7);\n        }',
        s, count=1
    )
    print("TM: added apply branches")

if "R.drawable.ios6_navbar" not in s:
    pat = re.compile(r'(toolbar\.setBackgroundResource\(R\.drawable\.candy_toolbar\);[\s\S]*?\})')
    def repl(m):
        return m.group(1) + ' else if (IOS6.equals(id)) {\n            toolbar.setBackgroundResource(R.drawable.ios6_navbar);\n            toolbar.setTitleTextColor(Color.WHITE);\n            toolbar.setElevation(2f);\n        } else if (IOS7.equals(id)) {\n            toolbar.setBackgroundResource(R.drawable.ios7_navbar);\n            toolbar.setTitleTextColor(Color.BLACK);\n            toolbar.setElevation(0f);\n            overflowTint = Color.BLACK;\n        }'
    s = pat.sub(repl, s, count=1)
    print("TM: added styleToolbar branches")

if "R.drawable.ios6_dialog_bg" not in s:
    pat2 = re.compile(r'(iconTint = Color\.WHITE;[\s\S]*?\n\s*\})')
    def repl2(m):
        return m.group(1) + ' else if (IOS6.equals(id)) {\n            if (scroll != null) scroll.setBackgroundResource(R.drawable.ios6_dialog_bg);\n            if (contacts != null) contacts.setBackgroundResource(R.drawable.ios6_dialog_bg);\n            if (langRow != null) { langRow.setBackgroundColor(0xFF3A6B9E); langRow.setTextColor(Color.WHITE); }\n            if (themeRow != null) { themeRow.setBackgroundColor(0xFF3A6B9E); themeRow.setTextColor(Color.WHITE); }\n            iconTint = 0xFF3A6B9E;\n        } else if (IOS7.equals(id)) {\n            if (scroll != null) scroll.setBackgroundResource(R.drawable.ios7_dialog_bg);\n            if (contacts != null) contacts.setBackgroundResource(R.drawable.ios7_dialog_bg);\n            if (langRow != null) { langRow.setBackgroundColor(0xFFFFFFFF); langRow.setTextColor(0xFF007AFF); }\n            if (themeRow != null) { themeRow.setBackgroundColor(0xFFFFFFFF); themeRow.setTextColor(0xFF007AFF); }\n            iconTint = 0xFF007AFF;\n        }'
    s = pat2.sub(repl2, s, count=1)
    print("TM: added styleAboutDialog branches")

open(TM, "w", encoding="utf-8").write(s)

# --- EggAdapter ---
s = open(EA, encoding="utf-8").read()

if "item_easter_egg_ios6" not in s:
    s = s.replace(
        'int layoutRes = R.layout.item_easter_egg;',
        'int layoutRes = R.layout.item_easter_egg;\n        if (ThemeManager.IOS6.equals(themeId)) {\n            layoutRes = R.layout.item_easter_egg_ios6;\n        } else if (ThemeManager.IOS7.equals(themeId)) {\n            layoutRes = R.layout.item_easter_egg_ios7;\n        }'
    )
    print("EA: added iOS layout selection")

if "R.drawable.ios6_row_selector" not in s:
    s = re.sub(
        r'\} else if \(ThemeManager\.GINGERBREAD\.equals\(themeId\)\) \{',
        r'} else if (ThemeManager.IOS6.equals(themeId)) {\n            convertView.setBackgroundResource(R.drawable.ios6_row_selector);\n            if (Build.VERSION.SDK_INT >= Build.VERSION_CODES.M) { convertView.setForeground(null); }\n        } else if (ThemeManager.IOS7.equals(themeId)) {\n            convertView.setBackgroundResource(R.drawable.ios7_row_selector);\n            if (Build.VERSION.SDK_INT >= Build.VERSION_CODES.M) { convertView.setForeground(null); }\n        } else if (ThemeManager.GINGERBREAD.equals(themeId)) {',
        s, count=1
    )
    print("EA: added iOS row selectors")

open(EA, "w", encoding="utf-8").write(s)

# --- MainActivity list background for iOS ---
s = open(MA, encoding="utf-8").read()
needle = "ArrayList<Egg> eggs = new ArrayList<>();"
if needle in s and "0xFFE8E8E8" not in s:
    add = '''if (ThemeManager.IOS6.equals(ThemeManager.getThemeId(this))) {
            eggList.setBackgroundColor(0xFFE8E8E8);
        } else if (ThemeManager.IOS7.equals(ThemeManager.getThemeId(this))) {
            eggList.setBackgroundColor(0xFFEFEFF4);
        }
        '''
    s = s.replace(needle, add + needle, 1)
    open(MA, "w", encoding="utf-8").write(s)
    print("MA: added iOS list backgrounds")

# --- notices ---
try:
    n = open(NOTICES, encoding="utf-8").read()
    if "iOS 6 Skeuomorphic" not in n:
        add_notice = '''    <notice>
        <name>iOS 6 / iOS 7 historical theme resources</name>
        <url>https://github.com/Boffyz/EggsterReACTV</url>
        <copyright>Eggster ReACTV project</copyright>
        <license>Apache License, Version 2.0 (same as the project)</license>
    </notice>
'''
        n = n.replace("</notices>", add_notice + "</notices>")
        open(NOTICES, "w", encoding="utf-8").write(n)
        print("notices: added iOS entry")
except FileNotFoundError:
    print("notices: missing, skipped")

print("WIRE DONE")
