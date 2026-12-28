#!/usr/bin/env python3
"""Builds one shareable page per testimonial creative, e.g. wena.co.in/testimonial-kk-hospital.html.

Each page shows the creative (also used as the WhatsApp/LinkedIn link preview), the quote as text,
and buttons into the site. To add one: put the creative in assets/img/testimonials/, add an entry to
TESTIMONIALS, then run

  python3 tools/build_testimonials.py && python3 tools/build_seo.py --pages
"""
import html, os, re

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SITE = 'https://wena.co.in'
E = lambda s: html.escape(s, quote=True)

TESTIMONIALS = [
    dict(
        slug='testimonial-kk-hospital',
        org='KK Hospital, Delhi',
        name='Amit Gulati',
        role='HR Head, KK Hospital, Delhi',
        image='assets/img/testimonials/kk-hospital-amit-gulati.jpg',
        program='financial-wellness-for-employees.html',
        program_label='Financial wellness sessions for your team',
        quote=("The Financial Wellness Session conducted for our hospital staff and nursing team at KK Hospital was truly valuable. "
               "In just one session, our staff and nurses learned practical, easy-to-apply ways to save smarter and build long-term "
               "financial security through better investments — skills that matter just as much for those who spend their days caring "
               "for others. We're grateful for bringing this much-needed financial wellness awareness to our hospital staff and nurses."),
    ),
]


def seo(t):
    url = f"{SITE}/{t['slug']}.html"
    return dict(
        path=f"/{t['slug']}.html",
        title=f"{t['org']} on WENA's financial wellness session | WENA",
        desc=f"“{t['quote'][:150].rsplit(' ', 1)[0]}…” — {t['name']}, {t['role']}. WENA runs sponsored financial wellness sessions across India.",
        image=f"{SITE}/{t['image']}",
        graph=[{'@type': 'Review', 'name': f"{t['org']} on WENA's financial wellness session",
                'reviewBody': t['quote'], 'author': {'@type': 'Person', 'name': t['name'], 'jobTitle': t['role']},
                'itemReviewed': {'@id': SITE + '/#organization'}, 'url': url}],
    )


def page(t, top, foot):
    body = f'''
<main style="background: #FBF8F3; padding: 48px 0 72px">
  <div class="wrap" style="display: flex; flex-wrap: wrap; gap: 40px; align-items: center; justify-content: center">
    <img src="{t['image']}" alt="Testimonial from {E(t['name'])}, {E(t['role'])}" width="1080" height="1476"
         style="flex: 0 1 460px; width: 100%; max-width: 460px; height: auto; border-radius: 18px; box-shadow: 0 18px 48px rgba(11,45,74,.16)">
    <div style="flex: 1 1 420px; max-width: 560px; display: flex; flex-direction: column; gap: 16px; min-width: 0">
      <span style="font-size: 13px; font-weight: 600; letter-spacing: .14em; text-transform: uppercase; color: #9A5200">Client testimonial</span>
      <h1 style="font-size: 34px; line-height: 1.15">What {E(t['org'])} says about WENA</h1>
      <blockquote style="margin: 0; font-size: 17px; line-height: 1.7; color: #1C1C1E">“{E(t['quote'])}”</blockquote>
      <p style="font-size: 15px; color: #5C5C63"><strong style="color: #0B2D4A">{E(t['name'])}</strong> · {E(t['role'])}</p>
      <div style="display: flex; flex-wrap: wrap; gap: 12px; margin-top: 8px">
        <a href="{t['program']}" style="background: #F39019; color: #0B2D4A; padding: 14px 24px; border-radius: 999px; font-weight: 700; text-decoration: none">{E(t['program_label'])}</a>
        <a href="index.html" style="border: 1.5px solid #0B2D4A; color: #0B2D4A; padding: 12px 22px; border-radius: 999px; font-weight: 700; text-decoration: none">Visit wena.co.in</a>
      </div>
      <a href="index.html#impact" style="font-weight: 600; font-size: 15px">Read more testimonials →</a>
      <p style="font-size: 13px; color: #6B7280">WENA sessions are sponsored educational financial awareness sessions, delivered by our network of SEBI-certified trainers across India, for education only.</p>
    </div>
  </div>
</main>
'''
    return top + body + foot


def main():
    src = open(os.path.join(ROOT, 'resources.html'), encoding='utf-8').read()
    top = src[:src.index('</header>') + len('</header>')]
    foot = src[src.index('<footer'):]
    top = top.replace('<a href="resources.html" aria-current="page" style="color: #0B2D4A; font-weight: 600; text-decoration: none">Resources</a>',
                      '<a href="resources.html" style="color: #1C1C1E; text-decoration: none">Resources</a>')
    for t in TESTIMONIALS:
        fp = os.path.join(ROOT, t['slug'] + '.html')
        out = page(t, top, foot)
        old = open(fp, encoding='utf-8').read() if os.path.exists(fp) else ''
        m = re.search(r'<!-- SEO:START -->.*?<!-- SEO:END -->', old, re.S)
        if m:
            out = re.sub(r'<!-- SEO:START -->.*?<!-- SEO:END -->', lambda _: m.group(0), out, count=1, flags=re.S)
        open(fp, 'w', encoding='utf-8').write(out)
        print('wrote', t['slug'] + '.html')


if __name__ == '__main__':
    main()
