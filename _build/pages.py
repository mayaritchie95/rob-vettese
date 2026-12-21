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
V = '20261221c'
GUIDES = {
    'buyers': ("Buyer's Guide", 'assets/guides/rob-vettese-buyers-guide.pdf', 'assets/guides/buyers-guide-cover.jpg', 20),
    'sellers': ("Seller's Guide", 'assets/guides/rob-vettese-sellers-guide.pdf', 'assets/guides/sellers-guide-cover.jpg', 16),
    'investors': ("Investor's Guide", 'assets/guides/rob-vettese-investors-guide.pdf', 'assets/guides/investors-guide-cover.jpg', 16),
}

# ---------------------------------------------------------------- homepage parts
import shell  # noqa: E402
STYLE, SPRITE = shell.STYLE, shell.SPRITE
HEAD_LINKS = shell.head_links()
FOOTER_P = shell.footer()
MBAR_P = shell.mbar()

PAGE_CSS = '''
/* ---------- inner pages ---------- */
.phero{position:relative;margin:0 12px;border-radius:24px;overflow:hidden;background:var(--navy);color:var(--cream);min-height:clamp(220px,22vw,300px);display:flex;align-items:flex-end}
.phero>img{position:absolute;inset:0;width:100%;height:100%;object-fit:cover}
.phero::after{content:"";position:absolute;inset:0;background:linear-gradient(90deg,rgba(27,42,65,.92) 0%,rgba(27,42,65,.72) 45%,rgba(27,42,65,.35) 100%)}
.phero.plain{min-height:0}
.phero .wrap{position:relative;z-index:1;padding-top:clamp(48px,6vw,80px);padding-bottom:clamp(32px,4vw,48px);width:100%}
.crumb{display:flex;gap:10px;font-size:11px;font-weight:600;letter-spacing:.2em;text-transform:uppercase;color:rgba(245,241,232,.7);margin-bottom:12px;list-style:none;flex-wrap:wrap}
.crumb a{color:inherit}.crumb a:hover{color:var(--cream)}
.crumb li+li::before{content:"/";margin-right:10px;color:var(--brass)}
.phero h1{color:var(--cream);font-size:clamp(32px,3.6vw,50px);font-weight:300;letter-spacing:-.03em;line-height:1.08;max-width:820px}
.phero p{color:rgba(245,241,232,.78);font-size:clamp(15px,1.15vw,17px);max-width:580px;margin-top:10px;line-height:1.6}
.phero .btns{margin-top:28px}
.pl{display:grid;grid-template-columns:minmax(0,1fr) 340px;gap:clamp(40px,5vw,80px);align-items:start}
.pl-main>*+*{margin-top:clamp(56px,6vw,80px)}
.pl-main>.prose+.gcard,.pl-main>.prose+.pform{margin-top:30px}
.pl-main h2{font-size:clamp(26px,2.6vw,36px);margin-bottom:12px}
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
.pcta h2{color:var(--cream);font-size:clamp(28px,3.2vw,44px);font-weight:300;letter-spacing:-.035em}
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
.mrp-embed{min-height:640px;margin-top:10px;width:100%}

.phero+.section{padding-top:clamp(48px,6vw,80px)}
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
/* legal pages */
.legal-doc{max-width:820px}
.legal-doc .date{color:var(--muted);font-size:15px;margin-bottom:28px}
.legal-doc .box{background:var(--paper);border:1px solid var(--line);border-radius:16px;padding:22px 26px;margin-bottom:36px}
.legal-doc h2{font-size:clamp(22px,2.2vw,26px);font-weight:500;margin:44px 0 12px}
.legal-doc h3{font-size:19px;font-weight:500;margin:26px 0 8px}
.legal-doc p{margin-bottom:14px;font-size:16.5px;line-height:1.75;color:var(--charcoal)}
.legal-doc ul{margin:0 0 16px 22px;list-style:disc}
.legal-doc li{margin-bottom:6px;line-height:1.7}
.legal-doc a{text-decoration:underline;text-underline-offset:3px}

/* ---------- richer inner pages ---------- */
.facts-wrap{position:relative;z-index:2;margin-top:-34px}
.phero:not(.plain) .wrap{padding-bottom:clamp(62px,6.5vw,84px)}
.facts{list-style:none;display:grid;grid-template-columns:repeat(4,1fr);background:var(--paper);border:1px solid var(--line);border-radius:20px;box-shadow:0 18px 40px rgba(27,42,65,.08);overflow:hidden}
.facts li{padding:20px 24px;display:flex;flex-direction:column;gap:2px;border-left:1px solid var(--line)}
.facts li:first-child{border-left:0}
.facts b{font-size:clamp(20px,2vw,26px);font-weight:400;color:var(--navy);letter-spacing:-.02em}
.facts span{font-size:13px;color:var(--muted)}
.facts-wrap+.section{padding-top:clamp(48px,6vw,80px)}
.band-n{background:var(--navy);color:var(--cream);border-radius:28px;margin:0 12px 12px;padding:clamp(64px,8vw,104px) 0;position:relative;overflow:hidden}
.band-n::before{content:"";position:absolute;right:-120px;top:-120px;width:380px;height:380px;border-radius:50%;border:1px solid rgba(176,141,87,.25)}
.band-n::after{content:"";position:absolute;right:-60px;top:-60px;width:260px;height:260px;border-radius:50%;border:1px solid rgba(176,141,87,.18)}
.bn-head{max-width:640px;margin-bottom:44px;position:relative;z-index:1}
.bn-head h2{color:var(--cream);font-size:clamp(28px,3vw,42px);margin:12px 0 10px}
.bn-head p{color:rgba(245,241,232,.72);font-size:16.5px;line-height:1.65}
.tl{list-style:none;display:grid;grid-template-columns:repeat(var(--n),1fr);gap:16px;position:relative;z-index:1}
.tl::before{content:"";position:absolute;left:0;right:0;top:23px;height:1px;background:rgba(176,141,87,.45)}
.tl.multi::before{display:none}
.tl.multi{row-gap:40px}
.tl-i{position:relative;padding-top:64px}
.tl-n{position:absolute;top:0;left:0;width:47px;height:47px;border-radius:50%;background:var(--navy);border:1px solid var(--brass);color:var(--brass);display:grid;place-items:center;font-size:14px;font-weight:600;letter-spacing:.04em}
.tl-i h3{color:var(--cream);font-size:19px;margin-bottom:8px}
.tl-i p{color:rgba(245,241,232,.68);font-size:14.5px;line-height:1.65}
.bcards{display:grid;grid-template-columns:repeat(var(--c),1fr);gap:16px;position:relative;z-index:1}
.bc{background:rgba(245,241,232,.04);border:1px solid rgba(245,241,232,.12);border-radius:18px;padding:26px;transition:border-color .18s,transform .18s}
.bc:hover{border-color:var(--brass);transform:translateY(-3px)}
.bc .ico{width:46px;height:46px;border-radius:50%;border:1px solid rgba(176,141,87,.6);color:var(--brass);display:grid;place-items:center;margin-bottom:16px}
.bc .ico svg{width:20px;height:20px}
.bc h3{color:var(--cream);font-size:19px;margin-bottom:8px}
.bc p{color:rgba(245,241,232,.68);font-size:14.5px;line-height:1.65}
.split{display:grid;grid-template-columns:1fr 1fr;gap:clamp(36px,5vw,80px);align-items:center}
.split.rev .split-img{order:2}
.split-img{border-radius:24px;overflow:hidden;aspect-ratio:4/4.4;background:var(--navy)}
.split-img img{width:100%;height:100%;object-fit:cover}
.split-txt h2{font-size:clamp(28px,3vw,42px);margin:12px 0 14px}
.split-txt p{font-size:16.5px;line-height:1.75;color:var(--charcoal);margin-top:12px}
.split-txt .dots{margin-top:16px}
.split-txt .btns{margin-top:26px}
.section.split-sec{padding-top:clamp(56px,7vw,96px);padding-bottom:clamp(56px,7vw,96px)}
.qband{position:relative;margin:0 12px 12px;border-radius:28px;overflow:hidden;color:var(--cream);text-align:center;padding:clamp(80px,10vw,130px) 0;background:var(--navy)}
.qband>img{position:absolute;inset:0;width:100%;height:100%;object-fit:cover;opacity:.38}
.qband::after{content:"";position:absolute;inset:0;background:radial-gradient(ellipse at center,rgba(27,42,65,.55),rgba(27,42,65,.92))}
.qband .wrap{position:relative;z-index:1;max-width:860px}
.qband .stars{color:var(--brass);letter-spacing:4px;margin:14px 0 18px}
.qband blockquote{font-size:clamp(24px,2.8vw,38px);font-weight:300;line-height:1.35;letter-spacing:-.02em;color:var(--cream)}
.qband cite{display:block;margin-top:22px;font-style:normal;font-size:13px;font-weight:600;letter-spacing:.18em;text-transform:uppercase;color:var(--brass)}
.go-link.light{color:var(--cream);margin-top:26px;display:inline-flex}
.faq2{display:grid;grid-template-columns:minmax(0,.8fr) minmax(0,1.4fr);gap:clamp(40px,6vw,96px);align-items:start}
.faq2-side{position:sticky;top:110px}
.faq2-side h2{font-size:clamp(28px,3vw,42px);margin:12px 0 12px}
.faq2-side p{font-size:16px;line-height:1.65;margin-bottom:24px}
.tiles{display:grid;grid-template-columns:1fr 1fr;gap:14px;margin-top:26px}
.tile{position:relative;display:flex;flex-direction:column;gap:6px;padding:24px 56px 24px 24px;border:1px solid var(--line);border-radius:18px;background:var(--paper);transition:border-color .18s,transform .18s,box-shadow .18s}
.tile:hover{border-color:var(--brass);transform:translateY(-3px);box-shadow:0 14px 30px rgba(27,42,65,.08)}
.tile .ico{width:44px;height:44px;border-radius:50%;background:var(--navy);color:var(--brass);display:grid;place-items:center;margin-bottom:8px}
.tile .ico svg{width:19px;height:19px}
.tile .t{font-size:17px;font-weight:500;color:var(--navy)}
.tile .d{font-size:14px;color:var(--muted);line-height:1.5}
.tile .arr{position:absolute;right:22px;top:26px;width:18px;height:18px;color:var(--brass)}
@media (max-width:1020px){.tl{grid-template-columns:1fr 1fr}.tl::before{display:none}.bcards{grid-template-columns:1fr 1fr}.faq2{grid-template-columns:1fr}.faq2-side{position:static}}
@media (max-width:760px){.facts{grid-template-columns:1fr 1fr}.facts li:nth-child(3){border-left:0}.facts li:nth-child(n+3){border-top:1px solid var(--line)}.facts-wrap{margin-top:-22px}
  .tl,.bcards,.tiles,.split{grid-template-columns:1fr}.split.rev .split-img{order:0}.split-img{aspect-ratio:4/3}.tl-i{padding:0 0 0 64px;min-height:47px}.band-n::before,.band-n::after{display:none}}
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


CONSENT = ('<label class="consent"><input type="checkbox" required aria-label="Consent to be contacted"><span>I agree that Rob Vettese and RE/MAX Niagara Realty Ltd., Brokerage may use the information I\'ve provided to respond to my request, as described in the <a href="privacy.html">Privacy Policy</a>.</span></label>'
           '<label class="consent"><input type="checkbox" id="{id}-mkt" aria-label="Email updates opt-in"><span>Optional: Yes, I\'d like to receive emails from Rob Vettese, RE/MAX Niagara Realty Ltd., Brokerage (261 Martindale Rd., Unit 14C, St. Catharines, ON L2W 1A2, Robv@remaxniagara.ca, +1 416-540-0175), such as listing alerts and market updates. I can unsubscribe at any time.</span></label>')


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



FACTS = '''<div class="facts-wrap"><div class="wrap"><ul class="facts">
<li><b>2017</b><span>Started in real estate</span></li>
<li><b>2020</b><span>Licensed REALTOR®</span></li>
<li><b>100+</b><span>Clients guided</span></li>
<li><b>Niagara &amp; GTA</b><span>Office in St. Catharines</span></li>
</ul></div></div>'''


def band_steps(eyebrow, title, lede, items):
    cards = ''.join(f'<li class="tl-i rv-up"><span class="tl-n">{i:02d}</span><h3>{t}</h3><p>{d}</p></li>' for i, (t, d) in enumerate(items, 1))
    return f'''<section class="band-n on-dark"><div class="wrap">
<div class="bn-head rv-up"><span class="eyebrow">{eyebrow}</span><h2>{title}</h2>{f'<p>{lede}</p>' if lede else ''}</div>
<ol class="tl{' multi' if len(items) > 5 else ''}" style="--n:{len(items) if len(items) <= 5 else 3}">{cards}</ol></div></section>'''


def band_cards(eyebrow, title, lede, items, cols=3):
    cards = ''.join(f'<div class="bc rv-up"><span class="ico"><svg><use href="#{i}"/></svg></span><h3>{t}</h3><p>{d}</p></div>' for i, t, d in items)
    return f'''<section class="band-n on-dark"><div class="wrap">
<div class="bn-head rv-up"><span class="eyebrow">{eyebrow}</span><h2>{title}</h2>{f'<p>{lede}</p>' if lede else ''}</div>
<div class="bcards" style="--c:{cols}">{cards}</div></div></section>'''


def split(img, eyebrow, title, html_body, reverse=False, alt=''):
    return f'''<section class="section split-sec"><div class="wrap"><div class="split{' rev' if reverse else ''}">
<div class="split-img rv-up"><img src="assets/photos/{img}" alt="{alt}" loading="lazy" decoding="async"></div>
<div class="split-txt rv-up"><span class="eyebrow">{eyebrow}</span><h2>{title}</h2>{html_body}</div>
</div></div></section>'''


def quote_band(img, text, who, title='In My Clients\' Words'):
    return f'''<section class="qband"><img src="assets/photos/{img}" alt="" loading="lazy" decoding="async"><div class="wrap rv-up">
<span class="eyebrow">{title}</span><div class="stars" aria-label="5 out of 5 stars">★★★★★</div><blockquote>“{text}”</blockquote><cite>{who}</cite>
<a class="go-link light" href="testimonials.html">Read More Reviews<svg><use href="#i-arrow"/></svg></a></div></section>'''


def faq_section(items, title='Frequently Asked Questions', lede="A few questions I hear often. If yours isn't here, just ask."):
    return f'''<section class="section" id="faq"><div class="wrap faq2">
<div class="faq2-side rv-up"><span class="eyebrow">FAQs</span><h2>{title}</h2><p>{lede}</p><a href="contact.html" class="btn">Ask Rob<svg><use href="#i-arrow"/></svg></a></div>
<div class="rv-up">{faq(items)}</div></div></section>'''


def tiles(items):
    return '<div class="tiles">' + ''.join(
        f'<a class="tile rv-up" href="{u}"><span class="ico"><svg><use href="#{i}"/></svg></span><span class="t">{t}</span><span class="d">{d}</span><svg class="arr"><use href="#i-arrow"/></svg></a>'
        for i, t, d, u in items) + '</div>'

# ---------------------------------------------------------------- page shell
def page(slug, title, desc, crumbs, h1, sub, img, body, aside=True, hero_btns='', after='', schema=None, plain=False, head_extra='', bands='', facts=None):
    if facts is None:
        facts = not plain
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
    header = shell.header(slug)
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
{FACTS if facts else ""}
<section class="section"><div class="wrap">{main}</div></section>
{bands}
{after}
</main>
{MBAR_P}
{FOOTER_P}
{shell.script()}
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
