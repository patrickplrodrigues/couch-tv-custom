with open('tv-home/web/app.js', 'r', encoding='utf-8') as f:
    content = f.read()

target = '''    home: function () {
      if (zone === "settings") closeSettings();
      else if (!expanded) {
        window.tv.openApps();
        return;
      }
      goHome();
      refresh();
    },'''

replacement = '''    home: function () {
      if (zone === "settings") closeSettings();
      goHome();
      refresh();
    },'''

# normalize line endings for replace
if target.replace('\r\n', '\n') in content.replace('\r\n', '\n'):
    content = content.replace(target.replace('\r\n', '\n'), replacement.replace('\r\n', '\n'))
    with open('tv-home/web/app.js', 'w', encoding='utf-8', newline='') as f:
        f.write(content)
    print('Successfully updated app.js!')
else:
    print('Target not found')
