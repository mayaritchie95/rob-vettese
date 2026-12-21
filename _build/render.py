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
.blog h1{font-size:clamp(34px,5vw,58px);margin:14px 0 16px;font-weight:300;letter-spacing:-.035em;line-height:1.08}
.blog .meta{color:var(--muted);font-size:14px}
.blog .post-hero{aspect-ratio:21/9;border-radius:18px;overflow:hidden;margin:36px 0 36px;background:var(--navy)}
.blog .post-hero img{width:100%;height:100%;object-fit:cover;object-position:center 30%}
.blog article.post{max-width:740px;margin:0 auto;padding:56px 0 40px}
.blog article.post h2{font-size:clamp(24px,2.6vw,30px);margin:44px 0 14px}
.blog article.post p{margin-bottom:16px;font-size:17px;line-height:1.75}
.blog article.post ul,.blog article.post ol{margin:0 0 18px 22px}
.blog article.post ul{list-style:disc}
.blog article.post li{margin-bottom:8px;line-height:1.7}
.blog .cta{background:var(--navy);color:var(--cream);border-radius:18px;padding:clamp(28px,4vw,44px);margin:40px 0;display:flex;justify-content:space-between;align-items:center;gap:24px;flex-wrap:wrap}
.blog .cta h2{color:var(--cream);margin:0 0 6px!important;font-size:26px!important}
.blog .cta p{color:rgba(245,241,232,.75);margin:0!important}
.blog .cta .btn{background:var(--cream);color:var(--navy);border-color:var(--cream)}
.blog .note{font-size:13.5px;color:var(--muted);border-top:1px solid var(--line);padding-top:18px}
.blog .grid{display:grid;grid-template-columns:repeat(3,1fr);gap:22px;padding-bottom:80px}
.blog .card{background:var(--paper);border-radius:18px;overflow:hidden;color:inherit;display:flex;flex-direction:column;transition:transform .18s}
.blog .card:hover{transform:translateY(-3px)}
.blog .card .ci{aspect-ratio:16/10;background:var(--navy);position:relative;overflow:hidden}
.blog .card .ci img{position:absolute;inset:0;width:100%;height:100%;object-fit:cover}
.blog .card .cb{padding:24px}
.blog .cmeta{display:flex;justify-content:space-between;align-items:center;gap:12px}
.blog .cmeta time{font-size:13px;color:var(--muted)}
.blog .card h2{font-size:22px;margin:10px 0 10px}
.blog .card p{font-size:15px;color:var(--muted)}
.blog .bhead{padding:64px 0 48px;max-width:720px}
.blog .bhead p{color:var(--muted);font-size:18px}
.blog .related{padding:0 0 80px}
.blog .related h2{font-size:28px;margin-bottom:24px}
@media (max-width:860px){.blog .grid{grid-template-columns:1fr 1fr}}
@media (max-width:640px){.blog .grid{grid-template-columns:1fr}}
'''

def shell(title,desc,canon,body,schema,depth='../'):
    import shell as site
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
<meta property="og:site_name" content="Rob Vettese Real Estate">
<meta property="og:title" content="{html.escape(title)}">
<meta property="og:description" content="{html.escape(desc)}">
<meta property="og:url" content="{canon}">
<meta property="og:image" content="{DOMAIN}/assets/og-image.jpg?v=20261214b">
<meta name="twitter:card" content="summary_large_image">
{site.head_links(depth)}
{site.STYLE.replace('</style>', CSS + '</style>')}
<script type="application/ld+json">{json.dumps(schema,ensure_ascii=False)}</script>
</head>
<body>
<a class="skip" href="#main">Skip to Content</a>
{site.SPRITE}
{site.header('blog/', depth)}
<main id="main"><div class="blog">
{body}
</div></main>
{site.mbar(depth)}
{site.footer(depth)}
{site.script(depth)}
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
urls=[('',"1.0",latest),('blog/',"0.8",latest)]+[(f"blog/{p['slug']}.html","0.7",p['date']) for p in POSTS]+[(u,"0.8",datetime.date.today().isoformat()) for u in (json.load(open(SITE+'_build/pages.json')) if os.path.exists(SITE+'_build/pages.json') else [])]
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
