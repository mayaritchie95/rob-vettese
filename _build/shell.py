"""Shared site chrome: styles, icon sprite, header with dropdowns, mobile call bar and footer.

Everything is taken from the homepage (index.html), so the homepage stays the single
source. Pages in sub-folders (the blog) pass depth='../' and every relative link and
image path is prefixed to match.
"""
import os
import re

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), '..'))
HOME = open(os.path.join(ROOT, 'index.html')).read()
V = '20261221e'


def grab(start, end, s=HOME):
    a = s.index(start)
    b = s.index(end, a) + len(end)
    return s[a:b]


STYLE = grab('<style>', '</style>')
SPRITE = grab('<svg width="0" height="0"', '</defs></svg>')
_HEADER = grab('<header class="nav" id="nav">', '</header>')
_FOOTER = grab('<footer class="footer">', '</footer>')
_MBAR = grab('<nav class="mbar"', '</nav>')
_HEAD_LINKS = grab('<link rel="icon"', '>') + '\n' + grab('<link rel="apple-touch-icon"', '>') + '\n' + \
    grab('<link rel="preconnect" href="https://fonts.googleapis.com">', '</noscript>')


def prefix(block, depth):
    """Prefix relative href/src values with depth ('../' for pages in /blog/)."""
    if not depth:
        return block

    def fix(m):
        attr, q, val = m.group(1), m.group(2), m.group(3)
        if re.match(r'(https?:|mailto:|tel:|data:|#|/)', val):
            return m.group(0)
        return f'{attr}={q}{depth}{val}'
    block = re.sub(r'(href|src)=(["\'])([^"\']*)', fix, block)
    return re.sub(r'(srcset=")([^"]+)"', lambda m: m.group(1) + ', '.join(depth + p.strip() for p in m.group(2).split(',')) + '"', block)


def anchors_to_home(block):
    block = block.replace('href="#contact"', 'href="contact.html"')
    return re.sub(r'href="#(?!i-)([a-z][\w-]*)"', r'href="index.html#\1"', block)


def header(current='', depth=''):
    h = _HEADER.replace('href="#contact"', 'href="contact.html"')
    if current:
        h = h.replace(f'<a href="{current}">', f'<a href="{current}" class="on" aria-current="page">', 1)
    return prefix(h, depth)


def footer(depth=''):
    return prefix(anchors_to_home(_FOOTER), depth)


def mbar(depth=''):
    return prefix(_MBAR.replace('href="#contact"', 'href="contact.html"'), depth)


def head_links(depth=''):
    return prefix(_HEAD_LINKS, depth)


def script(depth=''):
    return f'<script src="{depth}assets/js/site.js?v={V}" defer></script>'
