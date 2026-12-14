import markdown, pathlib, re, json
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
SITE = 'https://tarunmehrda.github.io/shotwise/'
PLAY = 'https://play.google.com/store/apps/details?id=com.shotwise.app'
DESC = {
 '': 'Shotwise is a free Android photo coach and camera guide. It finds the best spot, zoom and light in the scene and shows you where to move, so you take better photos.',
 'guide': 'Ten simple rules for better phone photos: composition, light, background, lenses and steady hands. From Shotwise, the photo coach app.',
 'privacy': 'How Shotwise handles your data: camera frames stay on your phone; photos leave it only when you post to Community.',
 'terms': 'Terms of use for the Shotwise app and its Community.',
 'delete-account': 'How to delete your Shotwise Community account, posts and comments.',
}
APP_LD = {"@context":"https://schema.org","@type":"MobileApplication","name":"Shotwise: Photo & Camera Coach",
 "alternateName":["Shotwise","Shotwise AI Photo Coach"],"operatingSystem":"Android","applicationCategory":"PhotographyApplication",
 "description":DESC[''],"url":SITE,"downloadUrl":PLAY,"installUrl":PLAY,"image":SITE+"icon.png",
 "offers":{"@type":"Offer","price":"0","priceCurrency":"INR"},
 "publisher":{"@type":"Organization","name":"Meharda Labs","email":"tarunmehrda@gmail.com","url":SITE},
 "featureList":["Auto scan finds the best composition and guides you to it","Sets zoom, focus and brightness","0.5x ultra wide and macro lenses","22 colour looks with LUT colour grading","Portrait background blur","Scene ideas for light and background","Reference photo match","Voice photographer","Community with likes and comments","On-device, private camera guidance"]}
def faq_ld(src):
    qa = re.findall(r'^### (.+?)\n(.+?)(?=\n\n|\Z)', src, re.M | re.S)
    return {"@context":"https://schema.org","@type":"FAQPage","mainEntity":[{"@type":"Question","name":q.strip(),
      "acceptedAnswer":{"@type":"Answer","text":re.sub(r'\[([^\]]+)\]\([^)]+\)', r'\1', a.strip())}} for q, a in qa]}
def page(title, body_html, depth, slug='', ld=()):
    up = '../' * depth
    desc = DESC.get(slug, DESC[''])
    url = SITE + (slug + '/' if slug else '')
    full = title if slug == '' else f'{title} · Shotwise'
    lds = ''.join(f'<script type="application/ld+json">{json.dumps(x, ensure_ascii=False)}</script>' for x in ld)
    return f"""<!DOCTYPE html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>{full}</title><meta name="description" content="{desc}"><link rel="canonical" href="{url}">
<meta property="og:type" content="website"><meta property="og:title" content="{full}"><meta property="og:description" content="{desc}">
<meta property="og:url" content="{url}"><meta property="og:image" content="{SITE}icon.png"><meta name="twitter:card" content="summary">
<link rel="icon" href="{up}icon.png"><style>{CSS}</style>{lds}</head><body>
<header><div class="bar"><img src="{up}icon.png" alt=""><a href="{up}">Shotwise</a>
<nav><a href="{up}guide/">Photo tips</a><a href="{up}privacy/">Privacy</a><a href="{up}terms/">Terms</a><a href="{up}delete-account/">Delete account</a></nav></div></header>
<main>{body_html}</main><footer>Shotwise: Photo &amp; Camera Coach · Meharda Labs · <a href="mailto:tarunmehrda@gmail.com">tarunmehrda@gmail.com</a></footer></body></html>"""
def md(src): return markdown.markdown(src, extensions=['tables','md_in_html','attr_list'])
pages = {
 'privacy': ('Privacy Policy', pathlib.Path('privacy.md').read_text(encoding='utf-8')),
 'terms': ('Terms of Use', pathlib.Path('terms.md').read_text(encoding='utf-8')),
 'delete-account': ('Delete your account and data', pathlib.Path('delete-account.md').read_text(encoding='utf-8')),
 'guide': ('How to take better photos with your phone', pathlib.Path('guide.md').read_text(encoding='utf-8')),
}
for slug, (title, src) in pages.items():
    d = root / 'docs' / slug; d.mkdir(parents=True, exist_ok=True)
    (d / 'index.html').write_text(page(title, md(src), slug.count('/') + 1, slug), encoding='utf-8')
home = pathlib.Path('home.md').read_text(encoding='utf-8')
(root/'docs'/'index.html').write_text(page('Shotwise: AI photo coach and camera guide for Android', md(home), 0, '', (APP_LD, faq_ld(home))), encoding='utf-8')
(root/'docs'/'llms.txt').write_text(pathlib.Path('llms.txt').read_text(encoding='utf-8'), encoding='utf-8')
urls = [SITE] + [SITE + k + '/' for k in ('guide', 'privacy', 'terms', 'delete-account')]
(root/'docs'/'sitemap.xml').write_text('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n' + ''.join(f'<url><loc>{u}</loc></url>\n' for u in urls) + '</urlset>\n', encoding='utf-8')
(root/'docs'/'.nojekyll').write_text('')
print('built')
