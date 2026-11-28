with open('tv-home/web/index.html', 'r', encoding='utf-8') as f:
    html = f.read()

html = html.replace('Aplicações', 'Apps')
html = html.replace('Mantenha premido OK numa aplicação para a fixar no início', 'Mantém premido OK para fixar ou remover')

with open('tv-home/web/index.html', 'w', encoding='utf-8') as f:
    f.write(html)

with open('tv-home/web/app.js', 'r', encoding='utf-8') as f:
    js = f.read()

t1 = '''    if (a.kind === "more") {
      expanded = true;
      g = 0;
      renderGrid();
      var homeEl = document.querySelector(".home");
      if (homeEl) homeEl.scrollTop = 0;
      paintFocus();
      return;
    }'''

r1 = '''    if (a.kind === "more") {
      expanded = true;
      g = 0;
      renderGrid();
      var homeEl = document.querySelector(".home");
      if (homeEl) homeEl.scrollTop = 0;
      window.scrollTo(0, 0);
      document.documentElement.scrollTop = 0;
      document.body.scrollTop = 0;
      paintFocus();
      return;
    }'''

if t1 in js:
    js = js.replace(t1, r1)
    with open('tv-home/web/app.js', 'w', encoding='utf-8') as f:
        f.write(js)
    print("Successfully updated app.js and index.html!")
else:
    print("Target t1 not found in app.js")
