with open('tv-home/web/app.js', 'r', encoding='utf-8') as f:
    code = f.read()

target = 'document.addEventListener("keydown", function (e) {'
replacement = 'document.addEventListener("keydown", function (e) {\n    console.log("COUCH_KEY: keyCode=" + e.keyCode + " key=" + e.key);'

if target in code:
    code = code.replace(target, replacement, 1)
    with open('tv-home/web/app.js', 'w', encoding='utf-8', newline='') as f:
        f.write(code)
    print('Added COUCH_KEY log successfully!')
else:
    print('Target not found')
