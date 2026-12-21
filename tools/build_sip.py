#!/usr/bin/env python3
"""Builds goal-sip-planner.html from tools/sip/sip-src.html.

Wraps the self-contained planner in the site shell (head, header, footer from
resources.html), scopes its CSS under #sip, re-themes it to WENA colours and
applies WENA wording rules.

  python3 tools/build_sip.py && python3 tools/build_seo.py --pages
"""
import os, re

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SRC = os.path.join(ROOT, 'tools', 'sip', 'sip-src.html')
OUT = os.path.join(ROOT, 'goal-sip-planner.html')

WORDING = [
    ('WENA Goal-First SIP Planner · Educational Mock', 'WENA Goal-First SIP Planner · Educational tool'),
    ('This portal teaches one simple habit', 'This planner teaches one simple habit'),
    ('How many years until you need the money.', 'How many years until you need it.'),
    ('WENA Educational Awareness Mock · Unbiased math only (no product pitches).',
     'WENA educational awareness tool · Unbiased maths only, no product pitches.'),
    ('Illustrative estimates only—not personalized investment advice.',
     'Illustrative estimates only, not personalised investment advice. WENA teaches you to plan for yourself; it does not sell or recommend financial products.'),
    ('Novice Takeaway · Why This Order Matters', 'Key takeaway · Why this order matters'),
]

THEME = {
    '--navy: #0f2342;': '--navy: #0B2D4A;',
    '--blue: #1d5fd6;': '--blue: #B35F00;',
    '--sky: #eff6ff;': '--sky: #FFF4E5;',
    '--ink: #1e293b;': '--ink: #1C1C1E;',
    '--muted: #64748b;': '--muted: #5C5C63;',
    '--line: #dbe4f0;': '--line: #E8ECF1;',
}

RENAME = [('wrap', 'sp-wrap'), ('eyebrow', 'sp-eyebrow'), ('note', 'sp-note'), ('lead', 'sp-lead'),
          ('panel', 'sp-panel'), ('tiles', 'sp-tiles'), ('tile', 'sp-tile'), ('tag', 'sp-tag'),
          ('hint', 'sp-hint')]

CTA = '''
    <section class="sp-cta">
      <div>
        <strong>Want your team to learn goal-first planning together?</strong>
        <p>WENA runs sponsored financial wellness sessions (45–60 minutes, groups of 30+) for corporates, schools, colleges and communities, delivered by our network of SEBI-certified trainers across India.</p>
      </div>
      <div class="sp-cta-actions">
        <a class="sp-btn sp-btn-accent" href="financial-wellness-for-employees.html">Request a session for your team</a>
        <a class="sp-btn sp-btn-ghost" href="financial-wellness-pulse-check.html">Take the Pulse Check</a>
      </div>
    </section>
'''


def prefix(sel):
    out = []
    for s in sel.split(','):
        s = s.strip()
        if not s:
            continue
        out.append('#sip' if s in (':root', 'body') else '#sip *' if s == '*' else '#sip ' + s)
    return ', '.join(out)


def scope_css(css):
    lines = []
    for line in css.split('\n'):
        st = line.strip()
        ind = line[:len(line) - len(line.lstrip())]
        m = re.match(r'^(@media[^{]*\{)\s*(.*)\}\s*$', st)
        if m:  # one-line media query holding one-line rules
            inner = re.sub(r'([^{}]+)\{([^{}]*)\}', lambda r: ' ' + prefix(r.group(1)) + ' {' + r.group(2) + '}', m.group(2))
            lines.append(ind + m.group(1) + inner + ' }')
        elif re.match(r'^[^@{}][^{}]*\{[^{}]*\}\s*$', st):
            sel, rest = st.split('{', 1)
            lines.append(ind + prefix(sel) + ' {' + rest)
        elif st.endswith('{') and not st.startswith('@'):
            lines.append(ind + prefix(st[:-1]) + ' {')
        else:
            lines.append(line)
    return '\n'.join(lines)


def rename_classes(text, in_css):
    for a, b in RENAME:
        if in_css:
            text = re.sub(r'\.' + a + r'(?![\w-])', '.' + b, text)
        else:
            text = re.sub(r'(class="(?:[^"]*\s)?)' + a + r'(?=[\s"])', lambda m: m.group(1) + b, text)
    return text


def main():
    src = open(SRC, encoding='utf-8').read()
    for a, b in WORDING:
        assert a in src, a
        src = src.replace(a, b)

    css = re.search(r'<style>(.*?)</style>', src, re.S).group(1)
    main_html = re.search(r'<main class="wrap">(.*?)</main>', src, re.S).group(1)
    js = re.search(r'<script>(.*?)</script>', src, re.S).group(1)

    for a, b in THEME.items():
        assert a in css, a
        css = css.replace(a, b)
    css = re.sub(r'\n    \.nav \{.*?\n    \.cta-btn \{.*?\n    \}\n', '\n', css, count=1, flags=re.S)  # own nav dropped
    css = css.replace('body { background: #f4f7fb; color: var(--ink); }',
                      'body { background: #FBF8F3; color: var(--ink); }')
    css = css.replace('* { box-sizing: border-box; margin: 0; padding: 0; font-family: Inter, system-ui, -apple-system, sans-serif; }',
                      '* { box-sizing: border-box; margin: 0; padding: 0; font-family: Inter, system-ui, -apple-system, sans-serif; }\n    h1 { font-family: Poppins, Inter, sans-serif !important; }')
    css = css.replace('.wrap { max-width: 1100px; margin: 26px auto; padding: 0 18px 56px; }',
                      '.wrap { max-width: 1100px; margin: 0 auto; padding: 32px 18px 64px; }')
    css = css.replace('#needle { transform-origin: 120px 124px;', '#needle { transform-box: view-box; transform-origin: 120px 124px;')
    css = css.replace('#bfdbfe', '#F7D9AE')
    css = rename_classes(css, True)
    css += '''
    .xp-chip { background: var(--sky); color: var(--blue); border: 1px solid #F7D9AE; padding: 7px 12px; border-radius: 999px; font-size: 12px; font-weight: 700; white-space: nowrap; }
    @media (max-width: 900px) {
      section.hero-card { padding: 22px 18px !important; }
      section.grid-2 { padding: 0 !important; }
      section.takeaway-bar { padding: 16px 18px !important; }
      section.sp-cta { padding: 20px 18px !important; }
      h1 { font-size: 24px !important; }
    }
    .sp-hero-top { display: flex; justify-content: space-between; align-items: flex-start; gap: 12px; flex-wrap: wrap; }
    .sp-cta { margin-top: 18px; background: #0B2D4A; color: #FFFFFF; border-radius: 16px; padding: 20px 22px; display: flex; flex-wrap: wrap; gap: 16px; align-items: center; justify-content: space-between; }
    .sp-cta strong { display: block; font-family: Poppins, Inter, sans-serif; font-size: 16px; margin-bottom: 4px; }
    .sp-cta p { font-size: 13px; color: #C8D7E6; max-width: 70ch; }
    .sp-cta-actions { display: flex; flex-wrap: wrap; gap: 10px; }
    .sp-btn { display: inline-block; padding: 11px 18px; border-radius: 999px; font-size: 13px; font-weight: 700; text-decoration: none; }
    .sp-btn-accent { background: #F39019; color: #0B2D4A; }
    .sp-btn-ghost { border: 1px solid rgba(255,255,255,.5); color: #FFFFFF; }
    h1 { font-size: 28px !important; }
    .sp-tiles { grid-template-columns: 1fr 1fr; }
    @media (prefers-reduced-motion: reduce) { #needle { transition: none; } }
'''
    css = scope_css(css)

    # markup: goal counter moves into the hero; needle driven by CSS transform so it animates
    main_html = rename_classes(main_html, False)
    main_html = main_html.replace('<div class="sp-eyebrow">WENA Goal-First SIP Planner · Educational tool</div>',
                                  '<div class="sp-hero-top"><div class="sp-eyebrow">WENA Goal-First SIP Planner · Educational tool</div><span class="xp-chip" id="xpChip">Goals Explored: 1/4</span></div>', 1)
    main_html = main_html.replace('<g id="needle" transform="rotate(-45)">', '<g id="needle" style="transform: rotate(-45deg)">')
    main_html = main_html.replace('''    <div class="footer-note">''', CTA + '''
    <div class="footer-note">''', 1)
    main_html = main_html.replace('<button class="goal-pill', '<button type="button" class="goal-pill')
    js = js.replace('document.getElementById("needle").setAttribute("transform", `rotate(${deg})`);',
                    'document.getElementById("needle").style.transform = `rotate(${deg}deg)`;')
    js = js.replace('document.getElementById("tiles")', 'document.getElementById("tiles")')
    js = rename_classes(js, False)
    assert 'style.transform' in js

    page = open(os.path.join(ROOT, 'resources.html'), encoding='utf-8').read()
    top = page[:page.index('</header>') + len('</header>')]
    foot = page[page.index('<footer'):]
    top = top.replace('<a href="resources.html" aria-current="page" style="color: #0B2D4A; font-weight: 600; text-decoration: none">Resources</a>',
                      '<a href="resources.html" style="color: #1C1C1E; text-decoration: none">Resources</a>')
    top = top.replace('</head>', '  <style>' + css + '  </style>\n</head>', 1)

    out = top + '\n<div id="sip">\n  <main class="sp-wrap">' + main_html.rstrip() + '\n  </main>\n</div>\n<script>' + js + '</script>\n' + foot
    old = open(OUT, encoding='utf-8').read() if os.path.exists(OUT) else ''
    m = re.search(r'<!-- SEO:START -->.*?<!-- SEO:END -->', old, re.S)
    if m:
        out = re.sub(r'<!-- SEO:START -->.*?<!-- SEO:END -->', lambda _: m.group(0), out, count=1, flags=re.S)
    open(OUT, 'w', encoding='utf-8').write(out)
    print('wrote', os.path.basename(OUT))


if __name__ == '__main__':
    main()
