"""Renders blog/index.html, every post page and sitemap.xml from blog/posts.json.
Run from the repo root: python _build/render.py"""
import json, os, sys, re, html, datetime
HERE=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,HERE)
from titlecase import apply
SITE=os.path.dirname(HERE)+'/'
CFG=json.load(open(os.path.join(HERE,'config.json')))
DOMAIN=CFG['domain'].rstrip('/')
BROK=CFG['brokerage']; ADDR=CFG['address']
POSTS=json.load(open(SITE+'blog/posts.json'))
# newest first; on the same date, the post added later to posts.json comes first
POSTS=[p for i,p in sorted(enumerate(POSTS),key=lambda x:(x[1]['date'],x[0]),reverse=True)]
CSS='''
:root{--navy:#1B2A41;--navy-2:#22344E;--cream:#F5F1E8;--paper:#FBF9F4;--brass:#B08D57;--brass-ink:#7E6237;--charcoal:#3A3D42;--muted:#5F6167;--line:rgba(27,42,65,.12);--pill:999px;--r:18px}
*{box-sizing:border-box;margin:0;padding:0}
body{font-family:Manrope,system-ui,sans-serif;font-weight:400;font-size:17px;line-height:1.7;letter-spacing:-.01em;color:var(--charcoal);background:var(--cream);-webkit-font-smoothing:antialiased}
img{display:block;max-width:100%}
a{color:var(--navy)}
:focus-visible{outline:2px solid var(--brass);outline-offset:3px}
.wrap{max-width:1180px;margin:0 auto;padding:0 24px}
.top{position:sticky;top:0;z-index:50;background:rgba(245,241,232,.92);backdrop-filter:blur(12px);-webkit-backdrop-filter:blur(12px);border-bottom:1px solid var(--line)}
.top .wrap{height:78px;display:flex;align-items:center;justify-content:space-between;gap:20px}
.top img{height:42px;width:auto}
.top nav{display:flex;align-items:center;gap:26px;font-size:15px}
.top nav a{text-decoration:none}
.btn{display:inline-flex;align-items:center;justify-content:center;gap:8px;height:46px;padding:0 22px;border-radius:var(--pill);background:var(--navy);color:var(--cream)!important;text-decoration:none;font-size:15px;font-weight:500;border:1px solid var(--navy);white-space:nowrap}
.btn.line{background:transparent;color:var(--navy)!important}
.eyebrow{font-size:12px;font-weight:600;letter-spacing:.2em;text-transform:uppercase;color:var(--brass-ink)}
h1,h2,h3{font-weight:400;color:var(--navy);letter-spacing:-.03em;line-height:1.12}
h1{font-size:clamp(34px,5vw,58px);margin:14px 0 16px}
.meta{color:var(--muted);font-size:14px}
.post-hero{aspect-ratio:21/9;border-radius:var(--r);overflow:hidden;margin:36px 0 36px;background:var(--navy)}
.post-hero img{width:100%;height:100%;object-fit:cover;object-position:center 30%}
article.post{max-width:740px;margin:0 auto;padding:56px 0 40px}
article.post h2{font-size:clamp(24px,2.6vw,30px);margin:44px 0 14px}
article.post p{margin-bottom:16px}
article.post ul{margin:0 0 18px 22px}
article.post li{margin-bottom:8px}
.cta{background:var(--navy);color:var(--cream);border-radius:var(--r);padding:clamp(28px,4vw,44px);margin:40px 0;display:flex;justify-content:space-between;align-items:center;gap:24px;flex-wrap:wrap}
.cta h2{color:var(--cream);margin:0 0 6px!important;font-size:26px!important}
.cta p{color:rgba(245,241,232,.75);margin:0!important}
.cta .btn{background:var(--cream);color:var(--navy)!important;border-color:var(--cream)}
.note{font-size:13.5px;color:var(--muted);border-top:1px solid var(--line);padding-top:18px}
.grid{display:grid;grid-template-columns:repeat(3,1fr);gap:22px;padding-bottom:80px}
.card{background:var(--paper);border-radius:var(--r);overflow:hidden;text-decoration:none;color:inherit;display:flex;flex-direction:column;transition:transform .18s}
.card:hover{transform:translateY(-3px)}
.card .ci{aspect-ratio:16/10;background:var(--navy);position:relative;overflow:hidden}
.card .ci img{position:absolute;inset:0;width:100%;height:100%;object-fit:cover}
.card .cb{padding:24px}
.cmeta{display:flex;justify-content:space-between;align-items:center;gap:12px}
.cmeta time{font-size:13px;color:var(--muted)}
.card h2{font-size:22px;margin:10px 0 10px}
.card p{font-size:15px;color:var(--muted)}
.bhead{padding:64px 0 48px;max-width:720px}
.bhead p{color:var(--muted);font-size:18px}
.related{padding:0 0 80px}
.related h2{font-size:28px;margin-bottom:24px}
.foot{background:var(--navy);color:rgba(245,241,232,.7);font-size:13.5px;line-height:1.6}
.foot .wrap{padding-top:40px;padding-bottom:40px}
.foot a{color:rgba(245,241,232,.85)}
.foot nav{display:flex;gap:18px;flex-wrap:wrap;margin-top:14px}
.mbar{display:none}
.top .wrap > a{display:flex;align-items:center;min-height:44px}
.foot nav a{display:inline-block;padding:11px 0}
.top nav a:not(.btn){padding:12px 0}
@media (max-width:860px){.grid{grid-template-columns:1fr 1fr}.top nav .hide-m{display:none}}
@media (max-width:640px){
  .grid{grid-template-columns:1fr}.top nav a:not(.btn){display:none}.top .btn{height:42px;padding:0 16px;font-size:14px}
  .mbar{display:grid;grid-template-columns:auto 1fr;gap:8px;position:fixed;left:10px;right:10px;bottom:10px;z-index:60;padding:8px;background:rgba(251,249,244,.97);border:1px solid var(--line);border-radius:var(--pill);box-shadow:0 12px 30px -12px rgba(10,16,28,.45)}
  .mbar .btn{height:46px}
  body{padding-bottom:80px}
}
'''

def shell(title,desc,canon,body,schema,depth='../'):
    return f'''<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{html.escape(title)}</title>
<meta name="description" content="{html.escape(desc)}">
<link rel="canonical" href="{canon}">
<meta name="robots" content="index, follow, max-image-preview:large">
<meta name="theme-color" content="#1B2A41">
<meta property="og:type" content="article">
<meta property="og:locale" content="en_CA">
<meta property="og:title" content="{html.escape(title)}">
<meta property="og:description" content="{html.escape(desc)}">
<meta property="og:url" content="{canon}">
<meta property="og:image" content="{DOMAIN}/assets/og-image.jpg?v=20261214b">
<meta name="twitter:card" content="summary_large_image">
<link rel="icon" type="image/png" sizes="48x48" href="{depth}assets/favicon-48.png?v=20261214b">
<link rel="apple-touch-icon" href="{depth}assets/apple-touch-icon.png?v=20261214b">
<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Manrope:wght@400;500;600&display=swap" media="print" onload="this.media='all'">
<style>{CSS}</style>
<script type="application/ld+json">{json.dumps(schema,ensure_ascii=False)}</script>
</head>
<body>
<svg width="0" height="0" style="position:absolute" aria-hidden="true"><defs><symbol id="i-phone" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.5"><path d="M22 16.9v3a2 2 0 0 1-2.2 2 19.8 19.8 0 0 1-8.6-3.1 19.5 19.5 0 0 1-6-6A19.8 19.8 0 0 1 2.1 4.2 2 2 0 0 1 4.1 2h3a2 2 0 0 1 2 1.7c.1 1 .4 1.9.7 2.8a2 2 0 0 1-.5 2.1L8 9.9a16 16 0 0 0 6 6l1.3-1.3a2 2 0 0 1 2.1-.4c.9.3 1.8.6 2.8.7a2 2 0 0 1 1.7 2z"/></symbol></defs></svg>
<header class="top"><div class="wrap">
  <a href="{depth}index.html" aria-label="Rob Vettese — home"><img src="{depth}assets/logo-horizontal-navy.png?v=20261214b" alt="Rob Vettese" width="1669" height="450"></a>
  <nav aria-label="Main"><a href="{depth}recip.html" class="hide-m">Properties</a><a href="{depth}buying.html" class="hide-m">Buy</a><a href="{depth}selling.html" class="hide-m">Sell</a><a href="{depth}investing.html" class="hide-m">Invest</a><a href="{depth}about.html" class="hide-m">About</a><a href="{depth}blog/">Blog</a><a href="{depth}contact.html" class="btn">Book a Consultation</a></nav>
</div></header>
<main>
{body}
</main>
<nav class="mbar" aria-label="Quick contact"><a class="btn line" href="tel:+14165400175"><svg width="16" height="16"><use href="#i-phone"/></svg>Call</a><a class="btn" href="{depth}contact.html">Book a Consultation</a></nav>
<footer class="foot"><div class="wrap">
  <p>© 2026 Rob Vettese, Real Estate Agent, {BROK}, {ADDR}. Each office independently owned and operated. Not intended to solicit buyers or sellers currently under contract.</p>
  <p>The trademarks REALTOR®, REALTORS® and the REALTOR® logo are controlled by The Canadian Real Estate Association (CREA) and identify real estate professionals who are members of CREA. The trademarks MLS®, Multiple Listing Service® and the associated logos are owned by CREA.</p>
  <nav aria-label="Legal"><a href="{depth}index.html">Home</a><a href="{depth}about.html">About</a><a href="{depth}contact.html">Contact</a><a href="{depth}blog/">Blog</a><a href="{depth}privacy.html">Privacy Policy</a><a href="{depth}terms.html">Terms of Use</a><a href="{depth}accessibility.html">Accessibility</a></nav>
</div></footer>
</body>
</html>
'''

def fmt_date(d):
    dt=datetime.date.fromisoformat(d); return dt.strftime('%B ')+str(dt.day)+dt.strftime(', %Y')
def words(b): return len(re.sub('<[^>]+>',' ',b).split())

author={"@type":"Person","name":"Rob Vettese","jobTitle":"Real Estate Agent","worksFor":{"@type":"RealEstateAgent","name":BROK}}
def card(p,depth=''):
    return f'''<a class="card" href="{depth}{p['slug']}.html"><div class="ci"><img src="../assets/photos/{p['img']}" alt="{p['imgalt']}" loading="lazy" decoding="async"></div><div class="cb"><div class="cmeta"><span class="eyebrow">{p['cat']}</span><time datetime="{p['date']}">{fmt_date(p['date'])}</time></div><h2>{p['title']}</h2><p>{p['desc']}</p></div></a>'''

for p in POSTS:
    canon=f"{DOMAIN}/blog/{p['slug']}.html"
    mins=max(3,round(words(p['body'])/220))
    rel=[q for q in POSTS if q is not p][:3]
    body=f'''<div class="wrap">
<article class="post">
  <span class="eyebrow">{p['cat']}</span>
  <h1>{p['title']}</h1>
  <p class="meta">By Rob Vettese · <time datetime="{p['date']}">{fmt_date(p['date'])}</time> · {mins} min read</p>
  <div class="post-hero"><img src="../assets/photos/{p['img']}" alt="{p['imgalt']}" fetchpriority="high"></div>
  {p['body']}
  <div class="cta"><div><h2>Have Questions? Let's Talk.</h2><p>Call, text or send me a message. I'll get back to you personally.</p></div><a class="btn" href="../contact.html">Book a Consultation</a></div>
  <p class="note">This article is general information, not legal, tax, financial or mortgage advice. Programs and rules change, so confirm current details with the official source or a qualified professional. Rob Vettese, Real Estate Agent, {BROK}.</p>
</article>
</div>
<section class="related"><div class="wrap"><h2>More From the Blog</h2><div class="grid" style="padding-bottom:0">{''.join(card(q) for q in rel)}</div></div></section>'''
    schema={"@context":"https://schema.org","@type":"BlogPosting","headline":p['title'],"description":p['desc'],"datePublished":p['date'],"dateModified":p['date'],"author":author,"publisher":{"@type":"RealEstateAgent","name":"Rob Vettese, "+BROK},"image":f"{DOMAIN}/assets/photos/{p['img']}","mainEntityOfPage":canon,"inLanguage":"en-CA"}
    out=shell(f"{p['title']} | Rob Vettese Real Estate Blog",p['desc'],canon,body,schema)
    open(f"{SITE}blog/{p['slug']}.html",'w').write(apply(out))

idx_body=f'''<div class="wrap">
<div class="bhead"><span class="eyebrow">Blog</span><h1>Real Estate Insights and Advice</h1><p>Practical guides for buying, selling and investing in Niagara, Hamilton, Burlington and the GTA.</p></div>
<div class="grid">{''.join(card(p) for p in POSTS)}</div>
</div>'''
schema={"@context":"https://schema.org","@type":"Blog","name":"Rob Vettese Real Estate Blog","url":f"{DOMAIN}/blog/","author":author,"blogPost":[{"@type":"BlogPosting","headline":p['title'],"url":f"{DOMAIN}/blog/{p['slug']}.html","datePublished":p['date']} for p in POSTS]}
open(SITE+'blog/index.html','w').write(apply(shell("Real Estate Blog | Rob Vettese, Niagara, Hamilton, Burlington & GTA","Guides and advice on buying, selling and investing in real estate in Niagara, Hamilton, Burlington and the GTA, from Rob Vettese, RE/MAX Niagara Realty Ltd., Brokerage.",f"{DOMAIN}/blog/",idx_body,schema)))

latest=POSTS[0]['date'] if POSTS else datetime.date.today().isoformat()
urls=[('',"1.0",latest),('blog/',"0.8",latest)]+[(f"blog/{p['slug']}.html","0.7",p['date']) for p in POSTS]+[(u,"0.8",datetime.date.today().isoformat()) for u in (json.load(open(SITE+'_build/pages.json')) if os.path.exists(SITE+'_build/pages.json') else [])]+[('privacy.html',"0.3","2026-11-26"),('terms.html',"0.3","2026-11-26"),('accessibility.html',"0.3","2026-11-26")]
sm='<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'+''.join(f'  <url><loc>{DOMAIN}/{u}</loc><lastmod>{lm}</lastmod><priority>{pr}</priority></url>\n' for u,pr,lm in urls)+'</urlset>\n'
open(SITE+'sitemap.xml','w').write(sm)

# Homepage "Latest From the Blog": newest three posts between the markers in index.html
def hp_card(p):
    return f'''<a class="hp-post" href="blog/{p['slug']}.html"><div class="ci"><img src="assets/photos/{p['img']}" alt="{html.escape(p['imgalt'])}" loading="lazy" decoding="async"></div><div class="cb"><div class="cmeta"><span class="eyebrow">{p['cat']}</span><time datetime="{p['date']}">{fmt_date(p['date'])}</time></div><h3>{p['title']}</h3><p>{p['desc']}</p></div></a>'''
idx_path=SITE+'index.html'
home=open(idx_path).read()
block='<!-- LATEST-POSTS:START -->\n    <div class="hp-posts">'+''.join(hp_card(p) for p in POSTS[:3])+'</div>\n<!-- LATEST-POSTS:END -->'
new=re.sub(r'<!-- LATEST-POSTS:START -->.*?<!-- LATEST-POSTS:END -->',lambda m:apply(block),home,flags=re.S)
if new!=home: open(idx_path,'w').write(new)
print('rendered',len(POSTS),'posts')
