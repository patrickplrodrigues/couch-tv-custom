import re

with open('tv-home/web/app.js', 'r', encoding='utf-8') as f:
    js = f.read()

# 1. Update iconUrl
target = 'function iconUrl(pkg) {\n    if (!pkg) return null;\n'
replacement = 'function iconUrl(pkg) {\n    if (!pkg) return null;\n    if (pkg === "com.android.vending") return "app-logos/com.android.vending.png";\n'
if target in js:
    js = js.replace(target, replacement, 1)
else:
    # try CRLF
    target_crlf = 'function iconUrl(pkg) {\r\n    if (!pkg) return null;\r\n'
    replacement_crlf = 'function iconUrl(pkg) {\r\n    if (!pkg) return null;\r\n    if (pkg === "com.android.vending") return "app-logos/com.android.vending.png";\r\n'
    js = js.replace(target_crlf, replacement_crlf, 1)

# 2. Remove idle logic
js = re.sub(r'  // 3 minutes OLED idle protection[\s\S]*?window\.addEventListener\("mousemove", resetIdle, \{ passive: true \}\);(\r?\n)?', '', js)
js = re.sub(r'\s*resetIdle\(\);', '', js)

with open('tv-home/web/app.js', 'w', encoding='utf-8') as f:
    f.write(js)

print("tv-home/web/app.js updated successfully")
