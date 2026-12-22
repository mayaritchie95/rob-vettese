"""Builds Rob Vettese's Buyer's and Seller's Guides as 5.5 x 8.5 in booklet PDFs.
Two passes: render, find each section's page in the PDF, then render again with the
table of contents filled in. Pads to a multiple of 4 pages for booklet printing."""
import asyncio, base64, html, io, os, re, sys
import pdfplumber, qrcode
from playwright.async_api import async_playwright
_HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(_HERE, '..', '..')) if os.path.basename(os.path.dirname(_HERE)) == '_build' else '/home/claude/site'
sys.path.insert(0, os.path.join(ROOT, '_build'))
from titlecase import apply as title_case, titlecase as tc

HERE = os.path.dirname(os.path.abspath(__file__))
ASSETS = os.path.join(ROOT, 'assets')
FONTS = os.path.join(HERE, 'node_modules/@fontsource/manrope/files')
OUT = os.path.join(ROOT, 'assets/guides')
os.makedirs(OUT, exist_ok=True)

BROK = 'RE/MAX Niagara Realty Ltd., Brokerage'
SITE = 'robvettese.com'


def uri(path, mime):
    return f'data:{mime};base64,' + base64.b64encode(open(path, 'rb').read()).decode()


def qr_uri(text):
    q = qrcode.QRCode(border=0, box_size=10)
    q.add_data(text); q.make(fit=True)
    img = q.make_image(fill_color='#1B2A41', back_color='#F5F1E8')
    b = io.BytesIO(); img.save(b, format='PNG')
    return 'data:image/png;base64,' + base64.b64encode(b.getvalue()).decode()


FONT_CSS = ''.join(
    f"@font-face{{font-family:Manrope;font-weight:{w};src:url('file://{FONTS}/manrope-latin-{w}-normal.woff2') format('woff2')}}"
    for w in (300, 400, 500, 600, 700))

CSS = FONT_CSS + '''
:root{--navy:#1B2A41;--navy2:#22344E;--cream:#F5F1E8;--paper:#FBF9F4;--sand:#EDE7DA;--brass:#B08D57;--ink:#1B2A41;--text:#3A3D42;--muted:#5F6167;--line:#DFE1E4}
@page{size:5.5in 8.5in;margin:0.6in 0 0.7in 0;
  @bottom-center{content:counter(page);font:600 7.5pt Manrope,sans-serif;color:#8A8C90}}
@page :left{@bottom-left{content:"Rob Vettese  ·  robvettese.com";font:500 6.4pt Manrope,sans-serif;color:#9A9CA0;letter-spacing:.03em;padding-left:.58in}}
@page :right{@bottom-right{content:"__DOCNAME__";font:500 6.4pt Manrope,sans-serif;color:#9A9CA0;letter-spacing:.03em;padding-right:.58in}}
@page full{margin:0;@bottom-center{content:none}@bottom-left{content:none}@bottom-right{content:none}}
*{box-sizing:border-box;margin:0;padding:0}
html{-webkit-print-color-adjust:exact;print-color-adjust:exact}
body{font-family:Manrope,sans-serif;font-size:8.6pt;line-height:1.55;color:var(--text);font-weight:400}
.docname{string-set:doc content(text);position:absolute;visibility:hidden;height:0}
h1,h2,h3,h4{color:var(--ink);font-weight:500;letter-spacing:-.02em;line-height:1.15}
h2{font-size:19pt;margin:4pt 0 4pt}
h3{font-size:11.2pt;margin:14pt 0 5pt;font-weight:600;letter-spacing:-.01em}
h4{font-size:8.8pt;margin:10pt 0 3pt;font-weight:700;letter-spacing:0}
p{margin:0 0 6pt}
strong{color:var(--ink);font-weight:600}
ul{margin:2pt 0 8pt 0;list-style:none}
ul,ol,.two,.tip,.warn,.quote,.note,.keep{break-inside:avoid}
ul li{position:relative;padding-left:11pt;margin-bottom:3.2pt}
ul li::before{content:"";position:absolute;left:1pt;top:5.3pt;width:3.6pt;height:3.6pt;border-radius:50%;background:var(--brass)}
ul.check li{padding-left:15pt}
ul.check li::before{width:8pt;height:8pt;border:1pt solid var(--navy);background:transparent;border-radius:1.5pt;top:2.4pt;left:0}
.section{break-before:page;padding:0 .58in}
.section.flowon{break-before:auto;margin-top:26pt}
h3,h4,.sec-head,.lede{break-after:avoid}
.eyebrow{font-size:6.6pt;font-weight:700;letter-spacing:.22em;text-transform:uppercase;color:var(--brass)}
.sec-head{break-inside:avoid;margin-bottom:10pt;padding-bottom:9pt;border-bottom:.8pt solid var(--brass)}
.lede{font-size:9.6pt;line-height:1.55;color:var(--ink);margin-bottom:9pt}
.tip{background:var(--paper);border-left:2.4pt solid var(--brass);padding:7pt 9pt;margin:8pt 0 10pt;border-radius:0 4pt 4pt 0;break-inside:avoid}
.tip b{display:block;font-size:6.4pt;letter-spacing:.18em;text-transform:uppercase;color:var(--brass);margin-bottom:2pt}
.warn{background:var(--navy);color:#E9E4D8;padding:8pt 10pt;border-radius:4pt;margin:9pt 0;break-inside:avoid}
.warn strong{color:#fff}
.note{font-size:7.4pt;color:var(--muted);font-style:italic}
table{width:100%;border-collapse:collapse;margin:4pt 0 10pt;font-size:7.9pt;break-inside:avoid}
th{background:var(--navy);color:var(--cream);font-weight:600;text-align:left;padding:4.5pt 6pt;font-size:7.2pt;letter-spacing:.02em}
th:first-child{border-radius:3pt 0 0 0}th:last-child{border-radius:0 3pt 0 0}
td{padding:3.8pt 6pt;border-bottom:.6pt solid var(--line);vertical-align:top}
tr:nth-child(even) td{background:var(--paper)}
td.num,th.num{text-align:right}
td.num{white-space:nowrap}
td.blank{min-width:1.1in}
.step{display:grid;grid-template-columns:22pt 1fr;column-gap:9pt;margin:13pt 0 4pt;break-inside:avoid-page}
.step .n{width:22pt;height:22pt;border-radius:50%;background:var(--navy);color:var(--cream);display:flex;align-items:center;justify-content:center;font-weight:600;font-size:9pt}
.step h3{margin:3pt 0 2pt}
.step-body{margin-left:31pt}
.flow{counter-reset:f;margin:6pt 0 8pt}
.flow li{position:relative;padding-left:20pt;margin-bottom:5pt}
.flow li::before{position:absolute;border-radius:50%;counter-increment:f;content:counter(f);background:var(--navy);color:var(--cream);width:13pt;height:13pt;top:.5pt;left:0;font-size:6.6pt;font-weight:700;display:flex;align-items:center;justify-content:center}
.timeline li{padding-left:15pt;border-left:.8pt solid var(--line);margin-left:3pt;padding-bottom:3pt}
.timeline li::before{left:-3pt;top:4pt;width:6pt;height:6pt;background:var(--brass)}
.timeline .when{display:inline-block;font-size:6.6pt;font-weight:700;letter-spacing:.12em;text-transform:uppercase;color:var(--brass);margin-right:4pt}
.two{display:grid;grid-template-columns:1fr 1fr;gap:10pt}
.two.keep{break-inside:avoid}
.quotes{display:grid;grid-template-columns:1fr 1fr;gap:8pt}
.quote{background:var(--paper);border-radius:5pt;padding:9pt 10pt;break-inside:avoid}
.quote p{font-size:7.9pt;color:var(--ink);font-style:italic;line-height:1.5;margin-bottom:5pt}
.quote cite{font-style:normal;font-size:7pt;font-weight:600;letter-spacing:.1em;text-transform:uppercase;color:var(--brass)}
/* full-bleed pages */
.full{page:full;width:5.5in;height:8.4999in;position:relative;overflow:hidden;break-before:page}
.full:first-child{break-before:auto}
.cover{background:var(--navy);color:var(--cream)}
.cover .bg{position:absolute;inset:0;width:100%;height:100%;display:block}
.cover .frame{position:absolute;inset:.26in;border:.7pt solid var(--brass)}
.cover .logo{position:absolute;top:.62in;left:0;right:0;text-align:center}
.cover .logo img{width:1.95in;display:inline-block}
.cover .body{position:absolute;left:.62in;right:.62in;bottom:1.45in}
.cover .eyebrow{color:var(--brass)}
.cover .rule{width:.55in;height:1.4pt;background:var(--brass);margin:10pt 0 12pt}
.cover h1{color:var(--cream);font-size:33pt;font-weight:300;letter-spacing:-.035em;line-height:1.02;margin:8pt 0 0}
.cover .sub{font-size:9.4pt;color:#D6D3CB;line-height:1.55;max-width:3.7in}
.cover .foot{position:absolute;left:.62in;right:.62in;bottom:.55in;display:flex;justify-content:space-between;align-items:flex-end;font-size:7pt;color:#C9C6BE;line-height:1.5}
.cover .foot strong{color:var(--cream);font-size:8.6pt;display:block;font-weight:600;letter-spacing:.01em}
.back{background:var(--navy);color:var(--cream);padding:.7in .55in}
.back h2{color:var(--cream);font-size:24pt;font-weight:400;margin:8pt 0 10pt}
.back p{color:#C9C9C7;font-size:9pt}
.back .card{margin-top:18pt;background:var(--navy2);border:.6pt solid #3C485A;border-radius:6pt;padding:14pt;display:grid;grid-template-columns:1fr 1.05in;gap:14pt;align-items:center}
.back .card dl{font-size:8.4pt;line-height:1.5}
.back .card dt{font-size:6.2pt;letter-spacing:.18em;text-transform:uppercase;color:var(--brass);font-weight:700;margin-top:6pt}
.back .card dt:first-child{margin-top:0}
.back .card dd{color:var(--cream)}
.back .qr{background:var(--cream);padding:6pt;border-radius:4pt}
.back .qr img{width:100%;display:block}
.back .qrcap{font-size:6.2pt;text-align:center;color:#9EA1A5;margin-top:4pt}
.back .logo{position:absolute;left:.55in;bottom:1.45in;width:2.1in}
.back .legal{position:absolute;left:.55in;right:.55in;bottom:.45in;font-size:6pt;line-height:1.5;color:#888E94;border-top:.6pt solid #424E5F;padding-top:7pt}
/* welcome */
.welcome .sig{font-weight:600;color:var(--ink);margin-top:6pt}
.about{display:grid;grid-template-columns:1.25in 1fr;gap:12pt;margin-top:12pt;padding-top:12pt;border-top:.6pt solid var(--line);align-items:start}
.about img{width:100%;height:1.55in;object-fit:cover;object-position:50% 18%;border-radius:5pt}
.about h3{margin-top:0}
/* toc */
.toc{margin-top:6pt}
.toc li{display:flex;align-items:baseline;gap:6pt;padding:6.5pt 0;border-bottom:.6pt solid var(--line);margin:0;font-size:9.4pt;color:var(--ink)}
.toc li::before{display:none}
.toc .no{font-size:6.8pt;font-weight:700;color:var(--brass);letter-spacing:.12em;width:18pt;flex:none}
.toc .t{flex:1}
.toc .pg{font-weight:600;font-variant-numeric:tabular-nums}
.toc li.sub{padding:3pt 0 3pt 24pt;font-size:7.8pt;color:var(--muted);border-bottom:0}
.toc li.sub .pg{font-weight:500}
/* notes */
.notes h2{margin-bottom:10pt}
.lines div{height:21pt;border-bottom:.6pt solid var(--line)}
'''


def esc(s):
    return html.escape(s, quote=False)


def ul(items, cls=''):
    return f'<ul class="{cls}">' + ''.join(f'<li>{i}</li>' for i in items) + '</ul>'


def table(head, rows, num_cols=()):
    h = ''.join(f'<th class="{"num" if i in num_cols else ""}">{tc(c)}</th>' for i, c in enumerate(head))
    rows = [[re.sub(r'^<strong>(.*)</strong>$', lambda m: '<strong>' + tc(m.group(1)) + '</strong>', c) for c in r] for r in rows]
    b = ''.join('<tr>' + ''.join(
        f'<td class="{"num" if i in num_cols else ""}{" blank" if c == "" else ""}">{c}</td>' for i, c in enumerate(r)) + '</tr>' for r in rows)
    return f'<table><thead><tr>{h}</tr></thead><tbody>{b}</tbody></table>'


def tip(label, text):
    return f'<div class="tip"><b>{label}</b>{text}</div>'


class Doc:
    def __init__(self, short):
        self.short = short
        self.sections = []  # (id, number, title, subs)
        self.parts = []

    def section(self, sid, title, lede=None, subs=(), flow=False):
        n = len(self.sections) + 1
        self.sections.append((sid, n, title, list(subs)))
        head = f'<div class="sec-head"><span class="eyebrow">Section {n:02d}</span><h2 id="{sid}">{title}</h2></div>'
        self.parts.append(f'<section class="section{" flowon" if flow else ""}" data-sec="{sid}">')
        # keep the heading, lede and first block together so a heading never sits alone at the foot of a page
        self._pending = head + (f'<p class="lede">{lede}</p>' if lede else '')

    def add(self, s):
        if getattr(self, '_pending', ''):
            s = f'<div class="keep">{self._pending}{s}</div>'
            self._pending = ''
        self.parts.append(s)

    def end(self):
        if getattr(self, '_pending', ''):
            self.parts.append(self._pending)
            self._pending = ''
        self.parts.append('</section>')


def cover_image(photo):
    """Bake the photo and the navy fade into one opaque JPEG, so every PDF viewer and printer shows the same colours."""
    from PIL import Image, ImageDraw
    W, H = 1650, 2550
    im = Image.open(photo).convert('RGB')
    r = max(W / im.width, H / im.height)
    im = im.resize((round(im.width * r), round(im.height * r)), Image.LANCZOS)
    x, y = (im.width - W) // 2, max(0, (im.height - H) // 3)
    im = im.crop((x, y, x + W, y + H))
    navy = (27, 42, 65)
    mask = Image.new('L', (W, H))
    d = ImageDraw.Draw(mask)
    for yy in range(H):
        t = yy / H
        if t < .2:
            a = .78 - t / .2 * .58           # navy shade behind the logo so it reads on bright skies
        elif t < .42:
            a = .20
        else:
            a = min(.96, .20 + (t - .42) / .30 * .76)
        d.line([(0, yy), (W, yy)], fill=round(a * 255))
    im = Image.composite(Image.new('RGB', (W, H), navy), im, mask)
    b = io.BytesIO(); im.save(b, 'JPEG', quality=88)
    return 'data:image/jpeg;base64,' + base64.b64encode(b.getvalue()).decode()


def cover(title, sub, photo, eyebrow):
    return f'''<div class="full cover">
  <img class="bg" src="{cover_image(photo)}" alt="">
  <div class="frame"></div>
  <div class="logo"><img src="{uri(ASSETS + '/logo-horizontal-light.png', 'image/png')}" alt="Rob Vettese"></div>
  <div class="body"><span class="eyebrow">{eyebrow}</span><h1>{title}</h1><div class="rule"></div><p class="sub">{sub}</p></div>
  <div class="foot"><div><strong>Rob Vettese, REALTOR®</strong>{BROK}</div><div style="text-align:right">416-540-0175<br>robv@remaxniagara.ca<br>{SITE}</div></div>
</div>'''


def back(heading, text):
    return f'''<div class="full back">
  <span class="eyebrow">Let's Talk</span>
  <h2>{heading}</h2>
  <p>{text}</p>
  <div class="card">
    <dl><dt>Call or Text</dt><dd>416-540-0175</dd><dt>Email</dt><dd>robv@remaxniagara.ca</dd><dt>Website</dt><dd>{SITE}</dd><dt>Instagram</dt><dd>@robvettese</dd><dt>Office</dt><dd>261 Martindale Rd., Unit 14C<br>St. Catharines, ON L2W 1A2</dd></dl>
    <div><div class="qr"><img src="{qr_uri('https://' + SITE)}" alt="QR code to robvettese.com"></div><div class="qrcap">Scan to Visit {SITE}</div></div>
  </div>
  <img class="logo" src="{uri(ASSETS + '/logo-horizontal-light.png', 'image/png')}" alt="Rob Vettese">
  <div class="legal">Rob Vettese, REALTOR®, {BROK}, 261 Martindale Rd., Unit 14C, St. Catharines, ON L2W 1A2. Each office independently owned and operated. Not intended to solicit buyers or sellers currently under contract. This guide is general information, not legal, tax, mortgage or financial advice. Rules and programs change; confirm current details with your lawyer, lender, accountant or the official source. REALTOR® and MLS® are trademarks of The Canadian Real Estate Association.</div>
</div>'''


def welcome(paras, sig, about_paras, extra=''):
    return f'''<section class="section welcome"><div class="sec-head"><span class="eyebrow">Welcome</span><h2>Welcome</h2></div>
{''.join(f'<p class="{"lede" if i == 0 else ""}">{p}</p>' for i, p in enumerate(paras))}
<p class="sig">{sig}</p>
<div class="about"><img src="{uri(ASSETS + '/rob-vettese-headshot.jpg', 'image/jpeg')}" alt="Rob Vettese"><div><span class="eyebrow">About Rob</span><h3 style="margin-top:3pt">Rob Vettese</h3>{''.join(f'<p>{p}</p>' for p in about_paras)}</div></div>
{extra}</section>'''


def toc(doc, pages):
    items = []
    for sid, n, title, subs in doc.sections:
        items.append(f'<li><span class="no">{n:02d}</span><span class="t">{tc(title)}</span><span class="pg">{pages.get(sid, "")}</span></li>')
        for s_id, s_title in subs:
            items.append(f'<li class="sub"><span class="t">{tc(s_title)}</span><span class="pg">{pages.get(s_id, "")}</span></li>')
    return f'<section class="section"><div class="sec-head"><span class="eyebrow">Inside This Guide</span><h2>Contents</h2></div><ul class="toc">{"".join(items)}</ul></section>'


def notes_page():
    return '<section class="section notes"><div class="sec-head"><span class="eyebrow">Your Notes</span><h2>Notes</h2></div><div class="lines">' + '<div></div>' * 19 + '</div></section>'


TIGHT = {
    1: 'font-size:8.25pt;line-height:1.5',
    2: 'font-size:7.95pt;line-height:1.46',
    3: 'font-size:7.7pt;line-height:1.42',
}


def tight_css(t):
    out = []
    for sid, lvl in t.items():
        sel = f'[data-sec="{sid}"]'
        out.append(f'{sel}{{{TIGHT[lvl]}}}{sel} h3{{margin-top:{11 - 2 * lvl}pt}}{sel} p{{margin-bottom:{6 - lvl}pt}}'
                   f'{sel} td{{padding-top:{3.6 - .4 * lvl}pt;padding-bottom:{3.6 - .4 * lvl}pt}}{sel} .tip{{margin:{7 - lvl}pt 0}}'
                   f'{sel} .step{{margin-top:{12 - 2 * lvl}pt}}{sel} .lede{{font-size:{9.4 - .3 * lvl}pt}}')
    return ''.join(out)


def page_fills(pdf_path):
    """How far down each page the text reaches (0 to 1), ignoring the footer."""
    fills = []
    with pdfplumber.open(pdf_path) as pdf:
        for pg in pdf.pages:
            top, bottom = 0.6 * 72, pg.height - 0.72 * 72
            ws = [w for w in pg.extract_words() if w['bottom'] < bottom]
            fills.append(max([(w['bottom'] - top) / (bottom - top) for w in ws] or [0]))
    return fills


def assemble(doc, cov, wel, pages, backpage, pad):
    body = ''.join(doc.parts)
    for sid in getattr(doc, 'flow', set()):
        body = body.replace(f'<section class="section" data-sec="{sid}">', f'<section class="section flowon" data-sec="{sid}">')
    return f'''<!DOCTYPE html><html lang="en"><head><meta charset="utf-8"><title>{doc.short} · Rob Vettese</title><style>{CSS.replace('__DOCNAME__', doc.short.replace(chr(39), '\\2019'))}{tight_css(getattr(doc, 'tight', {}))}</style></head>
<body><span class="docname">{doc.short}</span>{cov}{wel}{toc(doc, pages).replace('</section>', getattr(doc, 'toc_extra', '') + '</section>')}{body}{notes_page() * pad}{backpage}</body></html>'''


async def render(html_str, pdf_path):
    tmp = os.path.join(HERE, os.path.basename(pdf_path) + '.html')
    # run-in labels at the start of list items and paragraphs read as mini headings: title-case them
    html_str = re.sub(r'(<(?:li|p)(?: [^>]*)?>(?:<span class=when>[^<]*</span>)?<strong>)([^<]+)(</strong>)',
                      lambda m: m.group(1) + tc(m.group(2)) + m.group(3), html_str)
    open(tmp, 'w').write(title_case(html_str))
    async with async_playwright() as p:
        b = await p.chromium.launch()
        pg = await b.new_page()
        await pg.goto('file://' + tmp)
        await pg.evaluate('document.fonts.ready')
        await pg.pdf(path=pdf_path, prefer_css_page_size=True, print_background=True)
        await b.close()
    os.remove(tmp)


def find_pages(pdf_path, doc):
    want = {}
    for sid, n, title, subs in doc.sections:
        want[sid] = f'Section {n:02d}'
        for s_id, s_title in subs:
            want[s_id] = s_title
    found = {}
    with pdfplumber.open(pdf_path) as pdf:
        npages = len(pdf.pages)
        texts = [(pg.extract_text() or '') for pg in pdf.pages]
    start = max(i for i, t in enumerate(texts) if 'inside this guide' in t.lower())
    norm = lambda s: re.sub(r'\s+', ' ', s).strip().lower()
    for sid, needle in want.items():
        nd = norm(re.sub('<[^>]+>', '', needle))
        for i, t in enumerate(texts):
            if i <= start:
                continue
            if nd in norm(t):
                found[sid] = i + 1
                break
    return found, npages


async def build(doc, cov, wel, backpage, filename):
    """Render, then tighten any section whose last page is only a short spill, so sections end cleanly in print."""
    path = os.path.join(OUT, filename)
    doc.tight, doc.flow = {}, set()
    pages = {}
    for _ in range(8):
        await render(assemble(doc, cov, wel, pages, backpage, 0), path)
        found, n = find_pages(path, doc)
        fills = page_fills(path)
        starts = [(found[sid], sid) for sid, *_ in doc.sections if sid in found]
        changed = found != pages
        pages = found
        for i, (p0, sid) in enumerate(starts):
            end = (starts[i + 1][0] if i + 1 < len(starts) else n) - 1   # last page of this section
            if end > p0 and fills[end - 1] < .5:
                last = i + 1 == len(starts)
                if doc.tight.get(sid, 0) < (3 if last else 2):
                    doc.tight[sid] = doc.tight.get(sid, 0) + 1
                    changed = True
                elif not last and starts[i + 1][1] not in doc.flow:
                    doc.flow.add(starts[i + 1][1])   # let the next section start on the spill page
                    changed = True
        if not changed:
            break
    pad = (-n) % 4
    if pad:
        await render(assemble(doc, cov, wel, pages, backpage, pad), path)
    found, n = find_pages(path, doc)
    fills = page_fills(path)
    print(filename, n, 'pages, notes', pad, 'tight', doc.tight, 'flow', doc.flow)
    print('  fills', ' '.join(f'{i + 1}:{f:.2f}' for i, f in enumerate(fills)))
    return path


import content  # noqa: E402

if __name__ == '__main__':
    asyncio.run(content.main(sys.modules[__name__]))
