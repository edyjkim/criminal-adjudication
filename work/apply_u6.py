import sys,re
html_p, frag_p = sys.argv[1], sys.argv[2]
h=open(html_p,encoding='utf8').read()
frag=open(frag_p,encoding='utf8').read().rstrip()+'\n'
# 1. replace materials panel content
pat=re.compile(r'(<div class="panel" role="tabpanel" id="u6-m"[^>]*>\n)(.*?)(\n        </div>\n        <div class="panel" role="tabpanel" id="u6-s")',re.S)
h,n=pat.subn(lambda m:m.group(1)+frag.rstrip('\n')+m.group(3),h); assert n==1,n
# 2. ids on u6 dlines
s=h.index('id="u6-s"'); e=h.index('id="u7"')
seg=h[s:e]
for q,i in [("What makes a guilty plea valid?","u6-l-valid"),("How much pressure can the government put on a defendant to plead guilty?","u6-l-pressure"),("What happens when the government breaks a plea promise?","u6-l-promises"),("What must the defendant be told before pleading guilty?","u6-l-disclosure")]:
    old='<div class="dline">\n            <h3 class="dline-q">'+q
    assert seg.count(old)==1,q
    seg=seg.replace(old,'<div class="dline" id="'+i+'">\n            <h3 class="dline-q">'+q)
h=h[:s]+seg+h[e:]
# 3. CSS
css='''/* Materials list: compact inventory rows. */
.mnote { margin: 0; font-size: var(--s-xs); color: var(--muted); }
.mcount { font-family: var(--mono); font-size: var(--s-xs); font-weight: 400; color: var(--muted); margin-left: 0.4rem; }
.mlist { list-style: none; margin: 0; padding: 0; border-top: 1px solid var(--rule); }
.mitem { display: grid; gap: 0.3rem; padding: 0.8rem 0; border-bottom: 1px solid var(--rule); min-width: 0; }
.mitem-head { display: flex; flex-wrap: wrap; align-items: baseline; gap: 0.2rem 0.75rem; }
.mitem-title { font-weight: 600; }
.mitem-meta { font-family: var(--mono); font-size: var(--s-xs); color: var(--muted); }
.mitem p, .mitem > ul { margin: 0; font-size: var(--s-sm); max-width: 78ch; }
.mitem > ul, .mmore ul { padding-left: 1.1rem; display: grid; gap: 0.3rem; }
.mitem-missing { color: var(--muted); font-style: italic; }
.mitem-foot { display: flex; flex-wrap: wrap; gap: 0.2rem 1.25rem; font-family: var(--mono); font-size: var(--s-xs) !important; color: var(--muted); }
.mitem-foot a.goto { color: var(--fg); text-decoration: none; border-bottom: 1px solid var(--rule); }
.mitem-foot a.goto::after { content: " \\2192"; }
.mitem-foot a.goto:hover { border-bottom-color: var(--fg); }
.mmore summary { cursor: pointer; font-family: var(--mono); font-size: var(--s-xs); letter-spacing: 0.08em; text-transform: uppercase; color: var(--muted); }
.mmore summary:hover { color: var(--fg); }
.mmore summary:focus-visible { outline: 2px solid var(--fg); outline-offset: 2px; }
.mmore ul { margin: 0.5rem 0 0.2rem; font-size: var(--s-sm); max-width: 78ch; }
.mmore .iss, .mmore .cls { display: block; font-size: var(--s-xs); color: var(--muted); }
.mmore .cls { color: var(--fg); }
.dline:target .dline-q { text-decoration: underline; text-decoration-color: var(--accent); text-underline-offset: 4px; }

footer {'''
assert '/* Materials list' not in h
h=h.replace('\nfooter {','\n'+css,1)
# 4. JS: cross-tab links
js='''document.addEventListener('click', function (e) {
  var a = e.target.closest('a.goto');
  if (!a) return;
  var t = document.getElementById(a.getAttribute('href').slice(1));
  if (!t) return;
  var panel = t.closest('[role="tabpanel"]');
  if (panel && panel.hidden) document.querySelector('[aria-controls="' + panel.id + '"]').click();
});
</script>
</body>'''
h=h.replace('</script>\n</body>',js,1)
open(html_p,'w',encoding='utf8').write(h)
print('ok')
