import re

# 1. Update index.html
with open('tv-home/web/index.html', 'r', encoding='utf-8') as f:
    html = f.read()

head_html = '''    <div class="apps-head" id="apps-head">
      <h2 class="apps-title" id="apps-title">Aplicações</h2>
      <p class="apps-sub" id="apps-sub">Mantenha premido OK numa aplicação para a fixar no início</p>
    </div>
'''

if 'id="apps-head"' not in html:
    html = html.replace('<div class="hint" id="hint"', head_html + '    <div class="hint" id="hint"')
    with open('tv-home/web/index.html', 'w', encoding='utf-8') as f:
        f.write(html)
    print("index.html updated with apps-head")
else:
    print("index.html already has apps-head")

# 2. Update app.js
with open('tv-home/web/app.js', 'r', encoding='utf-8') as f:
    js = f.read()

# Add bannerTileHTML
banner_fn = '''
  function bannerTileHTML(it) {
    var face;
    if (it.kind === "screen") face = '<div class="face tool banner-tool">' + ICONS.screen + '<span>' + esc(it.name) + '</span></div>';
    else if (it.kind === "more") face = '<div class="face tool banner-tool">' + ICONS.more + '<span>' + esc(it.name) + '</span></div>';
    else if (it.kind === "gear") face = '<div class="face tool banner-tool">' + ICONS.gear + '<span>' + esc(it.name) + '</span></div>';
    else if (it.kind === "smart") face = '<div class="face tool banner-tool">' + window.smartHome.icon + '<span>' + esc(it.name) + '</span></div>';
    else if (it.package === "com.android.vending") {
      face = '<div class="face banner-face play-store-banner"><img src="' + esc(iconUrl(it.package)) + '" alt="" class="play-logo"><span>Google Play Store</span></div>';
    } else if (it.banner) {
      face = '<div class="face banner-face"><img src="' + esc(it.banner) + '" alt="' + esc(it.name) + '" decoding="async" onerror="this.onerror=null;this.src=\\'' + esc(iconUrl(it.package) || '') + '\\';this.className=\\'fallback-icon\\';"></div>';
    } else if (iconUrl(it.package)) {
      face = '<div class="face icon banner-face" style="background:' + esc(it.colour || "#181e28") + '"><img src="' + esc(iconUrl(it.package)) + '" alt="" class="fallback-icon"><span>' + esc(it.name) + '</span></div>';
    } else {
      face = '<div class="face word banner-face" style="background:' + esc(it.colour || "#181e28") + '">' + esc(it.name) + '</div>';
    }
    var cls = "tile app banner-card" + (lift && it.package === lift.pkg ? " lifted" : "");
    return '<div class="' + cls + '">' + face + dotHTML(it) + '</div>';
  }
'''

if 'function bannerTileHTML' not in js:
    js = js.replace('function dockHTML(it) {', banner_fn + '\n  function dockHTML(it) {')

# In appHTML(it):
old_app_html = '''  function appHTML(it) {
    if (NIGHT) return dockHTML(it);'''

new_app_html = '''  function appHTML(it) {
    if (NIGHT) {
      if (expanded) return bannerTileHTML(it);
      return dockHTML(it);
    }'''

js = js.replace(old_app_html, new_app_html)

# In renderGrid():
old_cols = '''    if (NIGHT) {
      // the dock is as wide as what is in it; More apps uses all twelve columns
      GRID_COLS = expanded ? 12 : Math.max(1, Math.min(12, gridItems.length));
      $("grid").style.gridTemplateColumns = "repeat(" + GRID_COLS + ", 7rem)";
    }'''

new_cols = '''    if (NIGHT) {
      if (expanded) {
        GRID_COLS = 5;
        $("grid").style.gridTemplateColumns = "repeat(5, 1fr)";
      } else {
        GRID_COLS = Math.max(1, Math.min(12, gridItems.length));
        $("grid").style.gridTemplateColumns = "repeat(" + GRID_COLS + ", 7rem)";
      }
    }'''

js = js.replace(old_cols, new_cols)

# In paintFocus(): auto scroll into view if expanded
old_focus_grid = '''      zone = "grid";
      g = Math.max(0, Math.min(g, gridEls.length - 1));
      if (gridEls[g]) gridEls[g].classList.add("focus");'''

new_focus_grid = '''      zone = "grid";
      g = Math.max(0, Math.min(g, gridEls.length - 1));
      if (gridEls[g]) {
        gridEls[g].classList.add("focus");
        if (expanded && gridEls[g].scrollIntoView) {
          gridEls[g].scrollIntoView({ block: "nearest", behavior: "smooth" });
        }
      }'''

js = js.replace(old_focus_grid, new_focus_grid)

# In window.tv: add openApps
old_tv = 'testExpand: function() { expanded = true; renderGrid(); paintFocus(); },'
new_tv = '''testExpand: function() { expanded = true; renderGrid(); paintFocus(); },
    openApps: function() { if (zone === "settings") closeSettings(); expanded = true; zone = "grid"; g = 0; renderGrid(); paintFocus(); },'''

js = js.replace(old_tv, new_tv)

# In keydown listener: add isAllApps
old_keydown = '''  document.addEventListener("keydown", function (e) {
    if (typingKey(e)) return;'''

new_keydown = '''  document.addEventListener("keydown", function (e) {
    if (typingKey(e)) return;
    if (e.key === "AllApps" || e.key === "Apps" || e.keyCode === 284 || e.keyCode === 187 || e.keyCode === 278 || e.key === "AppSwitch") {
      e.preventDefault();
      if (zone === "settings") closeSettings();
      expanded = true; zone = "grid"; g = 0; renderGrid(); paintFocus();
      return;
    }'''

js = js.replace(old_keydown, new_keydown)

with open('tv-home/web/app.js', 'w', encoding='utf-8') as f:
    f.write(js)
print("app.js updated with 5-column banner tiles and openApps")

# 3. Update app.css
with open('tv-home/web/app.css', 'r', encoding='utf-8') as f:
    css = f.read()

expanded_css = '''
/* ================= 2026 Wide Panoramic All-Apps Drawer ================= */
.apps-head { display: none; }
.theme-night.expanded .apps-head {
  display: block;
  width: 100%;
  max-width: 90vw;
  margin: 0 auto 1.5rem auto;
  padding: 0 0.5rem;
}
.apps-title {
  font-size: 2.35rem;
  font-weight: 700;
  color: #ffffff;
  letter-spacing: -0.02em;
  margin: 0 0 0.35rem 0;
}
.apps-sub {
  font-size: 1.125rem;
  font-weight: 400;
  color: rgba(255, 255, 255, 0.6);
  margin: 0;
}

.theme-night.expanded .home {
  position: fixed;
  inset: 0;
  z-index: 40;
  padding: 3rem 4rem 2rem 4rem;
  background: rgba(6, 8, 14, 0.88);
  backdrop-filter: blur(2.5rem);
  -webkit-backdrop-filter: blur(2.5rem);
  display: flex;
  flex-direction: column;
  overflow-y: auto;
}
.theme-night.expanded .apps {
  width: 100%;
  max-width: 90vw;
  margin: 0 auto;
}
.theme-night.expanded .grid {
  display: grid !important;
  grid-template-columns: repeat(5, 1fr) !important;
  column-gap: 1.5rem !important;
  row-gap: 1.625rem !important;
  width: 100% !important;
  padding-bottom: 5rem !important;
}
.theme-night.expanded .banner-card {
  width: 100% !important;
  height: auto !important;
  aspect-ratio: 16 / 9 !important;
  border-radius: 1.25rem !important;
  position: relative;
  transition: transform 0.2s cubic-bezier(0.16, 1, 0.3, 1), box-shadow 0.2s cubic-bezier(0.16, 1, 0.3, 1) !important;
}
.theme-night.expanded .banner-card .face {
  width: 100% !important;
  height: 100% !important;
  border-radius: 1.25rem !important;
  overflow: hidden !important;
  background: rgba(255, 255, 255, 0.08);
  border: 1px solid rgba(255, 255, 255, 0.12);
  box-shadow: 0 0.5rem 1.5rem rgba(0, 0, 0, 0.4);
  display: flex !important;
  align-items: center !important;
  justify-content: center !important;
}
.theme-night.expanded .banner-card .face img {
  width: 100% !important;
  height: 100% !important;
  object-fit: cover !important;
  border-radius: 1.25rem !important;
}
.theme-night.expanded .banner-card .face.play-store-banner {
  background: linear-gradient(135deg, #ffffff 0%, #f1f3f4 100%);
  display: flex !important;
  flex-direction: row !important;
  align-items: center !important;
  justify-content: center !important;
  gap: 0.875rem !important;
}
.theme-night.expanded .banner-card .face.play-store-banner img.play-logo {
  width: 3.5rem !important;
  height: 3.5rem !important;
  object-fit: contain !important;
}
.theme-night.expanded .banner-card .face.play-store-banner span {
  font-size: 1.35rem;
  font-weight: 700;
  color: #1f1f1f;
  letter-spacing: -0.01em;
}
.theme-night.expanded .banner-card .banner-tool {
  background: linear-gradient(145deg, rgba(255, 255, 255, 0.14), rgba(255, 255, 255, 0.05));
  display: flex !important;
  flex-direction: column !important;
  align-items: center !important;
  justify-content: center !important;
  gap: 0.75rem !important;
}
.theme-night.expanded .banner-card .banner-tool svg {
  width: 3rem;
  height: 3rem;
  fill: #ffffff;
}
.theme-night.expanded .banner-card .banner-tool span {
  font-size: 1.25rem;
  font-weight: 600;
  color: #ffffff;
}
.theme-night.expanded .banner-card .fallback-icon {
  width: 4rem !important;
  height: 4rem !important;
  object-fit: contain !important;
}
.theme-night.expanded .banner-card .face.icon span {
  position: absolute;
  bottom: 0.875rem;
  left: 1rem;
  right: 1rem;
  text-align: center;
  font-size: 1.15rem;
  font-weight: 600;
  color: #ffffff;
  text-shadow: 0 2px 4px rgba(0, 0, 0, 0.8);
}
.theme-night.expanded .banner-card.focus {
  transform: scale(1.08) translateZ(0) !important;
  z-index: 15 !important;
}
.theme-night.expanded .banner-card.focus .face {
  border-color: #ffffff !important;
  box-shadow: 0 0 0 0.25rem #ffffff, 0 1.25rem 3rem rgba(0, 0, 0, 0.8) !important;
}
'''

if '/* ================= 2026 Wide Panoramic All-Apps Drawer ================= */' not in css:
    css = css + '\n' + expanded_css
    with open('tv-home/web/app.css', 'w', encoding='utf-8') as f:
        f.write(css)
    print("app.css updated with drawer styling")
