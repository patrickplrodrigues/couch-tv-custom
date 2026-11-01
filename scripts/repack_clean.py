import zipfile
import os
import shutil

orig_apk = 'build/orig.apk'
unsigned_apk = 'build/unsigned.apk'
web_src = 'tv-home/web'

# Map of replacements
replacements = {}
for root, dirs, files in os.walk(web_src):
    for f in files:
        full = os.path.join(root, f)
        rel = os.path.relpath(full, web_src).replace('\\', '/')
        arcname = 'assets/www/tv/' + rel
        with open(full, 'rb') as fp:
            replacements[arcname] = fp.read()

# Also config.js
if os.path.exists('config.json'):
    with open('config.json', 'r', encoding='utf-8') as cf:
        cfg = cf.read()
    replacements['assets/www/tv/config.js'] = ('window.COUCH_CONFIG = ' + cfg + ';\n').encode('utf-8')

with zipfile.ZipFile(orig_apk, 'r') as zin, zipfile.ZipFile(unsigned_apk, 'w') as zout:
    written = set()
    for item in zin.infolist():
        if item.filename in replacements:
            data = replacements[item.filename]
            zout.writestr(item, data)
            written.add(item.filename)
        else:
            data = zin.read(item.filename)
            zout.writestr(item, data)
            written.add(item.filename)
    
    # write any new files in replacements
    for arcname, data in replacements.items():
        if arcname not in written:
            zinfo = zipfile.ZipInfo(arcname)
            zinfo.compress_type = zipfile.ZIP_DEFLATED
            zout.writestr(zinfo, data)
            written.add(arcname)

print('Unsigned APK generated cleanly, size:', os.path.getsize(unsigned_apk))
