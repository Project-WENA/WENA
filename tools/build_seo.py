#!/usr/bin/env python3
"""WENA site SEO builder.

  python3 tools/build_seo.py          -> static blog pages (blog/<slug>.html), blog list, sitemap.xml
  python3 tools/build_seo.py --pages  -> also rewrites the SEO <head> block of the main pages

The GitHub Action (.github/workflows/build-blog.yml) runs the first form whenever a
blog post changes, so new posts get their own indexable page automatically.
"""
import warnings; warnings.filterwarnings('ignore', category=DeprecationWarning)
import datetime as dt, html, json, os, re, sys, urllib.parse
import markdown

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SITE = 'https://wena.co.in'
OG_IMAGE = SITE + '/assets/og-image.jpg'
# Slugs of articles taken off the site (their URLs redirect to blog.html)
RETIRED = ['financial-planning-after-marriage']
LOGO = SITE + '/assets/logo-360.png'
ADSENSE = ('<meta name="google-adsense-account" content="ca-pub-2129249319707125">\n'
           '<script async src="https://pagead2.googlesyndication.com/pagead/js/adsbygoogle.js?client=ca-pub-2129249319707125" crossorigin="anonymous"></script>')
GA_TAG = ('''<!-- Google tag (gtag.js) -->
<script async src="https://www.googletagmanager.com/gtag/js?id=G-Y8RV3CQ234"></script>
<script>
  window.dataLayer = window.dataLayer || [];
  function gtag(){dataLayer.push(arguments);}
  gtag('js', new Date());
  gtag('config', 'G-Y8RV3CQ234');
</script>''')
FULL = 'Wellness Education Network & Alliance'
SAME_AS = ['https://www.linkedin.com/company/wena-india/', 'https://www.instagram.com/wena_india/',
           'https://www.facebook.com/profile.php?id=61562936061893', 'https://in.pinterest.com/reachoutwena/',
           'https://www.youtube.com/@nituforwena']
ORG_REF = {'@id': SITE + '/#organization'}
START, END = '<!-- SEO:START -->', '<!-- SEO:END -->'

ORG = {
    '@type': ['Organization', 'EducationalOrganization'], '@id': SITE + '/#organization',
    'name': 'WENA', 'legalName': 'WENA', 'alternateName': [f'WENA - {FULL}', FULL],
    'url': SITE + '/', 'logo': LOGO, 'image': OG_IMAGE,
    'slogan': 'Financial wellness for women across India',
    'description': 'WENA runs sponsored educational financial awareness sessions that teach women across India to plan their own finances: working women, women teachers, young women at college, women founders and workers, and community groups.',
    'email': 'reachout@wena.co.in', 'telephone': '+91-9599299830',
    'address': {'@type': 'PostalAddress', 'streetAddress': 'C-207, Dream Apartments, Plot 14, Sector 22, Dwarka',
                'addressLocality': 'New Delhi', 'postalCode': '110075', 'addressRegion': 'Delhi', 'addressCountry': 'IN'},
    'areaServed': {'@type': 'Country', 'name': 'India'},
    'foundingDate': '2024',
    'founder': {'@id': SITE + '/#founder'},
    'contactPoint': {'@type': 'ContactPoint', 'contactType': 'customer service', 'email': 'reachout@wena.co.in',
                     'telephone': '+91-9599299830', 'areaServed': 'IN', 'availableLanguage': ['English', 'Hindi']},
    'sameAs': SAME_AS,
}
FOUNDER = {'@type': 'Person', '@id': SITE + '/#founder', 'name': 'Nitu Sharma', 'jobTitle': 'Founder & CEO',
           'worksFor': ORG_REF, 'url': SITE + '/#founder',
           'sameAs': ['https://www.linkedin.com/in/nitusharmamarketing/']}
BOOK = {'@type': 'Book', 'name': "Start Small, Grow Big: Fintara's Financial Journey", 'author': {'@id': SITE + '/#founder'},
        'url': 'https://link.amazon/B0fM0Pn8Q'}
WEBSITE = {'@type': 'WebSite', '@id': SITE + '/#website', 'url': SITE + '/', 'name': 'WENA',
           'alternateName': FULL, 'publisher': ORG_REF, 'inLanguage': 'en-IN'}

PROGRAMS = [('corporates', 'Financial wellness for working women', "Working women and women's networks at corporates"),
            ('schools', 'Financial wellness for women teachers & staff', 'Women teachers and school staff'),
            ('colleges', 'First-salary ready: financial independence for young women', 'Final-year women students at colleges and universities'),
            ('msmes', 'Financial wellness for women founders and women workers', 'Women founders and women workers at MSMEs'),
            ('ngos', 'Practical financial skills for women in communities', 'SHG members, homemakers and community groups via NGOs and CSR partners')]


import importlib.util as _ilu
_spec = _ilu.spec_from_file_location('build_landing', os.path.join(os.path.dirname(os.path.abspath(__file__)), 'build_landing.py'))
_bl = _ilu.module_from_spec(_spec); _spec.loader.exec_module(_bl)
LANDING = _bl.LANDING
LANDING_SEO = {
    'financial-wellness-for-employees.html': dict(
        title='Financial Wellness Workshop for Women Employees in India | WENA',
        desc="Sponsored financial wellness workshops for corporate HR: 45–60 min sessions for women employees and women's networks, on-site or online across India. Ideal for Women's Day. Education only.",
        service='Financial wellness workshop for employees', audience='Corporate HR, L&D and DEI teams; working women'),
    'financial-literacy-for-schools.html': dict(
        title='Financial Literacy Workshop for Teachers & School Staff | WENA',
        desc='Sponsored financial literacy workshops for school teachers and staff across India: budgeting, insurance, EPF/NPS, investing basics and fraud safety. 45–60 min, Hindi or English.',
        service='Financial literacy workshop for teachers', audience='School principals and management; teachers and school staff'),
    'financial-literacy-for-colleges.html': dict(
        title='Financial Literacy Workshop for College Students | WENA',
        desc="Sponsored financial literacy sessions for colleges and universities across India: first-salary planning, saving, investing basics, credit and scam safety. For placement cells and Women's Development Cells.",
        service='Financial literacy workshop for college and university students', audience='College and university principals, placement cells, IQAC and Women\'s Development Cells; final-year students'),
}


def _load_testimonials():
    import importlib.util as u
    sp = u.spec_from_file_location('build_testimonials', os.path.join(os.path.dirname(os.path.abspath(__file__)), 'build_testimonials.py'))
    m = u.module_from_spec(sp); sp.loader.exec_module(m); return m


def crumbs(*items):
    return {'@type': 'BreadcrumbList', 'itemListElement': [
        {'@type': 'ListItem', 'position': i + 1, 'name': n, 'item': u} for i, (n, u) in enumerate(items)]}


PAGES = {
    'index.html': dict(
        path='/', title='WENA | Financial Wellness & Literacy Workshops for Women in India',
        desc='WENA (Wellness Education Network & Alliance) runs sponsored financial wellness and financial literacy workshops for corporates, schools, colleges and universities across India, teaching women to plan their own finances.',
        graph=[ORG, FOUNDER, WEBSITE, BOOK]),
    'programs.html': dict(
        path='/programs.html', title='Financial Wellness Programs for Corporates, Schools & Colleges | WENA',
        desc='Five financial wellness programs for women at corporates, schools, colleges and universities, MSMEs and communities across India: 45–60 minute sponsored sessions for groups of 30+.',
        graph=[{'@type': 'ItemList', 'name': 'WENA financial wellness programs', 'itemListElement': [
            {'@type': 'ListItem', 'position': i + 1, 'item': {
                '@type': 'Service', 'name': n, 'serviceType': 'Financial wellness education',
                'audience': {'@type': 'Audience', 'audienceType': a}, 'provider': ORG_REF,
                'areaServed': {'@type': 'Country', 'name': 'India'}, 'url': f'{SITE}/programs.html#{k}'}}
            for i, (k, n, a) in enumerate(PROGRAMS)]},
            crumbs(('Home', SITE + '/'), ('Programs', SITE + '/programs.html'))]),
    'store.html': dict(
        path='/store.html', title='Financial Planners, Trackers & Wellness Kits | WENA Store',
        desc='Budget planners, expense trackers, fraud and tax checklists, and corporate wellness kits that help you act on what you learn in WENA sessions.',
        graph=[{'@type': 'CollectionPage', 'name': 'WENA Store', 'url': SITE + '/store.html', 'isPartOf': {'@id': SITE + '/#website'},
                'about': 'Financial wellness planners, trackers, checklists and kits'},
               crumbs(('Home', SITE + '/'), ('Store', SITE + '/store.html'))]),
    'resources.html': dict(
        path='/resources.html', title='Financial Wellness Resources for Women | WENA',
        desc='Guides, the WENA WhatsApp circle, the Money Health Check, the book Start Small, Grow Big, planners and an expert circle to help women keep going after a session.',
        graph=[{'@type': 'CollectionPage', 'name': 'WENA Resources', 'url': SITE + '/resources.html', 'isPartOf': {'@id': SITE + '/#website'},
                'about': 'Financial wellness guides, tools and community for women'},
               crumbs(('Home', SITE + '/'), ('Resources', SITE + '/resources.html'))]),
    'financial-wellness-pulse-check.html': dict(
        path='/financial-wellness-pulse-check.html', title='Financial Wellness Pulse Check: 3-Minute Self-Check | WENA',
        desc='A 3-minute financial wellness self-check for women in India: 14 questions on cash flow, debt, insurance and nominations, with a live wellness dial and a printable snapshot. No sign-up; answers stay in your browser.',
        graph=[{'@type': 'WebApplication', 'name': 'Financial Wellness Pulse Check', 'url': SITE + '/financial-wellness-pulse-check.html',
                'applicationCategory': 'EducationalApplication', 'operatingSystem': 'Any', 'isAccessibleForFree': True,
                'publisher': ORG_REF, 'inLanguage': 'en-IN',
                'description': 'A 14-question educational self-assessment of financial wellness: cash flow, debt, protection and legacy planning.'},
               crumbs(('Home', SITE + '/'), ('Resources', SITE + '/resources.html'), ('Pulse Check', SITE + '/financial-wellness-pulse-check.html'))]),
    'goal-sip-planner.html': dict(
        path='/goal-sip-planner.html', title='Goal-First SIP Planner: Inflation-Adjusted Goal Calculator | WENA',
        desc='Plan a life goal the right way: adjust today\'s cost for inflation, subtract what your existing savings will grow into, and see the monthly SIP needed. An educational planner from WENA, no product pitches.',
        graph=[{'@type': 'WebApplication', 'name': 'Goal-First SIP Planner', 'url': SITE + '/goal-sip-planner.html',
                'applicationCategory': 'FinanceApplication', 'operatingSystem': 'Any', 'isAccessibleForFree': True,
                'publisher': ORG_REF, 'inLanguage': 'en-IN',
                'description': 'An educational goal-based SIP calculator that adjusts goal cost for inflation and accounts for existing savings.'},
               crumbs(('Home', SITE + '/'), ('Resources', SITE + '/resources.html'), ('SIP Planner', SITE + '/goal-sip-planner.html'))]),
    'partners.html': dict(
        path='/partners.html', title='Financial Implementation Partners in India | WENA',
        desc='After a WENA session, get help from vetted CAs, SEBI-registered advisers, IRDAI-licensed advisors and advocates. WENA takes no referral fees.',
        graph=[{'@type': 'Service', 'name': 'WENA Implementation Partners', 'serviceType': 'Referral to vetted financial professionals',
                'provider': ORG_REF, 'areaServed': {'@type': 'Country', 'name': 'India'}, 'url': SITE + '/partners.html'},
               crumbs(('Home', SITE + '/'), ('Implementation Partners', SITE + '/partners.html'))]),
    'blog.html': dict(
        path='/blog.html', title='Budgeting, Saving & Investing Blog | WENA',
        desc='Practical, education-only guides on budgeting, saving, PPF, mutual funds and salary planning for people across India, from WENA.',
        graph=None),  # filled with Blog + posts at build time
    'privacy.html': dict(
        path='/privacy.html', title='Privacy Policy | WENA',
        desc='How WENA (Wellness Education Network & Alliance) collects, uses and protects information on wena.co.in, including cookies and Google AdSense advertising.',
        graph=[crumbs(('Home', SITE + '/'), ('Privacy Policy', SITE + '/privacy.html'))]),
    'course.html': dict(
        path='/course.html', title='Video Course & Book | WENA', desc='WENA video course and the book Start Small, Grow Big.',
        graph=None, robots='noindex, follow'),
    'article.html': dict(
        path='/blog.html', title='Article | WENA Blog', desc='Financial wellness article from the WENA blog.',
        graph=None, robots='noindex, follow', canonical=False),
}

for _d in LANDING:
    _m = LANDING_SEO[_d['file']]
    _url = f"{SITE}/{_d['file']}"
    PAGES[_d['file']] = dict(path='/' + _d['file'], title=_m['title'], desc=_m['desc'], graph=[
        {'@type': 'Service', '@id': _url + '#service', 'name': _m['service'], 'serviceType': 'Financial wellness education',
         'description': _m['desc'], 'provider': ORG_REF, 'url': _url,
         'audience': {'@type': 'Audience', 'audienceType': _m['audience']},
         'areaServed': {'@type': 'Country', 'name': 'India'}, 'availableLanguage': ['English', 'Hindi']},
        {'@type': 'FAQPage', '@id': _url + '#faq', 'mainEntity': _bl.faq_graph(_d)},
        crumbs(('Home', SITE + '/'), ('Programs', SITE + '/programs.html'), (_d['crumb'], _url))])


_bt = _load_testimonials()
for _t in _bt.TESTIMONIALS:
    PAGES[_t['slug'] + '.html'] = _bt.seo(_t)


def esc(s):
    return html.escape(s, quote=True)


def head_block(title, desc, url, og_type='website', image=OG_IMAGE, robots='index, follow, max-image-preview:large',
               graph=None, canonical=True, prefix='', extra=''):
    ld = ''
    if graph:
        data = {'@context': 'https://schema.org', '@graph': graph}
        ld = '<script type="application/ld+json">\n' + json.dumps(data, ensure_ascii=False, indent=1).replace('</', '<\\/') + '\n</script>\n'
    can = f'<link rel="canonical" href="{esc(url)}">\n' if canonical else ''
    return (f'{START}\n<title>{esc(title)}</title>\n'
            f'<meta name="description" content="{esc(desc)}">\n'
            f'<meta name="robots" content="{robots}">\n{can}'
            f'<meta name="theme-color" content="#0B2D4A">\n'
            f'<link rel="icon" href="{prefix}assets/favicon.ico" sizes="any">\n'
            f'<link rel="icon" type="image/png" href="{prefix}assets/favicon-48.png" sizes="48x48">\n'
            f'<link rel="apple-touch-icon" href="{prefix}assets/apple-touch-icon.png">\n'
            f'<meta property="og:type" content="{og_type}">\n'
            f'<meta property="og:site_name" content="WENA - {esc(FULL)}">\n'
            f'<meta property="og:locale" content="en_IN">\n'
            f'<meta property="og:title" content="{esc(title)}">\n'
            f'<meta property="og:description" content="{esc(desc)}">\n'
            f'<meta property="og:url" content="{esc(url)}">\n'
            f'<meta property="og:image" content="{esc(image)}">\n'
            f'<meta name="twitter:card" content="summary_large_image">\n'
            f'<meta name="twitter:title" content="{esc(title)}">\n'
            f'<meta name="twitter:description" content="{esc(desc)}">\n'
            f'<meta name="twitter:image" content="{esc(image)}">\n'
            f'{extra}{ld}{END}')


STRIP = [r'<title[^>]*>.*?</title>\s*', r'<meta\s+name="(description|robots|theme-color|twitter:[^"]*)"[^>]*>\s*',
         r'<meta\s+property="og:[^"]*"[^>]*>\s*', r'<link\s+rel="(canonical|icon|apple-touch-icon|shortcut icon)"[^>]*>\s*',
         r'<script type="application/ld\+json">.*?</script>\s*']


def set_head(src, block):
    if START in src:
        return re.sub(re.escape(START) + '.*?' + re.escape(END), lambda m: block, src, flags=re.S)
    head = re.search(r'<head>(.*?)</head>', src, re.S)
    h = head.group(1)
    for p in STRIP:
        h = re.sub(p, '', h, flags=re.S | re.I)
    h = re.sub(r'(<meta name="viewport"[^>]*>\s*)', lambda m: m.group(1) + block + '\n', h, count=1)
    return src[:head.start(1)] + h + src[head.end(1):]


# ---------------------------------------------------------------- blog
def parse_md(raw):
    m = re.match(r'^---\s*\n(.*?)\n---\s*\n?(.*)$', raw, re.S)
    meta, body = {}, raw
    if m:
        body = m.group(2)
        for line in m.group(1).splitlines():
            if ':' in line:
                k, v = line.split(':', 1)
                v = v.strip()
                if len(v) >= 2 and v[0] == v[-1] and v[0] in '\'"':
                    v = v[1:-1].replace("''", "'")
                meta[k.strip()] = v
    return meta, body.strip()


def parse_date(s):
    for fmt in ('%Y-%m-%dT%H:%M:%S', '%Y-%m-%dT%H:%M', '%Y-%m-%d'):
        try:
            return dt.datetime.strptime(s[:19], fmt)
        except (ValueError, TypeError):
            pass
    return dt.datetime(2026, 1, 1)


def img_url(p):
    if not p:
        return ''
    if p.startswith('http'):
        return p
    return SITE + urllib.parse.quote('/' + p.lstrip('/'))


def git_date(rel):
    """Last commit time of a file, in IST, so dates are stable across checkouts."""
    import subprocess
    try:
        out = subprocess.run(['git', 'log', '-1', '--format=%ct', '--', rel], cwd=ROOT,
                             capture_output=True, text=True).stdout.strip()
        if out:
            return dt.datetime.utcfromtimestamp(int(out)) + dt.timedelta(hours=5, minutes=30)
    except Exception:
        pass
    return None


def rel_img(p, prefix=''):
    if not p or p.startswith('http'):
        return p
    return prefix + urllib.parse.quote(p.lstrip('/'))


def load_posts():
    d = os.path.join(ROOT, 'content', 'blog')
    posts = []
    for fn in sorted(os.listdir(d)):
        if not fn.endswith('.md'):
            continue
        raw = open(os.path.join(d, fn), encoding='utf-8').read()
        meta, body = parse_md(raw)
        slug = fn[:-3]
        date = parse_date(meta.get('date', ''))
        modified = git_date(os.path.join('content', 'blog', fn)) or date
        posts.append(dict(slug=slug, title=meta.get('title', slug.replace('-', ' ').title()),
                          excerpt=meta.get('excerpt') or meta.get('summary') or '', image=meta.get('image', ''),
                          date=date, modified=max(date, modified), body=body))
    posts.sort(key=lambda p: p['date'], reverse=True)
    return posts


def blog_strip_html(posts):
    """Auto-scrolling strip of blog cards (thumbnail + title) for the home and resources pages."""
    def card(p, hidden):
        url = f"blog/{urllib.parse.quote(p['slug'])}.html"
        img = rel_img(p['image']) if p['image'] else 'assets/og-image.jpg'
        ah = ' aria-hidden="true" tabindex="-1"' if hidden else ''
        alt = '' if hidden else esc(p['title'])
        return (f'<a class="blog-card-s" href="{url}"{ah}><span class="bcs-img"><img src="{esc(img)}" alt="{alt}" loading="lazy"></span>'
                f'<span class="bcs-body"><span class="bcs-date">{p["date"].strftime("%b %Y")}</span>'
                f'<span class="bcs-title">{esc(p["title"])}</span><span class="bcs-more">Read article →</span></span></a>')
    items = posts[:30]
    track = ''.join(card(p, False) for p in items) + ''.join(card(p, True) for p in items)
    return f'<div class="blog-strip"><div class="blog-track">{track}</div></div>'


ARTICLE_CSS = open(os.path.join(ROOT, 'tools', 'article.css'), encoding='utf-8').read() if os.path.exists(os.path.join(ROOT, 'tools', 'article.css')) else ''


def post_page(p, posts):
    url = f"{SITE}/blog/{urllib.parse.quote(p['slug'])}.html"
    image = img_url(p['image']) or OG_IMAGE
    desc = p['excerpt'][:300] or p['title']
    body_html = markdown.markdown(p['body'], extensions=['extra', 'sane_lists'])
    words = len(re.sub('<[^>]+>', ' ', body_html).split())
    graph = [{'@type': 'BlogPosting', 'headline': p['title'][:110], 'description': desc, 'image': image,
              'datePublished': p['date'].strftime('%Y-%m-%dT%H:%M:%S+05:30'),
              'dateModified': p['modified'].strftime('%Y-%m-%dT%H:%M:%S+05:30'),
              'author': {'@type': 'Person', 'name': 'Nitu Sharma', 'url': SITE + '/#founder'},
              'publisher': {'@type': 'Organization', 'name': 'WENA', 'logo': {'@type': 'ImageObject', 'url': LOGO}},
              'mainEntityOfPage': url, 'inLanguage': 'en-IN', 'wordCount': words},
             crumbs(('Home', SITE + '/'), ('Blog', SITE + '/blog.html'), (p['title'], url))]
    extra = (f'<meta property="article:published_time" content="{p["date"].strftime("%Y-%m-%dT%H:%M:%S+05:30")}">\n'
             f'<meta property="article:modified_time" content="{p["modified"].strftime("%Y-%m-%dT%H:%M:%S+05:30")}">\n'
             f'<meta property="article:author" content="Nitu Sharma">\n')
    head = head_block(f"{p['title']} | WENA", desc, url, 'article', image, graph=graph, prefix='../', extra=extra)
    others = [o for o in posts if o['slug'] != p['slug']][:3]
    more = ''.join(f'<li><a href="{esc(urllib.parse.quote(o["slug"]))}.html">{esc(o["title"])}</a></li>' for o in others)
    cover = (f'<div class="art-cover"><img src="{esc(rel_img(p["image"], "../"))}" alt="{esc(p["title"])}" fetchpriority="high"></div>'
             if p['image'] else '')
    return f'''<!DOCTYPE html>
<html lang="en-IN">
<head>
{GA_TAG}
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
{head}
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Poppins:wght@600;700;800&amp;family=Inter:wght@400;500;600;700&amp;display=swap" rel="stylesheet">
<style>{ARTICLE_CSS}</style>
{ADSENSE}
</head>
<body>
<header>
  <div class="container wide">
    <a href="../index.html" class="logo"><img src="../assets/logo-360.png" alt="WENA logo" width="78" height="52"><span>{esc(FULL)}</span></a>
    <nav aria-label="Main"><a href="../index.html">Home</a><a href="../programs.html">Programs</a><a href="../resources.html">Resources</a><a href="../blog.html">Blog</a><a href="../index.html#contact">Contact</a></nav>
  </div>
</header>
<main class="container">
  <nav class="crumbs" aria-label="Breadcrumb"><a href="../index.html">Home</a> › <a href="../blog.html">Blog</a> › <span>{esc(p['title'])}</span></nav>
  <article>
    <header class="art-head">
      <time class="art-date" datetime="{p['date'].strftime('%Y-%m-%d')}">{p['date'].strftime('%B %Y')}</time>
      <h1>{esc(p['title'])}</h1>
      <p class="byline">By Nitu Sharma, Founder, WENA</p>
    </header>
    {cover}
    <div class="art-body">{body_html}</div>
  </article>
  <aside class="cta">
    <h2>Bring this to your team</h2>
    <p>WENA runs sponsored educational financial awareness sessions for workplaces, colleges, business groups and communities (30+ participants).</p>
    <a class="btn" href="../index.html#contact">Request a session</a>
    <p class="for-orgs">For organisations: <a href="../financial-wellness-for-employees.html">Corporate HR</a> · <a href="../financial-literacy-for-schools.html">Schools</a> · <a href="../financial-literacy-for-colleges.html">Colleges &amp; universities</a></p>
  </aside>
  {f'<section class="more"><h2>More from the WENA blog</h2><ul>{more}</ul></section>' if more else ''}
  <p class="disclaimer">This article is for education only and is not investment, tax or legal advice.</p>
</main>
<footer>© {dt.date.today().year} WENA - {esc(FULL)} · Spreading Financial Wellness across India · <a href="mailto:reachout@wena.co.in">reachout@wena.co.in</a> · <a href="../privacy.html">Privacy Policy</a></footer>
</body>
</html>
'''


def blog_list_html(posts):
    cards = []
    for p in posts:
        img = (f'<img src="{esc(rel_img(p["image"]))}" alt="{esc(p["title"])}" loading="lazy">' if p['image']
               else '<i class="fa-solid fa-book-open"></i>')
        cards.append(f'''<a href="blog/{esc(urllib.parse.quote(p['slug']))}.html" class="blog-card">
        <div class="img-wrap">{img}</div>
        <div class="blog-body">
          <div class="blog-date">{p['date'].strftime('%B %Y')}</div>
          <h3>{esc(p['title'])}</h3>
          <p>{esc(p['excerpt'])}</p>
          <span class="blog-read">Read Article <i class="fa-solid fa-arrow-right"></i></span>
        </div>
      </a>''')
    return '\n'.join(cards)


def write(path, text):
    full = os.path.join(ROOT, path)
    os.makedirs(os.path.dirname(full), exist_ok=True)
    old = open(full, encoding='utf-8').read() if os.path.exists(full) else None
    if old != text:
        open(full, 'w', encoding='utf-8').write(text)
        print('wrote', path)


def main(pages=False):
    posts = load_posts()
    # static post pages
    os.makedirs(os.path.join(ROOT, 'blog'), exist_ok=True)
    live = set()
    for p in posts:
        live.add(p['slug'] + '.html')
        write(f"blog/{p['slug']}.html", post_page(p, posts))
    for fn in os.listdir(os.path.join(ROOT, 'blog')):
        if fn.endswith('.html') and fn not in live:
            os.remove(os.path.join(ROOT, 'blog', fn)); print('removed blog/' + fn)
    # retired articles: keep the old URL alive as a redirect to the blog index
    for slug in RETIRED:
        write(f"blog/{slug}.html", '<!DOCTYPE html><html lang="en"><head><meta charset="utf-8">'
              '<title>Article moved | WENA</title><meta name="robots" content="noindex, follow">'
              f'<link rel="canonical" href="{SITE}/blog.html">'
              '<meta http-equiv="refresh" content="0; url=../blog.html">'
              '<script>location.replace("../blog.html")</script></head>'
              '<body><p>This article has been removed. <a href="../blog.html">See all WENA articles</a>.</p></body></html>')

    # blog.html: schema + pre-rendered list
    PAGES['blog.html']['graph'] = [
        {'@type': 'Blog', '@id': SITE + '/blog.html#blog', 'name': 'WENA Blog', 'url': SITE + '/blog.html', 'publisher': ORG_REF,
         'inLanguage': 'en-IN', 'blogPost': [{'@type': 'BlogPosting', 'headline': p['title'][:110],
                                              'url': f"{SITE}/blog/{urllib.parse.quote(p['slug'])}.html",
                                              'datePublished': p['date'].strftime('%Y-%m-%d')} for p in posts]},
        crumbs(('Home', SITE + '/'), ('Blog', SITE + '/blog.html'))]
    targets = PAGES if pages else {'blog.html': PAGES['blog.html']}
    for fn, cfg in targets.items():
        src = open(os.path.join(ROOT, fn), encoding='utf-8').read()
        block = head_block(cfg['title'], cfg['desc'], SITE + cfg['path'], graph=cfg['graph'], image=cfg.get('image', OG_IMAGE),
                           robots=cfg.get('robots', 'index, follow, max-image-preview:large'), canonical=cfg.get('canonical', True))
        out = set_head(src, block)
        out = re.sub(r'<html lang="en">', '<html lang="en-IN">', out, count=1)
        if fn == 'blog.html':
            out = re.sub(r'(<!-- BLOG-LIST:START -->).*?(<!-- BLOG-LIST:END -->)',
                         lambda m: m.group(1) + '\n' + blog_list_html(posts) + '\n' + m.group(2), out, flags=re.S)
        write(fn, out)

    # auto-scrolling blog strip on the home and resources pages
    for fn in ('index.html', 'resources.html'):
        fp = os.path.join(ROOT, fn)
        if os.path.exists(fp):
            src = open(fp, encoding='utf-8').read()
            out = re.sub(r'(<!-- BLOG-STRIP:START -->).*?(<!-- BLOG-STRIP:END -->)',
                         lambda m: m.group(1) + blog_strip_html(posts) + m.group(2), src, flags=re.S)
            if out != src:
                write(fn, out)

    # sitemap
    today = dt.date.today().isoformat()
    urls = [('/', today, '1.0'), ('/programs.html', today, '0.9'), ('/financial-wellness-for-employees.html', today, '0.9'),
            ('/financial-literacy-for-schools.html', today, '0.9'), ('/financial-literacy-for-colleges.html', today, '0.9'), ('/resources.html', today, '0.8'), ('/financial-wellness-pulse-check.html', today, '0.8'), ('/goal-sip-planner.html', today, '0.8'), ('/testimonial-kk-hospital.html', today, '0.5'), ('/store.html', today, '0.5'),
            ('/partners.html', today, '0.7'), ('/blog.html', posts[0]['modified'].date().isoformat() if posts else today, '0.8'),
            ('/privacy.html', today, '0.2')]
    urls += [(f"/blog/{urllib.parse.quote(p['slug'])}.html", p['modified'].date().isoformat(), '0.6') for p in posts]
    sm = ['<?xml version="1.0" encoding="UTF-8"?>', '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">']
    old = open(os.path.join(ROOT, 'sitemap.xml')).read() if os.path.exists(os.path.join(ROOT, 'sitemap.xml')) else ''
    for path, lm, pr in urls:
        prev = re.search(re.escape(f'<loc>{SITE}{path}</loc>') + r'<lastmod>([^<]+)</lastmod>', old)
        if prev and not path.startswith('/blog'):
            lm = prev.group(1)  # keep stable dates for pages so the file only changes when content does
        sm.append(f'  <url><loc>{SITE}{path}</loc><lastmod>{lm}</lastmod><priority>{pr}</priority></url>')
    sm.append('</urlset>')
    write('sitemap.xml', '\n'.join(sm) + '\n')


if __name__ == '__main__':
    main(pages='--pages' in sys.argv)
