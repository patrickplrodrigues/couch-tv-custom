with open('tv-home/web/app.js', 'r', encoding='utf-8') as f:
    js = f.read()

target1 = '''    if (e.key === "AllApps" || e.key === "Apps" || e.keyCode === 284 || e.keyCode === 187 || e.keyCode === 278 || e.key === "AppSwitch") {
      e.preventDefault();
      if (zone === "settings") closeSettings();
      expanded = true; zone = "grid"; g = 0; renderGrid(); paintFocus();
      return;
    }
    if (e.key === "AllApps" || e.key === "Apps" || e.keyCode === 284 || e.keyCode === 187 || e.keyCode === 278 || e.key === "AppSwitch") {
      e.preventDefault();
      if (zone === "settings") closeSettings();
      expanded = true; zone = "grid"; g = 0; renderGrid(); paintFocus();
      return;
    }   // typing a place or a name: the keys belong to the text box'''

replace1 = '''    if (e.key === "AllApps" || e.key === "Apps" || e.keyCode === 284 || e.keyCode === 187 || e.keyCode === 278 || e.key === "AppSwitch") {
      e.preventDefault();
      if (zone === "settings") closeSettings();
      expanded = true; zone = "grid"; g = 0; renderGrid(); paintFocus();
      return;
    }
    if (typingKey(e)) return;   // typing a place or a name: the keys belong to the text box'''

target2 = '''    openApps: function() { if (zone === "settings") closeSettings(); expanded = true; zone = "grid"; g = 0; renderGrid(); paintFocus(); },
    openApps: function() { if (zone === "settings") closeSettings(); expanded = true; zone = "grid"; g = 0; renderGrid(); paintFocus(); }'''

replace2 = '''    openApps: function() { if (zone === "settings") closeSettings(); expanded = true; zone = "grid"; g = 0; renderGrid(); paintFocus(); }'''

js = js.replace(target1, replace1).replace(target2, replace2)
with open('tv-home/web/app.js', 'w', encoding='utf-8') as f:
    f.write(js)
print("app.js cleaned up")
