import markdown, pathlib, re
root = pathlib.Path('.')
CSS = """
:root{--ink:#0A0B08;--ink2:#55584E;--line:#E4E6DD;--v:#3D5A00;--bg:#FAFAF7}
*{box-sizing:border-box}body{margin:0;font:16px/1.65 system-ui,-apple-system,'Segoe UI',Roboto,sans-serif;color:var(--ink);background:var(--bg)}
header{background:#0A0B08;color:#fff}
.bar{max-width:820px;margin:0 auto;padding:22px 24px;display:flex;align-items:center;gap:14px}
.bar img{width:44px;height:44px;border-radius:12px}.bar a{color:#fff;text-decoration:none;font-weight:700;font-size:22px}
nav{margin-left:auto;display:flex;gap:18px}nav a{font-size:15px!important;font-weight:600!important;opacity:.9}
main{max-width:820px;margin:0 auto;padding:36px 24px 64px}
h1{font-size:36px;line-height:1.15;margin:0 0 8px}h2{font-size:22px;margin:36px 0 8px}
a{color:var(--v)}em{color:var(--ink2)}
table{border-collapse:collapse;width:100%;margin:12px 0;font-size:14.5px;background:#fff}
th,td{border:1px solid var(--line);padding:10px;text-align:left;vertical-align:top}th{background:#F1F3EA}
.card{background:#fff;border:1px solid var(--line);border-radius:16px;padding:20px 24px;margin:18px 0}
.card h2{margin-top:0}.card>*:first-child{margin-top:0}
.btn{display:inline-block;background:#D4FF3A;color:#0A0B08!important;text-decoration:none;padding:14px 26px;border-radius:14px;font-size:18px;margin:6px 0 10px}
code{font-size:12px;word-break:break-all}
footer{border-top:1px solid var(--line);color:var(--ink2);font-size:14px;text-align:center;padding:24px}
"""
def page(title, body_html, depth):
    up = '../' * depth
    return f"""<!DOCTYPE html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>{title} · Shotwise</title><link rel="icon" href="{up}icon.png"><style>{CSS}</style></head><body>
<header><div class="bar"><img src="{up}icon.png" alt=""><a href="{up}">Shotwise</a>
<nav><a href="{up}privacy/">Privacy</a><a href="{up}terms/">Terms</a><a href="{up}delete-account/">Delete account</a></nav></div></header>
<main>{body_html}</main><footer>Shotwise: AI Photo Coach · Meharda Labs · <a href="mailto:tarunmehrda@gmail.com">tarunmehrda@gmail.com</a></footer></body></html>"""
def md(src): return markdown.markdown(src, extensions=['tables','md_in_html','attr_list'])
pages = {
 'privacy': ('Privacy Policy', pathlib.Path('privacy.md').read_text(encoding='utf-8')),
 'terms': ('Terms of Use', pathlib.Path('terms.md').read_text(encoding='utf-8')),
 'delete-account': ('Delete your account and data', pathlib.Path('delete-account.md').read_text(encoding='utf-8')),
}
for slug, (title, src) in pages.items():
    d = root / 'docs' / slug; d.mkdir(parents=True, exist_ok=True)
    (d / 'index.html').write_text(page(title, md(src), slug.count('/') + 1), encoding='utf-8')
(root/'docs'/'index.html').write_text(page('AI photo coach', md(pathlib.Path('home.md').read_text(encoding='utf-8')), 0), encoding='utf-8')
(root/'docs'/'.nojekyll').write_text('')
print('built')
