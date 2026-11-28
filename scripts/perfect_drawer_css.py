with open('tv-home/web/app.css', 'r', encoding='utf-8') as f:
    css = f.read()

target_start = '/* ================= 2026 Wide Panoramic All-Apps Drawer ================= */'
pos = css.find(target_start)
if pos >= 0:
    css = css[:pos]

refined_css = '''/* ================= 2026 Wide Panoramic All-Apps Drawer ================= */
.apps-head { display: none; }

.theme-night.expanded .home {
  position: fixed !important;
  inset: 0 !important;
  z-index: 40 !important;
  padding: 4.5rem 5.5rem 5rem 5.5rem !important;
  background: radial-gradient(circle at 50% 20%, rgba(14, 18, 28, 0.94) 0%, rgba(5, 7, 12, 0.97) 100%) !important;
  backdrop-filter: blur(3rem) !important;
  -webkit-backdrop-filter: blur(3rem) !important;
  display: flex !important;
  flex-direction: column !important;
  overflow-y: auto !important;
  scroll-behavior: smooth !important;
}

.theme-night.expanded .apps {
  width: 100% !important;
  max-width: 1680px !important;
  margin: 0 auto !important;
}

.theme-night.expanded .apps-head {
  display: block !important;
  width: 100% !important;
  margin: 0 0 2.25rem 0 !important;
  padding: 0 0.25rem !important;
}

.apps-title {
  font-size: 2.75rem !important;
  font-weight: 800 !important;
  color: #ffffff !important;
  letter-spacing: -0.035em !important;
  margin: 0 0 0.45rem 0 !important;
  text-shadow: 0 2px 12px rgba(0, 0, 0, 0.4) !important;
}

.apps-sub {
  font-size: 1.25rem !important;
  font-weight: 400 !important;
  color: rgba(255, 255, 255, 0.55) !important;
  margin: 0 !important;
}

.theme-night.expanded .grid {
  display: grid !important;
  grid-template-columns: repeat(5, 1fr) !important;
  grid-auto-rows: auto !important;
  column-gap: 1.75rem !important;
  row-gap: 1.75rem !important;
  width: 100% !important;
  padding-bottom: 7rem !important;
}

.theme-night.expanded .banner-card {
  width: 100% !important;
  height: auto !important;
  aspect-ratio: 16 / 9 !important;
  border-radius: 1.125rem !important;
  overflow: hidden !important;
  position: relative !important;
  background: rgba(255, 255, 255, 0.05) !important;
  border: 1.5px solid rgba(255, 255, 255, 0.09) !important;
  box-shadow: 0 0.5rem 1.5rem rgba(0, 0, 0, 0.35) !important;
  transition: transform 0.22s cubic-bezier(0.16, 1, 0.3, 1), box-shadow 0.22s cubic-bezier(0.16, 1, 0.3, 1), border-color 0.22s ease !important;
}

.theme-night.expanded .banner-card .face {
  width: 100% !important;
  height: 100% !important;
  border-radius: 1.125rem !important;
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
  border-radius: 1.125rem !important;
  display: block !important;
  filter: none !important;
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
  background: linear-gradient(145deg, rgba(255, 255, 255, 0.12), rgba(255, 255, 255, 0.04)) !important;
  display: flex !important;
  flex-direction: column !important;
  align-items: center !important;
  justify-content: center !important;
  gap: 0.85rem !important;
}

.theme-night.expanded .banner-card .banner-tool svg {
  width: 3rem !important;
  height: 3rem !important;
  fill: #ffffff !important;
}

.theme-night.expanded .banner-card .banner-tool span {
  font-size: 1.35rem !important;
  font-weight: 600 !important;
  color: #ffffff !important;
}

.theme-night.expanded .banner-card .fallback-icon {
  width: 4rem !important;
  height: 4rem !important;
  object-fit: contain !important;
}

.theme-night.expanded .banner-card .face.icon span {
  position: absolute !important;
  bottom: 1rem !important;
  left: 1rem !important;
  right: 1rem !important;
  text-align: center !important;
  font-size: 1.25rem !important;
  font-weight: 600 !important;
  color: #ffffff !important;
  text-shadow: 0 2px 6px rgba(0, 0, 0, 0.85) !important;
}

.theme-night.expanded .banner-card.focus {
  transform: scale(1.08) translateZ(0) !important;
  border-color: #ffffff !important;
  box-shadow: 0 0 0 0.25rem #ffffff, 0 1.5rem 3.5rem rgba(0, 0, 0, 0.85) !important;
  z-index: 30 !important;
}
'''

css = css + '\n' + refined_css
with open('tv-home/web/app.css', 'w', encoding='utf-8') as f:
    f.write(css)
print("app.css perfected for TV safe zones")
