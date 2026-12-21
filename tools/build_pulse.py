#!/usr/bin/env python3
"""Builds financial-wellness-pulse-check.html from tools/pulse/pulse-src.html.

Wraps the self-contained quiz in the site shell (head, header, footer copied from
resources.html), scopes its CSS under #pulse so it cannot clash with site.css,
re-themes it to WENA colours and applies WENA wording rules.

  python3 tools/build_pulse.py && python3 tools/build_seo.py --pages
"""
import os, re

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SRC = os.path.join(ROOT, 'tools', 'pulse', 'pulse-src.html')
OUT = os.path.join(ROOT, 'financial-wellness-pulse-check.html')

# WENA wording: no "money" / "wealth" in WENA copy
WORDING = [
    ('3-Minute Interactive Money Checkup', '3-minute interactive financial checkup'),
    ('everyday money decisions', 'everyday spending decisions'),
    ('control over where your money goes', 'control over where your income goes'),
    ('silent money leaks', 'silent spending leaks'),
    ('saves you money.', 'saves you interest.'),
    ('know where your money and accounts live?', 'know where your accounts and investments are held?'),
    ("'money map'", "'financial map'"),
    ('Calm Money Master', 'Financial Calm Champion'),
    ('No jargon, no sign-ups, and no product pitches.', 'By WENA. No jargon, no sign-ups and no product pitches.'),
]

THEME = {
    '--bg: #f1f6f5;': '--bg: #FBF8F3;',
    '--text: #162625;': '--text: #1C1C1E;',
    '--muted: #5a6e6c;': '--muted: #5C5C63;',
    '--primary: #0f766e;': '--primary: #0B2D4A;',
    '--primary-hover: #0d5e58;': '--primary-hover: #12405F;',
    '--primary-soft: #e6f4f2;': '--primary-soft: #EAF1F7;',
    '--accent: #0ea5a0;': '--accent: #F39019;',
    '--border: #d9e4e2;': '--border: #E8ECF1;',
}

CTA = '''
      <div class="pc-cta">
        <strong>Want your team or students to go through this together?</strong>
        <p>WENA runs sponsored financial wellness sessions (45–60 minutes, groups of 30+) for corporates, schools, colleges and communities, delivered by our network of SEBI-certified trainers across India. Education only: no products, no selling.</p>
        <div class="pc-cta-actions">
          <a class="pc-btn pc-btn-accent" href="index.html#invite">Request sponsorship</a>
          <a class="pc-btn pc-btn-secondary" href="programs.html">Explore programs</a>
        </div>
      </div>
'''


def scope_css(css):
    """Prefix every selector with #pulse (line-based: the source CSS is one selector list per line)."""
    out = []
    for line in css.split('\n'):
        st = line.strip()
        if st.endswith('{') and not st.startswith('@') and not re.match(r'^[\d.]+%', st) and st not in ('from {', 'to {'):
            sel = st[:-1].strip()
            if '{' in sel:  # one-line rule like ".a { x: y; }" handled below
                out.append(line); continue
            new = []
            for s2 in sel.split(','):
                s2 = s2.strip()
                new.append('#pulse' if s2 in (':root', 'body') else '#pulse *' if s2 == '*' else '#pulse ' + s2)
            out.append(line[:len(line) - len(line.lstrip())] + ', '.join(new) + ' {')
        elif re.match(r'^[^@{}%][^{}]*\{[^{}]*\}\s*$', st) and not re.match(r'^[\d.]+%', st):
            sel, rest = st.split('{', 1)
            new = []
            for s2 in sel.split(','):
                s2 = s2.strip()
                if s2 in ('header', 'footer'):  # print rule for site chrome stays global
                    new.append(s2)
                else:
                    new.append('#pulse' if s2 in (':root', 'body') else '#pulse ' + s2)
            out.append(line[:len(line) - len(line.lstrip())] + ', '.join(new) + ' {' + rest)
        else:
            out.append(line)
    return '\n'.join(out)


def main():
    src = open(SRC, encoding='utf-8').read()
    for a, b in WORDING:
        assert a in src, a
        src = src.replace(a, b)

    css = re.search(r'<style>(.*?)</style>', src, re.S).group(1)
    body = re.search(r'<body>(.*?)<script>', src, re.S).group(1)
    js = re.search(r'<script>(.*?)</script>', src, re.S).group(1)

    for a, b in THEME.items():
        assert a in css, a
        css = css.replace(a, b)
    # page-level rules become rules for the #pulse section
    css = re.sub(r'body \{.*?\n    \}', '''body {
      font-family: Inter, -apple-system, BlinkMacSystemFont, "Segoe UI", Roboto, Arial, sans-serif;
      background: radial-gradient(circle at top left, #EAF1F7 0%, #FBF8F3 55%, #FFFFFF 100%);
      color: var(--text);
      line-height: 1.5;
      display: flex;
      justify-content: center;
      padding: 40px 16px 56px;
    }''', css, count=1, flags=re.S)
    css = css.replace('.card::before', '.pc-card::before').replace('.card {', '.pc-card {').replace('.card {', '.pc-card {')
    css = css.replace('.btn-primary', '.pc-btn-primary').replace('.btn-secondary', '.pc-btn-secondary').replace('.btn {', '.pc-btn {')
    css = css.replace('@media print {\n      body { background: #ffffff; padding: 0; }',
                      '@media print {\n      body { background: #ffffff; padding: 0; }\n      header, footer, .pc-cta { display: none !important; }')
    css += '''
    h1 { font-family: Poppins, Inter, sans-serif; }
    .pc-btn { text-decoration: none; }
    .pc-btn-accent { background: #F39019; color: #0B2D4A; }
    .pc-btn-accent:hover { background: #F7A940; }
    .pc-cta { margin-top: 22px; background: #0B2D4A; color: #FFFFFF; border-radius: 14px; padding: 20px; text-align: left; }
    .pc-cta strong { display: block; font-size: 1.02rem; margin-bottom: 6px; font-family: Poppins, Inter, sans-serif; }
    .pc-cta p { font-size: 0.9rem; color: #C8D7E6; margin-bottom: 14px; }
    .pc-cta-actions { display: flex; flex-wrap: wrap; gap: 10px; }
    .dial-readout { margin-top: 6px !important; }
    @media (max-width: 900px) {
      h1 { font-size: 1.55rem !important; }
      h2.question-text { font-size: 1.1rem !important; }
      .report-section h2 { font-size: 1.02rem !important; }
      section.pc-card { padding: 22px 16px !important; }
    }
    .pc-brand { font-size: 0.8rem; color: var(--muted); text-align: center; margin-top: 10px; }
    @media (prefers-reduced-motion: reduce) { .dial-needle, .dial-needle.idle-sweep { animation: none; transition: none; } }
'''
    css = scope_css(css)

    # markup: renamed classes, shared gradient defs that never sit inside a hidden screen
    body = body.replace('class="card', 'class="pc-card').replace('btn btn-primary', 'pc-btn pc-btn-primary').replace('btn btn-secondary', 'pc-btn pc-btn-secondary')
    defs = re.search(r'<defs>.*?</defs>', body, re.S).group(0)
    body = body.replace(defs, '')
    body = body.replace('<div class="app-container">',
                        '<div class="app-container">\n    <svg width="0" height="0" style="position:absolute" aria-hidden="true" focusable="false">' + defs + '</svg>', 1)
    body = body.replace('<h1>Financial Wellness Pulse Check</h1>', '<h1>Financial Wellness Pulse Check</h1>')
    # CTA after the report actions; brand line under the intro disclaimer
    body = body.replace('''      <p class="disclaimer">
        This self-check is purely''', CTA + '''      <p class="disclaimer">
        This self-check is purely''', 1)
    body = body.replace('not personalized investment or legal advice.',
                        'not personalized investment or legal advice. WENA teaches you to plan for yourself; it does not sell or recommend financial products.')
    body = body.replace('<h2 id="question-text"', '<h2 id="question-text" aria-live="polite"')

    page = open(os.path.join(ROOT, 'resources.html'), encoding='utf-8').read()
    top = page[:page.index('</header>') + len('</header>')]
    foot = page[page.index('<footer'):]
    top = top.replace('<a href="resources.html" aria-current="page" style="color: #0B2D4A; font-weight: 600; text-decoration: none">Resources</a>',
                      '<a href="resources.html" style="color: #1C1C1E; text-decoration: none">Resources</a>')
    # drop resources-only inline styles; keep the shared head
    top = top.replace('</head>', '  <style>' + css + '  </style>\n</head>', 1)

    out = top + '\n<main id="pulse">' + body.rstrip() + '\n</main>\n<script>' + js + '</script>\n' + foot
    old = open(OUT, encoding='utf-8').read() if os.path.exists(OUT) else ''
    m = re.search(r'<!-- SEO:START -->.*?<!-- SEO:END -->', old, re.S)
    if m:
        out = re.sub(r'<!-- SEO:START -->.*?<!-- SEO:END -->', lambda _: m.group(0), out, count=1, flags=re.S)
    open(OUT, 'w', encoding='utf-8').write(out)
    print('wrote', os.path.basename(OUT))


if __name__ == '__main__':
    main()
