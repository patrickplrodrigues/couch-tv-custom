import re

# 1. Update app.js
with open('tv-home/web/app.js', 'r', encoding='utf-8') as f:
    js = f.read()

# Replace bannerTileHTML
old_tile_fn = '''  function bannerTileHTML(it) {
    var face;
    if (it.kind === "screen") face = '<div class="face tool banner-tool">' + ICONS.screen + '<span>' + esc(it.name) + '</span></div>';
    else if (it.kind === "more") face = '<div class="face tool banner-tool">' + ICONS.more + '<span>' + esc(it.name) + '</span></div>';
    else if (it.kind === "gear") face = '<div class="face tool banner-tool">' + ICONS.gear + '<span>' + esc(it.name) + '</span></div>';
    else if (it.kind === "smart") face = '<div class="face tool banner-tool">' + window.smartHome.icon + '<span>' + esc(it.name) + '</span></div>';
    else if (it.package === "com.android.vending") {
      face = '<div class="face banner-face play-store-banner"><img src="' + esc(iconUrl(it.package)) + '" alt="" class="play-logo"><span>Google Play Store</span></div>';
    } else if (it.banner) {
      face = '<div class="face banner-face"><img src="' + esc(it.banner) + '" alt="' + esc(it.name) + '" decoding="async" onerror="this.onerror=null;this.src=\'' + esc(iconUrl(it.package) || '') + '\';this.className=\'fallback-icon\';"></div>';
    } else if (iconUrl(it.package)) {
      face = '<div class="face icon banner-face" style="background:' + esc(it.colour || "#181e28") + '"><img src="' + esc(iconUrl(it.package)) + '" alt="" class="fallback-icon"><span>' + esc(it.name) + '</span></div>';
    } else {
      face = '<div class="face word banner-face" style="background:' + esc(it.colour || "#181e28") + '">' + esc(it.name) + '</div>';
    }
    var cls = "tile app banner-card" + (lift && it.package === lift.pkg ? " lifted" : "");
    return '<div class="' + cls + '">' + face + dotHTML(it) + '</div>';
  }'''

new_tile_fn = '''  function bannerTileHTML(it) {
    var face;
    if (it.kind === "screen") face = '<div class="face tool banner-tool">' + ICONS.screen + '<span>' + esc(it.name) + '</span></div>';
    else if (it.kind === "more") face = '<div class="face tool banner-tool">' + ICONS.more + '<span>' + esc(it.name) + '</span></div>';
    else if (it.kind === "gear") face = '<div class="face tool banner-tool">' + ICONS.gear + '<span>' + esc(it.name) + '</span></div>';
    else if (it.kind === "smart") face = '<div class="face tool banner-tool">' + window.smartHome.icon + '<span>' + esc(it.name) + '</span></div>';
    else if (it.package === "com.android.vending") {
      face = '<div class="face banner-face play-store-banner"><img src="' + esc(iconUrl(it.package)) + '" alt="" class="play-logo"><span>Google Play Store</span></div>';
    } else if (it.banner) {
      face = '<div class="face banner-face"><img src="' + esc(it.banner) + '" alt="' + esc(it.name) + '" decoding="async" onerror="this.onerror=null;this.parentNode.innerHTML=\'<img src=\\\'' + esc(iconUrl(it.package) || '') + '\\\' class=\\\'banner-glass-icon\\\'><span>' + esc(it.name) + '</span>\';"></div>';
    } else if (iconUrl(it.package)) {
      face = '<div class="face banner-face banner-glass"><img src="' + esc(iconUrl(it.package)) + '" alt="" class="banner-glass-icon"><span class="banner-glass-title">' + esc(it.name) + '</span></div>';
    } else {
      face = '<div class="face banner-face banner-glass"><span class="banner-glass-title">' + esc(it.name) + '</span></div>';
    }
    var cls = "tile app banner-card" + (lift && it.package === lift.pkg ? " lifted" : "");
    return '<div class="' + cls + '">' + face + dotHTML(it) + '</div>';
  }'''

if old_tile_fn in js:
    js = js.replace(old_tile_fn, new_tile_fn)
    print("Replaced bannerTileHTML!")
else:
    print("old_tile_fn not found directly, trying normalized...")
    js = re.sub(r'function bannerTileHTML\(it\)\s*\{[\s\S]*?return \'<div class="\' \+ cls \+ \'">\' \+ face \+ dotHTML\(it\) \+ \'</div>\';\s*\}', new_tile_fn.strip(), js, count=1)
    print("Replaced bannerTileHTML via regex!")

with open('tv-home/web/app.js', 'w', encoding='utf-8') as f:
    f.write(js)

# 2. Update app.css
with open('tv-home/web/app.css', 'r', encoding='utf-8') as f:
    css = f.read()

# Replace from /* ================= 2026 Wide Panoramic All-Apps Drawer ================= */ to the end of that section
css_pattern = r'/\* ================= 2026 Wide Panoramic All-Apps Drawer ================= \*/[\s\S]*'

new_css = '''/* ================= 2026 Wide Panoramic All-Apps Drawer ================= */
.apps-head { display: none; }

.theme-night.expanded .home {
  position: fixed !important;
  inset: 0 !important;
  z-index: 40 !important;
  padding: 5.5rem 6.5rem 6rem 6.5rem !important;
  background: radial-gradient(circle at 50% 15%, rgba(14, 18, 28, 0.96) 0%, rgba(5, 7, 12, 0.98) 100%) !important;
  backdrop-filter: blur(3rem) !important;
  -webkit-backdrop-filter: blur(3rem) !important;
  display: block !important;
  overflow-y: auto !important;
  scroll-behavior: smooth !important;
  scroll-padding-top: 14rem !important;
}

.theme-night.expanded .apps {
  position: static !important;
  top: auto !important;
  bottom: auto !important;
  left: auto !important;
  right: auto !important;
  transform: none !important;
  width: 100% !important;
  max-width: 1680px !important;
  margin: 0 auto !important;
}

.theme-night.expanded .apps-head {
  display: block !important;
  width: 100% !important;
  margin: 0 0 2.5rem 0.25rem !important;
}

.apps-title {
  font-size: 3rem !important;
  font-weight: 700 !important;
  color: #ffffff !important;
  letter-spacing: -0.025em !important;
  margin: 0 0 0.4rem 0 !important;
  text-shadow: 0 2px 10px rgba(0, 0, 0, 0.5) !important;
}

.apps-sub {
  font-size: 1.15rem !important;
  font-weight: 400 !important;
  color: rgba(255, 255, 255, 0.5) !important;
  letter-spacing: 0.01em !important;
  margin: 0 !important;
}

.theme-night.expanded .grid {
  display: grid !important;
  grid-template-columns: repeat(5, 1fr) !important;
  grid-auto-rows: auto !important;
  column-gap: 2rem !important;
  row-gap: 2.25rem !important;
  width: 100% !important;
  padding-bottom: 8rem !important;
}

.theme-night.expanded .banner-card {
  width: 100% !important;
  height: auto !important;
  aspect-ratio: 16 / 9 !important;
  border-radius: 1.25rem !important;
  overflow: hidden !important;
  position: relative !important;
  background: rgba(255, 255, 255, 0.04) !important;
  border: 1px solid rgba(255, 255, 255, 0.08) !important;
  box-shadow: 0 0.5rem 1.5rem rgba(0, 0, 0, 0.35) !important;
  transition: transform 0.24s cubic-bezier(0.16, 1, 0.3, 1), box-shadow 0.24s cubic-bezier(0.16, 1, 0.3, 1), border-color 0.24s ease !important;
}

.theme-night.expanded .banner-card .face {
  width: 100% !important;
  height: 100% !important;
  border-radius: 1.25rem !important;
  overflow: hidden !important;
  display: flex !important;
  align-items: center !important;
  justify-content: center !important;
  background: transparent !important;
  border: none !important;
  box-shadow: none !important;
}

.theme-night.expanded .banner-card .face img {
  width: 100% !important;
  height: 100% !important;
  object-fit: cover !important;
  border-radius: 1.25rem !important;
  display: block !important;
  filter: none !important;
}

.theme-night.expanded .banner-glass {
  display: flex !important;
  flex-direction: column !important;
  align-items: center !important;
  justify-content: center !important;
  gap: 0.65rem !important;
  background: linear-gradient(145deg, rgba(255, 255, 255, 0.07) 0%, rgba(255, 255, 255, 0.02) 100%) !important;
  border: 1px solid rgba(255, 255, 255, 0.08) !important;
}

.theme-night.expanded .banner-glass-icon {
  width: 3.75rem !important;
  height: 3.75rem !important;
  object-fit: contain !important;
  border-radius: 0.85rem !important;
  filter: drop-shadow(0 4px 10px rgba(0, 0, 0, 0.4)) !important;
}

.theme-night.expanded .banner-glass-title {
  font-size: 1.15rem !important;
  font-weight: 600 !important;
  color: rgba(255, 255, 255, 0.95) !important;
  letter-spacing: -0.01em !important;
  max-width: 85% !important;
  white-space: nowrap !important;
  overflow: hidden !important;
  text-overflow: ellipsis !important;
}

.theme-night.expanded .banner-card .face.play-store-banner {
  background: linear-gradient(145deg, #181d29 0%, #0d1118 100%) !important;
  display: flex !important;
  flex-direction: row !important;
  align-items: center !important;
  justify-content: center !important;
  gap: 1.125rem !important;
  border: 1px solid rgba(255, 255, 255, 0.1) !important;
}

.theme-night.expanded .banner-card .face.play-store-banner img.play-logo {
  width: 3.25rem !important;
  height: 3.25rem !important;
  object-fit: contain !important;
}

.theme-night.expanded .banner-card .face.play-store-banner span {
  font-size: 1.35rem !important;
  font-weight: 700 !important;
  color: #ffffff !important;
  letter-spacing: -0.01em !important;
}

.theme-night.expanded .banner-card .banner-tool {
  background: linear-gradient(145deg, rgba(255, 255, 255, 0.1) 0%, rgba(255, 255, 255, 0.03) 100%) !important;
  display: flex !important;
  flex-direction: column !important;
  align-items: center !important;
  justify-content: center !important;
  gap: 0.75rem !important;
}

.theme-night.expanded .banner-card .banner-tool svg {
  width: 2.75rem !important;
  height: 2.75rem !important;
  fill: #ffffff !important;
}

.theme-night.expanded .banner-card .banner-tool span {
  font-size: 1.25rem !important;
  font-weight: 600 !important;
  color: #ffffff !important;
}

.theme-night.expanded .banner-card.focus {
  transform: scale(1.08) translateZ(0) !important;
  border-color: rgba(255, 255, 255, 0.95) !important;
  box-shadow: 0 0 0 3px #ffffff, 0 1rem 3rem rgba(0, 0, 0, 0.75) !important;
  z-index: 30 !important;
}
'''

css = re.sub(css_pattern, new_css, css)
with open('tv-home/web/app.css', 'w', encoding='utf-8') as f:
    f.write(css)

print("Finished updating app.css!")
