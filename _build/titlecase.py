import re
SMALL={'a','an','the','and','or','but','for','nor','in','on','at','to','of','by','with','from','as','vs','via','per','into'}
def tc_word(w,first,last):
    if not w or w.startswith('&') or w.startswith('<'): return w
    if any(c.isupper() for c in w[1:]) or '/' in w or '®' in w: return w  # RE/MAX, MLS®, ADUs
    core=w.lower()
    stripped=re.sub(r'^[^\w]+|[^\w]+$','',core)
    if stripped in SMALL and not first and not last: return core
    if '-' in w:
        return '-'.join(tc_word(p,True,True) if p.lower() not in SMALL else p.lower() for p in w.split('-')).replace('On-The','on-the')
    m=re.search(r'[A-Za-z]',w)
    if not m: return w
    i=m.start(); return w[:i]+w[i].upper()+w[i+1:]
def titlecase(text):
    toks=re.split(r'(\s+|&nbsp;)',text)
    words=[i for i,t in enumerate(toks) if t.strip() and t!='&nbsp;']
    out=[]
    for i,t in enumerate(toks):
        if i in words:
            prev=toks[i-2] if i>=2 else ''
            out.append(tc_word(t,i==words[0] or prev.endswith(':') or bool(re.match(r'^\d+\.$',prev)),i==words[-1]))
        else: out.append(t)
    return ''.join(out)
def apply(html):
    def h(m):
        inner=m.group(2)
        # only title-case text segments, not tags
        parts=re.split(r'(<[^>]+>)',inner)
        parts=[p if p.startswith('<') else titlecase(p) for p in parts]
        return m.group(1)+''.join(parts)+m.group(3)
    return re.sub(r'(<h[1-4][^>]*>)(.*?)(</h[1-4]>)',h,html,flags=re.S)
if __name__=='__main__':
    for t in ["What's my home worth?","Get market-ready","Offer &amp; negotiate","In my clients' words","1. Who we are","Search &amp; tour","Niagara-on-the-Lake","Advice from someone who invests too","Sold to closed","Information only, not professional advice"]:
        print(titlecase(t))
