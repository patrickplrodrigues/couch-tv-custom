import re

# 1. Update app.js
with open('tv-home/web/app.js', 'r', encoding='utf-8') as f:
    js = f.read()

# Update nativeApps() to use a.hasBanner
old_native = '''  function nativeApps() {
    var list;
    try { list = JSON.parse(TV.apps()); } catch (e) { return null; }
    return list.map(function (a) {
      return { kind: "app", name: RENAME[a.package] ? t(RENAME[a.package]) : a.label, package: a.package,
        banner: TV.bannerUrl ? TV.bannerUrl(a.package) : "http://tvos.invalid/banner/" + a.package };   // the launcher makes one when the app has none
    });
  }'''

new_native = '''  function nativeApps() {
    var list;
    try { list = JSON.parse(TV.apps()); } catch (e) { return null; }
    return list.map(function (a) {
      var useBanner = a.hasBanner || a.package === "com.android.vending";
      return { kind: "app", name: RENAME[a.package] ? t(RENAME[a.package]) : a.label, package: a.package,
        hasBanner: a.hasBanner,
        banner: useBanner ? (TV.bannerUrl ? TV.bannerUrl(a.package) : "http://tvos.invalid/banner/" + a.package) : null };
    });
  }'''

if old_native in js:
    js = js.replace(old_native, new_native)
    print("Updated nativeApps() successfully!")
else:
    print("old_native not found, searching with regex...")
    pattern = r'function nativeApps\(\)\s*\{[\s\S]*?return list\.map\(function\s*\(a\)\s*\{[\s\S]*?banner:[\s\S]*?\}\);\s*\}'
    js = re.sub(pattern, new_native.strip(), js, count=1)
    print("Subbed nativeApps()!")

# Update bannerTileHTML to use banner-glass for fallback
old_tile = '''    else if (iconUrl(it.package)) {
      face = '<div class="face icon banner-face" style="background:' + esc(it.colour || "#181e28") + '"><img src="' + esc(iconUrl(it.package)) + '" alt="" class="fallback-icon"><span>' + esc(it.name) + '</span></div>';
    } else {
      face = '<div class="face word banner-face" style="background:' + esc(it.colour || "#181e28") + '">' + esc(it.name) + '</div>';
    }'''

new_tile = '''    else if (iconUrl(it.package)) {
      face = '<div class="face banner-face banner-glass"><img src="' + esc(iconUrl(it.package)) + '" alt="" class="banner-glass-icon"><span class="banner-glass-title">' + esc(it.name) + '</span></div>';
    } else {
      face = '<div class="face banner-face banner-glass"><span class="banner-glass-title">' + esc(it.name) + '</span></div>';
    }'''

if old_tile in js:
    js = js.replace(old_tile, new_tile)
    print("Updated bannerTileHTML() successfully!")
else:
    print("old_tile not found, searching...")

# Update scroll behavior to block: "center"
old_scroll = 'gridEls[g].scrollIntoView({ block: "nearest", behavior: "smooth" });'
new_scroll = 'gridEls[g].scrollIntoView({ block: "center", behavior: "smooth" });'
if old_scroll in js:
    js = js.replace(old_scroll, new_scroll)
    print("Updated scrollIntoView to center!")

with open('tv-home/web/app.js', 'w', encoding='utf-8') as f:
    f.write(js)

print("Finished updating app.js!")
