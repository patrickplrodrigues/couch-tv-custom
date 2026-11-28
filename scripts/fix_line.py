with open('tv-home/web/app.js', 'r', encoding='utf-8') as f:
    lines = f.readlines()

for i, line in enumerate(lines):
    if 'face = \'<div class="face banner-face"><img src="\'' in line and 'it.banner' in line:
        lines[i] = '      face = \'<div class="face banner-face"><img src="\' + esc(it.banner) + \'" alt="\' + esc(it.name) + \'" decoding="async" onerror="this.onerror=null;this.src=\\\'\' + esc(iconUrl(it.package) || \'\') + \'\\\';this.className=\\\'banner-glass-icon\\\';"></div>\';\n'
        print('Fixed line', i)

with open('tv-home/web/app.js', 'w', encoding='utf-8') as f:
    f.writelines(lines)
print("Saved!")
