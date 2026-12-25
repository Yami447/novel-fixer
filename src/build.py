"""Build static reader into docs/ from fixed/*.md.  Usage: .venv/bin/python src/build.py"""
import html, pathlib, re, shutil, tomllib

ROOT = pathlib.Path(__file__).resolve().parent.parent
cfg = tomllib.loads((ROOT / "novel.toml").read_text())
OUT = ROOT / "docs"
NOVEL = html.escape(cfg["title"])

CSS = """
:root{--bg:#fff;--fg:#222;--mut:#777;--ln:#ddd;--ac:#6a4fb3}
@media(prefers-color-scheme:dark){:root{--bg:#121212;--fg:#d6d6d6;--mut:#8a8a8a;--ln:#2a2a2a;--ac:#a58cf0}}
body{margin:0;background:var(--bg);color:var(--fg);font-family:'Nunito Sans',sans-serif;font-size:var(--fs,22px);line-height:1.7}
main{max-width:42rem;margin:0 auto;padding:1rem 1.1rem 4rem}
a{color:var(--ac);text-decoration:none}
#fs{position:fixed;right:.8rem;bottom:.8rem;display:flex;gap:.4rem;font:600 15px system-ui}
#fs button{background:var(--bg);color:var(--fg);border:1px solid var(--ln);border-radius:6px;padding:.45rem .8rem;cursor:pointer;opacity:.9}
nav{display:flex;justify-content:space-between;gap:.5rem;margin:1rem 0;font:15px system-ui}
nav a,nav span{padding:.5rem .9rem;border:1px solid var(--ln);border-radius:6px}
nav span{opacity:.3}
h1{font-size:1.35rem;line-height:1.3}
.sub{color:var(--mut);font:14px system-ui}
p{margin:0 0 1.1em}
hr{border:0;text-align:center;margin:1.6em 0;color:var(--mut)}hr:after{content:"* * *"}
ul{list-style:none;padding:0;font:16px system-ui}li{padding:.45rem 0;border-bottom:1px solid var(--ln)}
"""
JS = """(function(){var k='nf_fs',r=document.documentElement,f=+localStorage.getItem(k)||22;
function set(v){f=Math.max(14,Math.min(40,v));r.style.setProperty('--fs',f+'px');localStorage.setItem(k,f)}
set(f);window.fsz=function(d){set(f+d)}})();
document.addEventListener('keydown',e=>{
 if(e.key==='ArrowRight'){const a=document.querySelector('a[rel=next]');a&&a.click()}
 if(e.key==='ArrowLeft'){const a=document.querySelector('a[rel=prev]');a&&a.click()}});"""

def page(title, body):
    return f"""<!doctype html><html lang="en"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1"><meta name="robots" content="noindex">
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Nunito+Sans:wght@400;600;700&display=swap"><title>{html.escape(title)}</title><style>{CSS}</style></head><body><main>{body}</main><div id="fs"><button onclick="fsz(-2)" aria-label="Smaller text">A−</button><button onclick="fsz(2)" aria-label="Larger text">A+</button></div><script>{JS}</script></body></html>"""

def parse(path):
    lines = path.read_text().strip().split("\n\n")
    title = lines[0].lstrip("# ").strip()
    return title, [p.strip() for p in lines[1:] if p.strip()]

def main():
    files = sorted((ROOT / "fixed").glob("[0-9]*.md"))
    if OUT.exists(): shutil.rmtree(OUT)
    OUT.mkdir()
    (OUT / ".nojekyll").write_text("")
    chapters = [(int(f.stem), *parse(f)) for f in files]
    for i, (n, title, paras) in enumerate(chapters):
        body = "".join("<hr>" if re.fullmatch(r"[*\s]+", p) else f"<p>{html.escape(p)}</p>" for p in paras)
        prev = f'<a rel="prev" href="{chapters[i-1][0]}.html">← Prev</a>' if i else "<span>← Prev</span>"
        nxt = f'<a rel="next" href="{chapters[i+1][0]}.html">Next →</a>' if i < len(chapters)-1 else "<span>Next →</span>"
        nav = f'<nav>{prev}<a href="./">Index</a>{nxt}</nav>'
        (OUT / f"{n}.html").write_text(page(f"{title} – {cfg['title']}", f'<div class="sub"><a href="./">{NOVEL}</a></div><h1>{html.escape(title)}</h1>{nav}{body}{nav}'))
    items = "".join(f'<li><a href="{n}.html">{html.escape(t)}</a></li>' for n, t, _ in reversed(chapters))
    first = f'<p><a href="{chapters[0][0]}.html">Start reading →</a></p>' if chapters else ""
    (OUT / "index.html").write_text(page(cfg["title"], f"<h1>{NOVEL}</h1>{first}<ul>{items}</ul>"))
    print(f"built {len(chapters)} chapters -> {OUT}")

main()
