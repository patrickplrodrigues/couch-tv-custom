import re

with open('tv-home/web/app.js', 'r', encoding='utf-8') as f:
    js = f.read()

# Replace renderHint so it never shows controls hints
old_render_hint = '''  function renderHint() {
    var el = $("hint");
    if (!el) return;
    if (hintFlash) {
      el.innerHTML = '<span class="tv-toast-msg">' + esc(hintFlash) + '</span>';
      el.classList.add("on", "is-toast");
      document.documentElement.classList.add("hinting");
      return;
    }
    el.classList.remove("is-toast");
    var hintItem = function (k, l) {
      return '<div class="tv-hint-item"><kbd class="tv-keycap">' + esc(k) + '</kbd><span>' + esc(l) + '</span></div>';
    };
    if (lift) {
      var items = [
        hintItem("◀ ▶", t("hint_act_move")),
        hintItem("▼", t("hint_act_send_more")),
        hintItem("OK", t("hint_act_drop"))
      ];
      el.innerHTML = items.join('<span class="tv-hint-sep">•</span>');
      el.classList.add("on");
      document.documentElement.classList.add("hinting");
    } else if (NIGHT && expanded) {
      var expItems = [
        hintItem(t("key_hold_ok"), t("hint_act_pin_home")),
        hintItem("⟵", t("hint_act_back"))
      ];
      el.innerHTML = expItems.join('<span class="tv-hint-sep">•</span>');
      el.classList.add("on");
      document.documentElement.classList.add("hinting");
    } else {
      el.innerHTML = "";
      el.classList.remove("on");
      document.documentElement.classList.remove("hinting");
    }
  }'''

new_render_hint = '''  function renderHint() {
    var el = $("hint");
    if (!el) return;
    if (hintFlash) {
      el.innerHTML = '<span class="tv-toast-msg">' + esc(hintFlash) + '</span>';
      el.classList.add("on", "is-toast");
      document.documentElement.classList.add("hinting");
      return;
    }
    el.innerHTML = "";
    el.classList.remove("on", "is-toast");
    document.documentElement.classList.remove("hinting");
  }'''

# Handle both LF and CRLF
js_lf = js.replace('\r\n', '\n')
old_lf = old_render_hint.replace('\r\n', '\n')
new_lf = new_render_hint.replace('\r\n', '\n')
assert old_lf in js_lf, 'old_render_hint not found'
js_lf = js_lf.replace(old_lf, new_lf)

with open('tv-home/web/app.js', 'w', encoding='utf-8') as f:
    f.write(js_lf)

print("renderHint simplified successfully")
