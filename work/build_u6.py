import sys, re, importlib.util
html_p, data_p = sys.argv[1], sys.argv[2]
spec = importlib.util.spec_from_file_location("d", data_p); d = importlib.util.module_from_spec(spec); spec.loader.exec_module(d)
assert all(len(b["f"]) == 12 for b in d.B.values()), [k for k,b in d.B.items() if len(b["f"])!=12]

GROUPS = [("courts","From the courts","Case"),("books","On the books","Rule or document"),
          ("commentary","Commentary","Commentary"),("lectures","Lectures","Lecture"),("problems","Problems and hypos","Problem set")]

def brief_html(k):
    b = d.B[k]
    rows = "\n".join(f'<div><dt>{n}</dt><dd>{v}</dd></div>' for n, v in zip(d.FIELDS, b["f"]))
    return f'<section class="dbrief"><h4>{b["name"]}</h4><p class="dbasis">{b["basis"]}</p><dl class="brief-list">\n{rows}\n</dl></section>'

def card(it, kind):
    if "briefs" in it:
        if it["briefs"]: det = "\n".join(brief_html(k) for k in it["briefs"])
        else: det = '<p class="dbasis">No brief. ' + it["missing"].replace("Not summarized. ","") + '</p>'
    else:
        det = it["html"].strip()
        if it["t"] == "Epstein non-prosecution agreement":
            det += '\n<h4>How it was litigated</h4>\n' + brief_html(d.EPSTEIN_EXTRA)
    body = f'<p>{it["s"]}</p>' if it.get("s") else f'<p class="mitem-missing">{it["missing"]}</p>'
    key, g, l = d.REFS.get(it["t"], (re.sub(r"[^a-z0-9]+", "-", re.sub(r"<[^>]+>", "", it["t"]).lower()).strip("-"), "", ""))
    return f'''                <li class="mitem" id="m-{key}" data-key="{key}" data-unit="u6" data-kind="{kind}" data-aliases="{g}" data-local="{l}">
                  <div class="mitem-head"><span class="mitem-title">{it["t"]}</span><span class="mitem-meta">{it["m"]}</span></div>
                  {body}
                  <div class="mitem-foot"><span class="mitem-src">{it["src"]}</span><span class="mitem-actions"><button type="button" class="open-detail">Details</button><a class="goto" href="#{it["line"]}">Synthesis</a></span></div>
                  <template class="mdetail">
{det}
                  </template>
                </li>'''

out = ['          <div class="materials">',
       '            <p class="mnote">Listed in packet order. <b>Details</b> opens a side drawer: a full 12-part brief for cases, and the full content for other items. <b>Synthesis</b> jumps to the related doctrinal line.</p>']
for key, label, kind in GROUPS:
    items = d.ITEMS[key]
    cnt = f'{len(items)} sets' if key == "problems" else str(len(items))
    out.append(f'            <div class="mgroup">\n              <h3 class="mlabel">{label} <span class="mcount">{cnt}</span></h3>\n              <ol class="mlist">')
    out += [card(it, kind) for it in items]
    out.append('              </ol>\n            </div>')
out.append('          </div>')
frag = "\n".join(out)

h = open(html_p, encoding="utf8").read()
pat = re.compile(r'(<div class="panel" role="tabpanel" id="u6-m"[^>]*>\n)(.*?)(\n        </div>\n        <div class="panel" role="tabpanel" id="u6-s")', re.S)
h, n = pat.subn(lambda m: m.group(1) + frag + m.group(3), h); assert n == 1

# CSS: replace old foot/mmore rules with drawer + actions
old_css = re.compile(r'\.mitem-foot \{.*?\.mmore \.cls \{[^}]*\}\n', re.S)
new_css = '''.mitem-foot { display: flex; flex-wrap: wrap; align-items: center; justify-content: space-between; gap: 0.4rem 1.25rem; font-family: var(--mono); font-size: var(--s-xs); color: var(--muted); margin-top: 0.15rem; }
.mitem-actions { display: flex; align-items: center; gap: 0.9rem; }
.open-detail { appearance: none; background: none; border: 1px solid var(--fg); border-radius: var(--radius); padding: 0.15rem 0.55rem; font: inherit; letter-spacing: 0.06em; text-transform: uppercase; color: var(--fg); cursor: pointer; }
.open-detail:hover { background: var(--fg); color: var(--bg); }
.open-detail:focus-visible, a.goto:focus-visible { outline: 2px solid var(--fg); outline-offset: 2px; }
a.goto { color: var(--fg); text-decoration: none; border-bottom: 1px solid var(--rule); letter-spacing: 0.06em; text-transform: uppercase; }
a.goto::after { content: " \\2192"; }
a.goto:hover { border-bottom-color: var(--fg); }
/* Drawer: right-side detail panel (native dialog, so Esc, focus and backdrop come built in). */
dialog.drawer { position: fixed; inset: 0 0 0 auto; margin: 0; width: min(640px, 100vw); max-width: 100vw; height: 100dvh; max-height: 100dvh; padding: 0; border: 0; border-left: 1px solid var(--rule); background: var(--bg); color: var(--fg); flex-direction: column; }
dialog.drawer[open] { display: flex; animation: drawer-in 0.18s ease-out; }
dialog.drawer::backdrop { background: rgba(29, 28, 26, 0.3); }
@keyframes drawer-in { from { transform: translateX(28px); opacity: 0; } to { transform: none; opacity: 1; } }
@media (prefers-reduced-motion: reduce) { dialog.drawer[open] { animation: none; } }
.drawer-head { display: flex; justify-content: space-between; align-items: start; gap: var(--s-md); padding: var(--s-lg) var(--s-xl) var(--s-md); border-bottom: 1px solid var(--rule); }
.drawer-head h3 { margin: 0.3rem 0 0.2rem; font-size: 1.3rem; line-height: 1.3; }
.drawer-meta { margin: 0; font-family: var(--mono); font-size: var(--s-xs); color: var(--muted); }
.drawer-close { flex: none; appearance: none; background: none; border: 1px solid var(--rule); border-radius: var(--radius); width: 2rem; height: 2rem; font-size: 1.1rem; line-height: 1; color: var(--fg); cursor: pointer; }
.drawer-close:hover { border-color: var(--fg); }
.drawer-close:focus-visible { outline: 2px solid var(--fg); outline-offset: 2px; }
.drawer-body { flex: 1; overflow-y: auto; padding: var(--s-lg) var(--s-xl) var(--s-xl); display: grid; gap: var(--s-xl); align-content: start; font-size: var(--s-sm); }
.drawer-body h4 { margin: 0 0 0.5rem; font-size: var(--s-md); }
.drawer-body ul { margin: 0; padding-left: 1.1rem; display: grid; gap: 0.4rem; }
.drawer-body p { margin: 0; }
.drawer-body .brief-list { margin: 0; gap: 0.85rem; }
.drawer-body .brief-list dt { font-family: var(--mono); font-size: var(--s-xs); font-weight: 500; letter-spacing: 0.06em; text-transform: uppercase; color: var(--muted); }
.dbasis { margin: 0 0 0.85rem !important; padding: 0.5rem 0.75rem; background: var(--panel); border-radius: var(--radius); font-size: var(--s-xs); color: var(--muted); }
.dbrief + .dbrief { border-top: 1px solid var(--rule); padding-top: var(--s-lg); }
.drawer-body .iss, .drawer-body .cls { display: block; margin-top: 0.2rem; font-size: var(--s-xs); color: var(--muted); }
.drawer-body .cls { color: var(--fg); border-left: 2px solid var(--accent); padding-left: 0.5rem; }
.drawer-foot { display: flex; justify-content: space-between; align-items: center; gap: var(--s-md); flex-wrap: wrap; padding: 0.75rem var(--s-xl); border-top: 1px solid var(--rule); font-family: var(--mono); font-size: var(--s-xs); color: var(--muted); }
'''
if 'dialog.drawer {' not in h:
    h, n = old_css.subn(lambda m: new_css, h); assert n == 1, n

drawer = '''<dialog class="drawer" id="drawer" aria-labelledby="drawer-title">
  <div class="drawer-head">
    <div><p class="eyebrow" id="drawer-kind"></p><h3 id="drawer-title"></h3><p class="drawer-meta" id="drawer-meta"></p></div>
    <button type="button" class="drawer-close" aria-label="Close details">&times;</button>
  </div>
  <div class="drawer-body" id="drawer-body"></div>
  <div class="drawer-foot"><span id="drawer-src"></span><a class="goto" id="drawer-goto" href="#">Synthesis</a></div>
</dialog>
<script>'''
if 'id="drawer"' not in h:
    h = h.replace('<script>', drawer, 1)
    js = '''(function () {
  var dlg = document.getElementById('drawer');
  function $(id) { return document.getElementById(id); }
  document.addEventListener('click', function (e) {
    var b = e.target.closest('.open-detail');
    if (!b) return;
    var li = b.closest('.mitem');
    $('drawer-kind').textContent = li.dataset.kind || '';
    $('drawer-title').innerHTML = li.querySelector('.mitem-title').innerHTML;
    $('drawer-meta').innerHTML = li.querySelector('.mitem-meta').innerHTML;
    $('drawer-src').innerHTML = li.querySelector('.mitem-src').innerHTML;
    $('drawer-goto').setAttribute('href', li.querySelector('a.goto').getAttribute('href'));
    var body = $('drawer-body');
    body.replaceChildren(li.querySelector('template.mdetail').content.cloneNode(true));
    body.scrollTop = 0;
    dlg.showModal();
  });
  dlg.querySelector('.drawer-close').addEventListener('click', function () { dlg.close(); });
  dlg.addEventListener('click', function (e) { if (e.target === dlg) dlg.close(); });
})();
document.addEventListener('click', function (e) {
  var a = e.target.closest('a.goto');
  if (!a) return;
  var t = document.getElementById(a.getAttribute('href').slice(1));
  if (!t) return;
  var dlg = a.closest('dialog');
  if (dlg) dlg.close();'''
    old = '''document.addEventListener('click', function (e) {
  var a = e.target.closest('a.goto');
  if (!a) return;
  var t = document.getElementById(a.getAttribute('href').slice(1));
  if (!t) return;'''
    assert h.count(old) == 1
    h = h.replace(old, js, 1)
open(html_p, "w", encoding="utf8").write(h)
print("ok", sum(len(v) for v in d.ITEMS.values()), "items;", len(d.B), "briefs")
