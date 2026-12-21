"""Builds the inner pages of robvettese.com.

The homepage (index.html) is the source of truth for styles, the icon sprite, the
header, the mobile call bar and the footer. This script copies those into every
page it writes, so a change to the homepage nav or footer carries over when you run:

    python _build/pages.py
"""
import html
import json
import os
import re
import sys

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), '..'))
sys.path.insert(0, os.path.dirname(__file__))
from titlecase import apply as title_case  # noqa: E402

CFG = json.load(open(os.path.join(ROOT, '_build', 'config.json')))
DOMAIN = CFG['domain'].rstrip('/')
BROK = 'RE/MAX Niagara Realty Ltd., Brokerage'
PHONE = '+1 (416) 540-0175'
TEL = 'tel:+14165400175'
EMAIL = 'Robv@remaxniagara.ca'
GBP = 'https://maps.app.goo.gl/k2gL56pMi4iX2fJy5'
V = '20261221'
GUIDES = {
    'buyers': ("Buyer's Guide", 'assets/guides/rob-vettese-buyers-guide.pdf', 'assets/guides/buyers-guide-cover.jpg', 20),
    'sellers': ("Seller's Guide", 'assets/guides/rob-vettese-sellers-guide.pdf', 'assets/guides/sellers-guide-cover.jpg', 16),
    'investors': ("Investor's Guide", 'assets/guides/rob-vettese-investors-guide.pdf', 'assets/guides/investors-guide-cover.jpg', 16),
}

# ---------------------------------------------------------------- homepage parts
HOME = open(os.path.join(ROOT, 'index.html')).read()


def grab(start, end, s=HOME):
    a = s.index(start)
    b = s.index(end, a) + len(end)
    return s[a:b]


STYLE = grab('<style>', '</style>')
SPRITE = grab('<svg width="0" height="0"', '</defs></svg>')
HEADER = grab('<header class="nav" id="nav">', '</header>')
FOOTER = grab('<footer class="footer">', '</footer>')
MBAR = grab('<nav class="mbar"', '</nav>')
HEAD_LINKS = grab('<link rel="icon"', '>') + '\n' + grab('<link rel="apple-touch-icon"', '>') + '\n' + \
    grab('<link rel="preconnect" href="https://fonts.googleapis.com">', '</noscript>')


def fix_anchors(block):
    """Homepage-only #anchors become links back to the homepage section."""
    block = block.replace('href="#contact"', 'href="contact.html"')
    return re.sub(r'href="#(?!i-)([a-z][\w-]*)"', r'href="index.html#\1"', block)


FOOTER_P = fix_anchors(FOOTER)
MBAR_P = MBAR.replace('href="#contact"', 'href="contact.html"')

PAGE_CSS = '''
/* ---------- inner pages ---------- */
.phero{position:relative;margin:0 12px;border-radius:28px;overflow:hidden;background:var(--navy);color:var(--cream);min-height:clamp(320px,38vw,460px);display:flex;align-items:flex-end}
.phero>img{position:absolute;inset:0;width:100%;height:100%;object-fit:cover}
.phero::after{content:"";position:absolute;inset:0;background:linear-gradient(90deg,rgba(27,42,65,.92) 0%,rgba(27,42,65,.72) 45%,rgba(27,42,65,.35) 100%)}
.phero.plain{min-height:0}
.phero .wrap{position:relative;z-index:1;padding-top:clamp(70px,9vw,120px);padding-bottom:clamp(44px,6vw,72px);width:100%}
.crumb{display:flex;gap:10px;font-size:12px;font-weight:600;letter-spacing:.2em;text-transform:uppercase;color:rgba(245,241,232,.7);margin-bottom:18px;list-style:none;flex-wrap:wrap}
.crumb a{color:inherit}.crumb a:hover{color:var(--cream)}
.crumb li+li::before{content:"/";margin-right:10px;color:var(--brass)}
.phero h1{color:var(--cream);font-size:clamp(40px,5.6vw,76px);font-weight:300;letter-spacing:-.04em;line-height:1.02;max-width:900px}
.phero p{color:rgba(245,241,232,.8);font-size:clamp(16px,1.4vw,19px);max-width:620px;margin-top:18px;line-height:1.6}
.phero .btns{margin-top:28px}
.pl{display:grid;grid-template-columns:minmax(0,1fr) 340px;gap:clamp(40px,5vw,80px);align-items:start}
.pl-main>*+*{margin-top:clamp(56px,6vw,80px)}
.pl-main>.prose+.gcard,.pl-main>.prose+.pform{margin-top:30px}
.pl-main h2{font-size:clamp(30px,3.2vw,44px);margin-bottom:14px}
.pl-main h2::after{content:"";display:block;width:48px;height:2px;background:var(--brass);margin-top:16px}
.pl-main h2.nb::after{display:none}
.pl-main>.blk>p,.pl-main .prose p{font-size:16.5px;line-height:1.75;margin-top:14px;color:var(--charcoal)}
.pl-main .prose ul{margin-top:14px}
.side{position:sticky;top:104px;display:flex;flex-direction:column;gap:16px}
.scard{background:var(--navy);color:var(--cream);border-radius:22px;overflow:hidden}
.scard .sc-img{aspect-ratio:1/1.02;overflow:hidden}
.scard .sc-img img{width:100%;height:100%;object-fit:cover;object-position:50% 18%}
.scard .sc-b{padding:26px}
.scard h3{color:var(--cream);font-size:24px;margin-bottom:6px}
.scard p{color:rgba(245,241,232,.72);font-size:14.5px;line-height:1.6}
.scard .tel{display:block;font-size:26px;color:var(--brass);margin:16px 0 2px;letter-spacing:-.01em}
.scard small{color:rgba(245,241,232,.55);font-size:12.5px}
.scard .sbtns{display:flex;flex-direction:column;gap:10px;margin-top:22px}
.scard .sbtns .btn{width:100%;justify-content:center}
.btn.line-light{border:1px solid rgba(245,241,232,.35);background:transparent;color:var(--cream)}
.btn.line-light:hover{border-color:var(--cream)}
.steps{display:grid;gap:14px;margin-top:26px}
.st{display:grid;grid-template-columns:64px 1fr;gap:18px;padding:24px 26px;background:var(--paper);border-radius:18px;border-left:3px solid var(--brass)}
.st b{font-size:28px;font-weight:300;color:var(--brass-ink);letter-spacing:-.02em;line-height:1}
.st h3{font-size:20px;margin-bottom:6px}
.st p{font-size:15px;line-height:1.65;color:var(--muted)}
.gcard{display:grid;grid-template-columns:150px 1fr;gap:clamp(22px,3vw,36px);align-items:center;background:var(--navy);color:var(--cream);border-radius:22px;padding:clamp(24px,3vw,36px);margin-top:26px;border-top:3px solid var(--brass)}
.gcard .cov{display:block;border-radius:6px;overflow:hidden;box-shadow:0 18px 36px rgba(0,0,0,.35);transition:transform .18s}
.gcard .cov:hover{transform:translateY(-3px)}
.gcard .cov img{display:block;width:100%;height:auto}
.gcard .eyebrow{color:var(--brass)}
.gcard h3{color:var(--cream);font-size:clamp(24px,2.4vw,30px);margin:10px 0 10px}
.gcard p{color:rgba(245,241,232,.75);font-size:15px;line-height:1.65}
.gcard .inside{margin-top:12px;font-size:13.5px;color:rgba(245,241,232,.6)}
.gcard .inside b{color:var(--cream);font-weight:600}
.gcard .gact{display:flex;align-items:center;gap:22px;flex-wrap:wrap;margin-top:22px}
.gcard .readon{color:var(--cream);font-size:14px;text-decoration:underline;text-underline-offset:4px;text-decoration-color:var(--brass)}
.gcard small{display:block;margin-top:12px;font-size:12.5px;color:rgba(245,241,232,.5)}
.tools{list-style:none;margin-top:22px;display:grid;gap:10px}
.tools a{display:flex;align-items:center;gap:16px;padding:16px 20px;border:1px solid var(--line);border-radius:16px;background:var(--paper);transition:border-color .18s,transform .18s}
.tools a:hover{border-color:var(--brass);transform:translateX(3px)}
.tools .ico{width:42px;height:42px;flex:none;border-radius:50%;background:var(--navy);color:var(--brass);display:grid;place-items:center}
.tools .ico svg{width:19px;height:19px}
.tools span.t{display:flex;flex-direction:column;font-size:16px;font-weight:500;color:var(--navy)}
.tools span.t em{font-style:normal;font-size:14px;font-weight:400;color:var(--muted);margin-top:2px}
.tools .arr{margin-left:auto;color:var(--brass);width:18px;height:18px;flex:none}
.pl-main .qa button{font-size:clamp(17px,1.6vw,20px)}
.cards2{display:grid;grid-template-columns:1fr 1fr;gap:16px;margin-top:26px}
.cards3{display:grid;grid-template-columns:repeat(3,1fr);gap:16px;margin-top:26px}
.icard{background:var(--paper);border:1px solid var(--line);border-radius:18px;padding:26px}
.icard .ico{width:46px;height:46px;border-radius:50%;background:var(--navy);color:var(--brass);display:grid;place-items:center;margin-bottom:16px}
.icard .ico svg{width:20px;height:20px}
.icard h3{font-size:20px;margin-bottom:8px}
.icard p{font-size:15px;line-height:1.65;color:var(--muted)}
.icard ul.dots{margin-top:10px}
.towns-grid{display:grid;grid-template-columns:1fr 1fr;gap:14px;margin-top:26px}
.town{padding:22px 24px;border-radius:18px;background:var(--paper);border:1px solid var(--line)}
.town h3{font-size:19px;margin-bottom:6px}
.town p{font-size:14.5px;line-height:1.6;color:var(--muted)}
.quote-card{background:var(--navy);color:var(--cream);border-radius:22px;padding:clamp(28px,3vw,40px);margin-top:26px}
.quote-card .stars{color:var(--brass);letter-spacing:3px;margin-bottom:14px}
.quote-card blockquote{font-size:clamp(19px,1.8vw,23px);line-height:1.5;font-weight:300;color:var(--cream)}
.quote-card cite{display:block;margin-top:16px;font-style:normal;font-size:13px;font-weight:600;letter-spacing:.16em;text-transform:uppercase;color:var(--brass)}
.brk-card{display:flex;align-items:center;justify-content:center;background:var(--navy);border-radius:22px;padding:34px;margin-top:26px}
.brk-card img{width:min(420px,100%);height:auto}
.pcta{margin:0 12px 12px;border-radius:28px;background:var(--navy);color:var(--cream);text-align:center;padding:clamp(70px,9vw,110px) 0}
.pcta h2{color:var(--cream);font-size:clamp(34px,4.4vw,58px);font-weight:300;letter-spacing:-.035em}
.pcta p{color:rgba(245,241,232,.75);max-width:620px;margin:16px auto 0;font-size:17px;line-height:1.6}
.pcta .btns{justify-content:center;margin-top:30px}
.pform{background:var(--paper);border-radius:22px;padding:clamp(24px,3vw,38px);margin-top:26px}
.pform h3{font-size:26px;margin-bottom:6px}.pform>p{color:var(--muted);margin-bottom:26px}
.pform .fg{grid-template-columns:1fr 1fr}
.pform fieldset{border:0;grid-column:1/-1}
.pform legend{font-size:13px;font-weight:600;color:var(--navy);margin-bottom:10px}
.chk{display:flex;flex-wrap:wrap;gap:8px}
.chk label{display:inline-flex;align-items:center;gap:8px;padding:9px 14px;border:1px solid var(--line);border-radius:999px;font-size:14px;cursor:pointer;background:var(--cream);min-height:40px}
.chk input{accent-color:var(--navy);width:16px;height:16px}
.mrp-embed{min-height:640px;margin-top:10px}
.idx-note{font-size:13px;color:var(--muted);margin-top:28px;line-height:1.6}
.tm-grid{columns:2;column-gap:18px}
.tm-grid>.tm-card{break-inside:avoid;margin-bottom:18px;display:block}
.tm-card{background:var(--navy);color:var(--cream);border-radius:22px;padding:clamp(26px,3vw,38px)}
.tm-card .stars{color:var(--brass);letter-spacing:3px;margin-bottom:16px}
.tm-card h3{color:var(--cream);font-size:clamp(22px,2vw,28px);font-weight:300;margin-bottom:16px}
.tm-card .txt p{color:rgba(245,241,232,.78);font-size:15.5px;line-height:1.75;margin-bottom:12px}
.tm-card .more{display:none}
.tm-card .who{display:flex;gap:14px;align-items:center;margin-top:20px;padding-top:20px;border-top:1px solid var(--line-light)}
.tm-card .av{width:44px;height:44px;border-radius:50%;background:var(--cream);color:var(--navy);display:grid;place-items:center;font-size:14px;font-weight:600}
.tm-card .who strong{display:block;color:var(--cream)}
.tm-card .who span{font-size:13px;color:rgba(245,241,232,.6)}
.areas-list{display:grid;grid-template-columns:1fr 1fr;gap:16px}
.area-card{display:flex;flex-direction:column;border-radius:22px;overflow:hidden;background:var(--paper);border:1px solid var(--line);transition:transform .18s,border-color .18s}
.area-card:hover{transform:translateY(-3px);border-color:var(--brass)}
.area-card .img{aspect-ratio:16/8}
.area-card .img img{width:100%;height:100%;object-fit:cover}
.area-card .b{padding:26px}
.area-card h3{font-size:24px;margin-bottom:8px}
.area-card p{font-size:15px;color:var(--muted);line-height:1.6}
.area-card .go-link{margin-top:14px}
@media (max-width:1020px){.pl{grid-template-columns:minmax(0,1fr)}.side{position:static;display:grid;grid-template-columns:1fr 1fr}.scard .sc-img{display:none}}
@media (max-width:760px){.tm-grid{columns:1}.cards2,.cards3,.towns-grid,.areas-list{grid-template-columns:1fr}.side{grid-template-columns:1fr}.gcard{grid-template-columns:96px 1fr}.gcard .gtxt{grid-column:1/-1}.pform .fg{grid-template-columns:1fr}.st{grid-template-columns:44px 1fr;padding:20px}.phero::after{background:linear-gradient(0deg,rgba(27,42,65,.94) 0%,rgba(27,42,65,.7) 60%,rgba(27,42,65,.45) 100%)}}
'''

# ---------------------------------------------------------------- building blocks
def a(href, text, cls='btn', arrow=True, extra=''):
    ar = '<svg><use href="#i-arrow"/></svg>' if arrow else ''
    return f'<a href="{href}" class="{cls}"{extra}>{text}{ar}</a>'


def side_card():
    return f'''<aside class="side">
  <div class="scard">
    <div class="sc-img"><img src="assets/rob-vettese-headshot.jpg" alt="Rob Vettese" width="1011" height="1100" loading="lazy" decoding="async"></div>
    <div class="sc-b">
      <h3>Let's Talk</h3>
      <p>Have a question, or ready to make a move? I'm happy to help, with no pressure and no obligation.</p>
      <a class="tel" href="{TEL}">{PHONE}</a><small>Call or text</small>
      <div class="sbtns">
        <a class="btn cream" href="contact.html">Send a Message</a>
        <a class="btn line-light" href="home-evaluation.html">Free Home Evaluation</a>
        <a class="btn line-light" href="recip.html">Search Listings</a>
      </div>
    </div>
  </div>
</aside>'''


def steps(items):
    return '<div class="steps">' + ''.join(
        f'<div class="st rv-up"><b>{i:02d}</b><div><h3>{t}</h3><p>{d}</p></div></div>' for i, (t, d) in enumerate(items, 1)) + '</div>'


def guide_card(key, desc, inside):
    name, pdf, cover, pages = GUIDES[key]
    meta = f'PDF · {pages} Pages · Prints as a Booklet' if pages else 'PDF · Prints as a Booklet'
    return f'''<div class="gcard rv-up" id="guide">
  <a class="cov" href="{pdf}?v={V}" target="_blank" rel="noopener" aria-label="Read the {name} online"><img src="{cover}?v={V}" alt="Cover of Rob Vettese's {name}" width="330" height="510" loading="lazy" decoding="async"></a>
  <div class="gtxt">
    <span class="eyebrow">Free Download</span>
    <h3>The {name}</h3>
    <p>{desc}</p>
    <p class="inside"><b>Inside:</b> {inside}</p>
    <div class="gact"><a class="btn cream" href="{pdf}?v={V}" download>Download the Guide<svg><use href="#i-dl"/></svg></a><a class="readon" href="{pdf}?v={V}" target="_blank" rel="noopener">Read It Online</a></div>
    <small>{meta}</small>
  </div>
</div>'''


def tools(items):
    return '<ul class="tools">' + ''.join(
        f'<li><a href="{u}"><span class="ico"><svg><use href="#{i}"/></svg></span><span class="t">{t}<em>{d}</em></span><svg class="arr"><use href="#i-arrow"/></svg></a></li>'
        for i, t, d, u in items) + '</ul>'


def faq(items):
    out = []
    for k, (q, ans) in enumerate(items):
        o = ' open' if k == 0 else ''
        out.append(f'<div class="qa{o}"><button aria-expanded="{"true" if k == 0 else "false"}">{q}<span class="circle"><svg><use href="#i-down"/></svg></span></button><div class="qa-a"><div><p>{ans}</p></div></div></div>')
    return '<div class="faqs">' + ''.join(out) + '</div>'


def faq_schema(items):
    return {"@context": "https://schema.org", "@type": "FAQPage", "mainEntity": [
        {"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": re.sub('<[^>]+>', '', ans)}} for q, ans in items]}


def quote(text, who):
    return f'<div class="quote-card rv-up"><div class="stars" aria-label="5 out of 5 stars">★★★★★</div><blockquote>“{text}”</blockquote><cite>{who}</cite></div>'


def icards(items, cols=2):
    return f'<div class="cards{cols}">' + ''.join(
        f'<div class="icard rv-up"><span class="ico"><svg><use href="#{i}"/></svg></span><h3>{t}</h3><p>{d}</p></div>' for i, t, d in items) + '</div>'


def dots(items):
    return '<ul class="dots">' + ''.join(f'<li>{x}</li>' for x in items) + '</ul>'


def cta(h, p, btns):
    return f'<section class="pcta on-dark"><div class="wrap rv-up"><h2>{h}</h2><p>{p}</p><div class="btns">{btns}</div></div></section>'


CONSENT = ('<label class="consent"><input type="checkbox" required><span>I agree that Rob Vettese and RE/MAX Niagara Realty Ltd., Brokerage may use the information I\'ve provided to respond to my request, as described in the <a href="privacy.html">Privacy Policy</a>.</span></label>'
           '<label class="consent"><input type="checkbox" id="{id}-mkt"><span>Optional: Yes, I\'d like to receive emails from Rob Vettese, RE/MAX Niagara Realty Ltd., Brokerage (261 Martindale Rd., Unit 14C, St. Catharines, ON L2W 1A2, Robv@remaxniagara.ca, +1 416-540-0175), such as listing alerts and market updates. I can unsubscribe at any time.</span></label>')


def contact_fields(p):
    return (f'<div class="fi"><label for="{p}-name">Full Name</label><input id="{p}-name" required autocomplete="name" placeholder="Your name"></div>'
            f'<div class="fi"><label for="{p}-email">Email Address</label><input id="{p}-email" type="email" required autocomplete="email" placeholder="you@email.com"></div>'
            f'<div class="fi"><label for="{p}-phone">Phone Number</label><input id="{p}-phone" type="tel" autocomplete="tel" placeholder="(905) 000-0000"></div>')


def form(fid, subject, title, intro, fields, button):
    return f'''<div class="pform rv-up"><h3>{title}</h3><p>{intro}</p>
<form id="{fid}" data-form="{subject}"><div class="fg">{fields}</div>
{CONSENT.format(id=fid)}
<button class="btn" type="submit">{button}<svg><use href="#i-arrow"/></svg></button>
<div class="fmsg" role="status"></div></form></div>'''


def sel(fid, label, options, full=False):
    return f'<div class="fi{" full" if full else ""}"><label for="{fid}">{label}</label><select id="{fid}">' + ''.join(f'<option>{o}</option>' for o in options) + '</select></div>'


def inp(fid, label, ph='', full=False, req=False, typ='text'):
    return f'<div class="fi{" full" if full else ""}"><label for="{fid}">{label}</label><input id="{fid}" type="{typ}" placeholder="{ph}"{" required" if req else ""}></div>'


def area(fid, label, ph=''):
    return f'<div class="fi full"><label for="{fid}">{label}</label><textarea id="{fid}" placeholder="{ph}"></textarea></div>'


def checks(name, legend, options):
    return f'<fieldset><legend>{legend}</legend><div class="chk">' + ''.join(
        f'<label><input type="checkbox" name="{name}: {o}" id="{name}-{i}" aria-label="{legend}: {o}">{o}</label>' for i, o in enumerate(options)) + '</div></fieldset>'


# ---------------------------------------------------------------- page shell
def page(slug, title, desc, crumbs, h1, sub, img, body, aside=True, hero_btns='', after='', schema=None, plain=False, head_extra=''):
    url = f'{DOMAIN}/{slug}'
    crumb_html = '<ol class="crumb"><li><a href="index.html">Home</a></li>' + ''.join(
        f'<li><a href="{u}">{t}</a></li>' if u else f'<li>{t}</li>' for t, u in crumbs) + '</ol>'
    hero_img = ''
    if img:
        small = img.replace('.jpg', '-900.jpg')
        srcset = f' srcset="assets/photos/{small} 900w, assets/photos/{img} 1800w" sizes="100vw"' if os.path.exists(os.path.join(ROOT, 'assets/photos', small)) else ''
        hero_img = f'<img src="assets/photos/{img}"{srcset} alt="" fetchpriority="high" decoding="async">'
    main = f'<div class="pl"><div class="pl-main">{body}</div>{side_card()}</div>' if aside else body
    bc = {"@context": "https://schema.org", "@type": "BreadcrumbList", "itemListElement":
          [{"@type": "ListItem", "position": 1, "name": "Home", "item": DOMAIN + '/'}] +
          [{"@type": "ListItem", "position": i + 2, "name": t, "item": f'{DOMAIN}/{u or slug}'} for i, (t, u) in enumerate(crumbs)]}
    schemas = [bc] + ([schema] if isinstance(schema, dict) else (schema or []))
    ld = ''.join(f'<script type="application/ld+json">{json.dumps(s, ensure_ascii=False)}</script>' for s in schemas)
    header = HEADER.replace('href="#contact"', 'href="contact.html"')
    # mark the current section in the nav
    header = header.replace(f'<a href="{slug}">', f'<a href="{slug}" class="on" aria-current="page">', 1)
    doc = f'''<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{html.escape(title)}</title>
<meta name="description" content="{html.escape(desc)}">
<link rel="canonical" href="{url}">
<meta name="robots" content="index, follow, max-image-preview:large">
<meta name="theme-color" content="#1B2A41">
<meta property="og:type" content="website">
<meta property="og:locale" content="en_CA">
<meta property="og:site_name" content="Rob Vettese Real Estate">
<meta property="og:title" content="{html.escape(title)}">
<meta property="og:description" content="{html.escape(desc)}">
<meta property="og:url" content="{url}">
<meta property="og:image" content="{DOMAIN}/assets/og-image.jpg?v=20261214b">
<meta name="twitter:card" content="summary_large_image">
{HEAD_LINKS}
{head_extra}
{STYLE.replace('</style>', PAGE_CSS + '</style>')}
{ld}
</head>
<body>
<a class="skip" href="#main">Skip to Content</a>
{SPRITE}
{header}
<main id="main">
<section class="phero{' plain' if plain else ''}">{hero_img}<div class="wrap">{crumb_html}<h1>{h1}</h1>{f'<p>{sub}</p>' if sub else ''}{f'<div class="btns">{hero_btns}</div>' if hero_btns else ''}</div></section>
<section class="section"><div class="wrap">{main}</div></section>
{after}
</main>
{MBAR_P}
{FOOTER_P}
<script src="assets/js/site.js?v={V}" defer></script>
</body>
</html>
'''
    doc = title_case(doc)
    open(os.path.join(ROOT, slug), 'w').write(doc)
    return slug


BUILT = []


def build(*args, **kw):
    BUILT.append(page(*args, **kw))


import content_pages  # noqa: E402

content_pages.run(sys.modules[__name__])
json.dump(BUILT, open(os.path.join(ROOT, '_build', 'pages.json'), 'w'), indent=1)
print('built', len(BUILT), 'pages:', ', '.join(BUILT))
