"""Writes one new blog post for Rob Vettese's site, then re-renders the blog.

Run by .github/workflows/weekly-blog.yml every week (or manually from the Actions tab).
Needs the ANTHROPIC_API_KEY environment variable (stored as a GitHub secret).

Steps:
  1. Pick the next topic from _build/topics.txt that hasn't been published yet.
  2. Ask Claude to write the post as JSON (title, description, category, body HTML).
  3. Check the result: required fields, safe HTML only, no repeat of an earlier title or slug.
  4. Add it to blog/posts.json and run render.py (blog index, post pages, sitemap).
If anything fails, the script exits with an error and nothing is changed or published.
"""
import os, sys, json, re, datetime, urllib.request, urllib.error, subprocess, difflib

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
POSTS_PATH = os.path.join(ROOT, 'blog', 'posts.json')
TOPICS_PATH = os.path.join(HERE, 'topics.txt')
MODEL = os.environ.get('BLOG_MODEL', 'claude-sonnet-5-5')
TODAY = os.environ.get('POST_DATE') or datetime.date.today().isoformat()

CATEGORY_IMAGES = {
    'Buying': ['buy.jpg', 'listing-1.jpg', 'alerts.jpg'],
    'Selling': ['sell.jpg', 'listing-2.jpg', 'hero.jpg'],
    'Investing': ['invest.jpg', 'investments.jpg', 'construction.jpg'],
    'Relocating': ['contact.jpg', 'areas.jpg'],
    'Market Insights': ['areas.jpg', 'listing-3.jpg'],
}
IMAGE_ALTS = {
    'buy.jpg': 'Couple looking at a home', 'listing-1.jpg': 'Modern home at dusk',
    'alerts.jpg': 'Bright living space with armchair', 'sell.jpg': 'Exterior of a modern farmhouse-style home',
    'listing-2.jpg': 'Home lit at night', 'hero.jpg': 'Stone home at sunset',
    'invest.jpg': 'Multi-unit residential buildings', 'investments.jpg': 'Modern glass building',
    'construction.jpg': 'Two-storey home with stone exterior', 'contact.jpg': 'Waterfall and historic mill in autumn',
    'areas.jpg': 'Waterfront homes in the Niagara Region', 'listing-3.jpg': 'Brick and stone home at dusk',
}

ABOUT_ROB = """Rob Vettese is a real estate agent with RE/MAX Niagara Realty Ltd., Brokerage, office at 261 Martindale Rd., Unit 14C, St. Catharines.
Facts you may use (do not invent others): started in real estate in 2017 as a Leasing Representative at Orangelist while earning a
Business Administration degree from Brock University; licensed REALTOR(R) since 2020; has guided over 100 clients; several awards for sales
achievements; an investor himself; originally from Markham; has lived in Niagara for more than 12 years; serves the Niagara Region,
Hamilton, Burlington, Markham and the GTA; part of an Investment Team that analyzes deals, renovates, builds and manages property.
Enjoys fitness, golf, snowboarding and cycling."""

RULES = """Rules (these are strict):
- Write in Rob's first-person voice: warm, plain-spoken, practical, honest. Canadian spelling. No hype, no superlatives ("best", "#1", "top").
- The post is advertising under Ontario's RECO rules. Never guarantee results, never claim specific sales volumes, rankings or market stats about Rob.
- Do NOT state specific numbers that change often (interest rates, average prices, days on market, tax rates, program limits) unless they are long-standing rules you are certain of; otherwise describe them generally and tell readers to check the current figure with the official source or a professional.
- Never invent quotes, client stories, statistics, studies, addresses or listings. Illustrative numeric examples are allowed only if clearly labelled as illustrative.
- Not legal, tax, mortgage or financial advice; suggest a lawyer, accountant, lender or mortgage broker where relevant.
- Be specific and useful: concrete steps, checklists, questions to ask. Mention local context (Niagara communities, Hamilton, Burlington, GTA) only where it is accurate and general.
- 750 to 1,100 words. Use <p>, <h2>, <ul>, <li>, <strong> only. 4 to 7 <h2> sections. Section headings in Title Case. No <h1>, no images, no links, no inline styles.
- End with a short paragraph inviting readers to reach out to Rob (no phone numbers or emails in the text)."""


def load_posts():
    with open(POSTS_PATH) as f:
        return json.load(f)


def slugify(t):
    t = t.lower().replace('&', 'and')
    t = re.sub(r"[’']", '', t)
    t = re.sub(r'[^a-z0-9]+', '-', t).strip('-')
    return t[:80].rstrip('-')


def next_topic(posts):
    used = [p['title'].lower() for p in posts] + [p.get('topic', '').lower() for p in posts]
    for line in open(TOPICS_PATH):
        line = line.strip()
        if not line or line.startswith('#'):
            continue
        cat, _, topic = line.partition('|')
        cat, topic = cat.strip(), topic.strip()
        if not topic:
            continue
        if any(difflib.SequenceMatcher(None, topic.lower(), u).ratio() > 0.8 for u in used if u):
            continue
        return cat, topic
    return None, None


def call_claude(prompt):
    key = os.environ.get('ANTHROPIC_API_KEY')
    if not key:
        sys.exit('ANTHROPIC_API_KEY is not set.')
    body = json.dumps({
        'model': MODEL, 'max_tokens': 4000,
        'messages': [{'role': 'user', 'content': prompt}],
    }).encode()
    req = urllib.request.Request('https://api.anthropic.com/v1/messages', data=body, headers={
        'x-api-key': key, 'anthropic-version': '2023-06-01', 'content-type': 'application/json'})
    try:
        with urllib.request.urlopen(req, timeout=180) as r:
            data = json.load(r)
    except urllib.error.HTTPError as e:
        sys.exit(f'Claude API error {e.code}: {e.read().decode()[:500]}')
    return ''.join(b.get('text', '') for b in data.get('content', []))


ALLOWED_TAGS = {'p', 'h2', 'ul', 'ol', 'li', 'strong', 'em'}


def clean_body(html):
    tags = set(t.lower() for t in re.findall(r'</?\s*([a-zA-Z0-9]+)', html))
    bad = tags - ALLOWED_TAGS
    if bad:
        sys.exit(f'Rejected: post contains disallowed HTML tags {sorted(bad)}')
    if re.search(r'<[a-zA-Z0-9]+\s+[^>]*=', html):
        sys.exit('Rejected: post contains HTML attributes')
    words = len(re.sub('<[^>]+>', ' ', html).split())
    if not 500 <= words <= 1600:
        sys.exit(f'Rejected: post length {words} words is outside 500-1600')
    if html.count('<h2>') < 3:
        sys.exit('Rejected: fewer than 3 sections')
    if re.search(r'\b(guarantee[ds]?|#1|number one|best realtor|top realtor)\b', html, re.I):
        sys.exit('Rejected: post contains a guarantee or superlative claim; review the topic or prompt')
    return html.strip()


def main():
    posts = load_posts()
    if os.environ.get('SKIP_IF_RECENT') == '1' and posts:
        latest = max(datetime.date.fromisoformat(p['date']) for p in posts)
        if (datetime.date.fromisoformat(TODAY) - latest).days < 5:
            print(f'Latest post is from {latest}; skipping this week.')
            return
    if os.environ.get('FORCE') != '1' and any(p['date'] == TODAY for p in posts):
        print(f'A post is already dated {TODAY}; nothing to do.')
        return
    cat, topic = next_topic(posts)
    if not topic:
        sys.exit('No unused topics left in _build/topics.txt. Add more topics to keep the weekly post going.')
    earlier = '\n'.join(f"- {p['title']}" for p in posts)
    prompt = f"""You are writing this week's blog post for a real estate agent's website.

{ABOUT_ROB}

Topic: {topic}
Category: {cat}

Earlier posts (do not repeat their angle or content):
{earlier}

{RULES}

Return ONLY a JSON object, no other text, with these keys:
"title": Title Case headline under 70 characters,
"description": one-sentence meta description, 120 to 160 characters,
"body": the post body as an HTML string following the rules."""
    raw = call_claude(prompt)
    m = re.search(r'\{.*\}', raw, re.S)
    if not m:
        sys.exit('Rejected: model did not return JSON')
    try:
        out = json.loads(m.group(0))
    except json.JSONDecodeError as e:
        sys.exit(f'Rejected: invalid JSON ({e})')
    title = (out.get('title') or '').strip()
    desc = (out.get('description') or '').strip()
    if not title or not desc:
        sys.exit('Rejected: missing title or description')
    body = clean_body(out.get('body') or '')
    slug = slugify(title)
    if any(p['slug'] == slug for p in posts) or any(
            difflib.SequenceMatcher(None, title.lower(), p['title'].lower()).ratio() > 0.85 for p in posts):
        sys.exit(f'Rejected: "{title}" repeats an earlier post')
    imgs = CATEGORY_IMAGES.get(cat, CATEGORY_IMAGES['Market Insights'])
    img = imgs[sum(1 for p in posts if p.get('cat') == cat) % len(imgs)]
    posts.append({'slug': slug, 'cat': cat, 'date': TODAY, 'img': img, 'imgalt': IMAGE_ALTS.get(img, ''),
                  'title': title, 'desc': desc, 'body': body, 'topic': topic, 'generated': True})
    with open(POSTS_PATH, 'w') as f:
        json.dump(posts, f, indent=1, ensure_ascii=False)
    subprocess.run([sys.executable, os.path.join(HERE, 'render.py')], check=True)
    print(f'Published: {title} -> blog/{slug}.html')
    gh = os.environ.get('GITHUB_OUTPUT')
    if gh:
        with open(gh, 'a') as f:
            f.write(f'title={title}\n')


if __name__ == '__main__':
    main()
