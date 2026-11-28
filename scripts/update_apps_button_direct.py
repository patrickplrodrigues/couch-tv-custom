with open('tv-home/web/app.js', 'r', encoding='utf-8') as f:
    js = f.read()

# 1. Update line 2108 to include keyCode 82 (Menu)
target_keys = 'if (e.key === "AllApps" || e.key === "Apps" || e.keyCode === 284 || e.keyCode === 187 || e.keyCode === 278 || e.key === "AppSwitch")'
replace_keys = 'if (e.key === "AllApps" || e.key === "Apps" || e.keyCode === 284 || e.keyCode === 187 || e.keyCode === 278 || e.keyCode === 82 || e.key === "Menu" || e.key === "AppSwitch")'

if target_keys in js:
    js = js.replace(target_keys, replace_keys)
    print("Updated key handlers!")
else:
    print("target_keys not found directly")

# 2. Update window.tv.home and openApps
target_tv = 'openApps: function() { if (zone === "settings") closeSettings(); expanded = true; zone = "grid"; g = 0; renderGrid(); paintFocus(); }, back: goHome, home: function () { if (zone === "settings") closeSettings(); else goHome(); refresh(); },'

replace_tv = '''openApps: function() {
      if (zone === "settings") closeSettings();
      expanded = true; zone = "grid"; g = 0; renderGrid();
      var homeEl = document.querySelector(".home");
      if (homeEl) homeEl.scrollTop = 0;
      window.scrollTo(0, 0);
      document.documentElement.scrollTop = 0;
      document.body.scrollTop = 0;
      paintFocus();
    },
    back: goHome,
    home: function () {
      if (zone === "settings") closeSettings();
      else if (!expanded) {
        window.tv.openApps();
        return;
      }
      goHome();
      refresh();
    },'''

if target_tv in js:
    js = js.replace(target_tv, replace_tv)
    print("Updated window.tv.home to open apps drawer when launched!")
else:
    print("target_tv not found directly, checking variations...")
    # fallback replace
    import re
    js = re.sub(r'home:\s*function\s*\(\)\s*\{\s*if\s*\(zone\s*===\s*"settings"\)\s*closeSettings\(\);\s*else\s*goHome\(\);\s*refresh\(\);\s*\},',
                '''home: function () {
      if (zone === "settings") closeSettings();
      else if (!expanded) {
        window.tv.openApps();
        return;
      }
      goHome();
      refresh();
    },''', js, count=1)
    print("Replaced home via regex!")

with open('tv-home/web/app.js', 'w', encoding='utf-8') as f:
    f.write(js)

print("Saved app.js!")
