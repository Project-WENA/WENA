#!/usr/bin/env python3
"""Builds the audience landing pages (corporate HR, schools, colleges & universities).

  python3 tools/build_landing.py && python3 tools/build_seo.py --pages

The page shell (head styles, header, footer) is copied from programs.html so the
landing pages always match the rest of the site. SEO heads come from build_seo.py.
"""
import html, os, re

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
E = lambda s: html.escape(s, quote=True)

LANDING = [
    dict(
        file='financial-wellness-for-employees.html', subject='Corporates: working women', crumb='Corporate HR',
        kicker='For HR, L&amp;D and DEI teams',
        h1='Financial wellness workshops for your women employees',
        lede="A 45–60 minute sponsored financial wellness session for your working women and women's network, "
             "delivered on-site or online by our network of SEBI-certified trainers across India. "
             "Education only: no products, no selling, no commissions.",
        img='assets/img/woman-professional-office.jpg', img_alt='Woman professional at her desk in a modern office',
        pdf='assets/docs/WENA-program-corporates.pdf',
        why_h='Why HR teams invite WENA',
        why=[('Employee wellbeing that is practical', 'Financial stress follows people to work. One focused session gives every woman a clear plan she can start the same week.'),
             ("A Women's Day session with substance", "Looking for International Women's Day ideas beyond a celebration? A financial independence workshop is remembered long after 8 March."),
             ('Built for your DEI and ERG calendar', "Fits women's network meets, returnship cohorts, wellness weeks, onboarding and lunch-and-learns."),
             ('Zero sales risk for HR', 'No products, no tips, no agent follow-ups with your staff. Our trainers teach; your employees decide.')],
        topics_h='What your employees learn',
        topics=['Reading the salary slip: CTC, gross, net, EPF and tax',
                'Old vs new tax regime: how to choose for herself',
                'Emergency fund, term cover and health insurance beyond the employer policy',
                'Setting goals and starting a SIP with confidence',
                'Planning around a career break and for a longer retirement',
                'Spotting UPI, KYC, job and investment fraud'],
        fmt=[('Duration', '45–60 minutes, single session or a series'), ('Group size', '30+ participants'),
             ('Mode', 'On-site at your office or online (Teams, Zoom, Meet)'), ('Language', 'English or Hindi'),
             ('Audience', 'Designed for women; everyone is welcome to attend'), ('Delivered by', 'Our network of SEBI-certified trainers across India')],
        proof_h='Corporates and hospitals that have hosted WENA',
        proof=[('Iron Mountain India', 'Haryana · Maharashtra'), ('Innovative Infocom &amp; IT Parks', 'Karnataka'), ('Balaji Warehousing', 'Maharashtra'),
               ('Sri Sai Hospital', 'Uttar Pradesh'), ('City Hospital &amp; Trauma Centre', 'Delhi'), ('Sant Soham Hospital', 'Delhi'), ('Vijay Nursing Home', 'Delhi')],
        quote=("The Financial Wellness Session conducted by Nitu at our office facility, during my tenure with Iron Mountain, was truly eye-opening and immensely beneficial. "
               "I firmly believe that structured financial literacy initiatives like this add immense value to any workforce.",
               'Tapash Mukherjee', 'Manager – Strategic Operations, Iron Mountain India'),
        faq=[("What is a financial wellness program for employees?",
               "It is a structured education session that helps employees understand their salary, tax, insurance, savings and goals so they can plan for themselves. WENA's program is designed around working women and is education only."),
             ("Can we run this as an International Women's Day session?",
              "Yes. Many HR teams book WENA for Women's Day (8 March) or women's month. Share your preferred dates early, as March fills up quickly."),
             ('Is the session sponsored?',
              'Yes. Each program is a sponsored educational financial awareness session for groups of 30+. Request sponsorship with your group size and preferred dates and our team will confirm the details.'),
             ('Will anyone sell financial products to our employees?',
              'No. WENA does not sell or recommend investment, insurance or loan products and takes no commissions. Employees learn to plan for themselves; a registered adviser is optional and their own choice.'),
             ('Do you cover locations across India?',
              'Yes. Sessions run on-site where our trainer network operates and online for teams anywhere in India, including multi-location and shift-based teams.'),
             ('Can men attend?', 'Yes. The content is built around women\'s financial lives, and everyone is welcome to attend.')],
        reads=[('why-financial-wellness-matters-at-work', 'Why financial wellness matters at work'),
               ('understanding-your-salary-slip', 'Understanding your salary slip'),
               ('old-vs-new-tax-regime-how-to-choose', 'Old vs new tax regime: how to choose'),
               ('health-insurance-beyond-employer-cover', 'Health insurance beyond employer cover')]),
    dict(
        file='financial-literacy-for-schools.html', subject='Schools: women teachers & staff', crumb='Schools',
        kicker='For principals, school management and HR',
        h1='Financial literacy workshop for teachers and school staff',
        lede='A 45–60 minute sponsored financial wellness session for your teachers and support staff, in the staff room or online, '
             'in Hindi or English. Delivered by our network of SEBI-certified trainers across India.',
        img='assets/img/sessions/sunrise-women-teachers.jpg', img_alt='Women teachers at a WENA financial wellness session at Sunrise Public School, Delhi',
        pdf='assets/docs/WENA-program-schools.pdf',
        why_h='Why schools invite WENA',
        why=[('A staff development day teachers value', 'Teachers plan for every child but often put their own future last. This session is for them.'),
             ('Calmer, more focused staff', 'Less financial stress at home means more attention in the classroom.'),
             ('Fits your calendar', "Teachers' Day, Women's Day, in-service training, or a PTM-free afternoon in the staff room."),
             ('Safe and education-only', 'No products, no selling and no follow-up calls to your staff.')],
        topics_h='What teachers and staff learn',
        topics=['Budgeting on a fixed salary', 'Building an emergency fund', 'Family health and term insurance basics',
                'EPF, NPS and PPF explained simply', 'Starting to invest with small, regular amounts',
                'Staying safe from UPI, KYC and loan-app fraud'],
        fmt=[('Duration', '45–60 minutes'), ('Group size', '30+ teachers and staff'), ('Mode', 'Staff room, auditorium or online'),
             ('Language', 'Hindi or English'), ('Who attends', 'Teaching and support staff; designed for women teachers, open to all'),
             ('Delivered by', 'Our network of SEBI-certified trainers across India')],
        proof_h='Schools that have hosted WENA',
        proof=[('SD Public School', 'Delhi'), ('SD Senior Secondary School', 'Haryana'), ('Sunrise Public School', 'Delhi')],
        quote=("The Financial Wellness Session WENA conducted for our teachers and staff was truly a wonderful initiative for our school. "
               "For many of our teachers, it was their very first step towards starting their own investment journey.",
               'Geetika Ahuja', 'Principal, SD Senior Secondary School, Gurgaon'),
        faq=[('Why should a school host a financial literacy workshop for teachers?',
               'Teachers carry household and classroom responsibilities on a fixed salary. A short, practical session helps them budget, protect their family and plan their own future, which supports staff wellbeing and retention.'),
             ('Is this for students or for teachers?',
              "This program is built for teachers and school staff. If you'd like a session for senior students or parents, tell us in your request and we'll discuss it."),
             ('Is the session sponsored?',
              'Yes. Each program is a sponsored educational financial awareness session for groups of 30+. Request sponsorship with your staff strength and preferred dates.'),
             ('Can it be delivered in Hindi?', 'Yes. Sessions are available in Hindi or English, and examples are tailored to school salaries and benefits.'),
             ('Do you visit schools outside Delhi NCR?',
              'Yes. On-site sessions run where our trainer network operates across India, and any school can host the session online.'),
             ('Will anyone sell products to our staff?', 'No. WENA is education only. We do not sell or recommend investment, insurance or loan products and take no commissions.')],
        reads=[('household-budget-for-indian-families', 'Household budget for Indian families'),
               ('emergency-fund-for-working-women', 'Emergency fund for working women'),
               ('nps-basics-for-women', 'NPS basics for women'),
               ('financial-fraud-safety-checklist', 'Financial fraud safety checklist')]),
    dict(
        file='financial-literacy-for-colleges.html', subject='Colleges & universities', crumb='Colleges & universities',
        kicker="For principals, placement cells, IQAC and Women's Development Cells",
        h1='Financial literacy workshop for college and university students',
        lede='"First-salary ready": a 45–60 minute sponsored financial literacy session for final-year students, especially young women, '
             'on campus or online. Delivered by our network of SEBI-certified trainers across India.',
        img='assets/img/sessions/gitm-audience-wide.jpg', img_alt='A full seminar room of students at a WENA session at GITM Gurugram',
        pdf='assets/docs/WENA-program-colleges.pdf',
        why_h='Why colleges and universities invite WENA',
        why=[('Placement readiness, completed', 'Students prepare for interviews but rarely for their first salary. This session closes that gap.'),
             ("A strong Women's Development Cell activity", 'Financial independence is the foundation of empowerment. Ideal for WDC, NSS, Women\'s Day and orientation weeks.'),
             ('Practical, not theoretical', 'Real salary slips, real scams and real first-year budgets that students can use the month they join.'),
             ('Education only', 'No products, no selling, no stock tips. Students learn to plan for themselves.')],
        topics_h='What students learn',
        topics=['Her first-salary plan: CTC, in-hand pay and a simple budget', 'Saving and investing basics: SIP, PPF and compounding',
                'Credit cards, credit scores and loan-app traps', 'Spotting job, UPI and investment scams',
                'Insurance and an emergency fund from the first job', 'Why independence starts early'],
        fmt=[('Duration', '45–60 minutes'), ('Group size', '30+ students'), ('Mode', 'Seminar hall, auditorium or online'),
             ('Language', 'English or Hindi'), ('Best for', 'Final-year UG/PG, MBA, nursing and professional courses'),
             ('Delivered by', 'Our network of SEBI-certified trainers across India')],
        proof_h='Colleges and institutes that have hosted WENA',
        proof=[('IIT Indore', 'Madhya Pradesh'), ('DDU College, University of Delhi', 'Delhi'), ('GITM Gurugram', 'Haryana'),
               ('Indore Management Institute', 'Madhya Pradesh'), ('Government College Rau', 'Madhya Pradesh'),
               ('RSRD College of Commerce &amp; Arts', 'Delhi'), ("Sadabai Raisoni Women's College", 'Maharashtra'),
               ('Vigneshwara Institute of Nursing Sciences', 'Karnataka'), ('Abhaya College of Nursing', 'Karnataka')],
        quote=("I'd recommend this session to every college preparing students for placements — it's as important as any technical "
               "or interview-readiness training we offer.",
               'Narender', 'Training &amp; Placement Head, GITM, Farrukhnagar, Gurugram'),
        faq=[('Why do college students need a financial literacy workshop?',
               'Most students start their first job without knowing how to read a salary slip, budget, avoid loan-app traps or start investing. A short session before placements builds habits that last a lifetime.'),
             ('Which cell or committee usually hosts it?',
              "Placement cells, Women's Development Cells, NSS units, IQAC and commerce or management departments commonly host WENA sessions."),
             ('Is the session sponsored?',
              'Yes. Each program is a sponsored educational financial awareness session for groups of 30+. Request sponsorship with your expected audience and preferred dates.'),
             ('Is it only for women students?', 'The program is designed around young women about to earn for the first time; everyone is welcome to attend.'),
             ('Do you cover universities across India?',
              'Yes. Sessions have run in Delhi, Haryana, Madhya Pradesh, Maharashtra and Karnataka. On-site sessions run where our trainer network operates, and any campus can host online.'),
             ('Will students be sold any product?', 'No. WENA is education only and does not sell or recommend investment, insurance or loan products.')],
        reads=[('understanding-your-salary-slip', 'Understanding your salary slip'),
               ('what-is-a-sip-beginners-guide', "What is a SIP? A beginner's guide"),
               ('credit-score-basics-for-women', 'Credit score basics for women'),
               ('loan-app-traps-how-to-avoid', 'Loan-app traps and how to avoid them')]),
]

EXTRA_CSS = '''
.lp-grid{display:grid;grid-template-columns:repeat(auto-fit,minmax(240px,1fr));gap:18px}
.lp-card{background:#FFFFFF;border:1px solid #E8ECF1;border-radius:18px;padding:22px;display:flex;flex-direction:column;gap:8px}
.lp-card h3{font-size:17px}.lp-card p{font-size:15px;color:#5C5C63}
.lp-topics{display:grid;grid-template-columns:repeat(auto-fit,minmax(280px,1fr));gap:10px 24px;padding:0;list-style:none}
.lp-topics li{padding:12px 16px;background:#F6F8FB;border-radius:12px;font-size:15px;color:#1C1C1E;border-left:4px solid #F39019}
.lp-fmt{display:grid;grid-template-columns:repeat(3,1fr);gap:12px}
@media (max-width:900px){.lp-fmt{grid-template-columns:1fr 1fr}}
@media (max-width:520px){.lp-fmt{grid-template-columns:1fr}}
.lp-fmt div{background:#12405F;border-radius:14px;padding:16px 18px;color:#FFFFFF;font-size:15px}
.lp-fmt strong{display:block;color:#F7A940;font-size:12px;letter-spacing:.12em;text-transform:uppercase;margin-bottom:4px}
.lp-proof{display:flex;flex-wrap:wrap;gap:10px}
.lp-proof span{background:#FFFFFF;border:1px solid #E8ECF1;border-radius:999px;padding:9px 16px;font-size:14px;color:#0B2D4A}
.lp-proof em{font-style:normal;color:#6B7280;margin-left:6px}
.lp-faq details{background:#FFFFFF;border:1px solid #E8ECF1;border-radius:14px;padding:16px 20px}
.lp-faq summary{cursor:pointer;font-weight:600;color:#0B2D4A;font-size:16px}
.lp-faq details p{margin-top:10px;color:#3C3C43;font-size:15px}
.lp-form{display:grid;grid-template-columns:repeat(auto-fit,minmax(220px,1fr));gap:14px}
.lp-form label{display:flex;flex-direction:column;gap:6px;font-size:14px;font-weight:600;color:#0B2D4A}
.lp-form input,.lp-form textarea{font:400 15px Inter,sans-serif;padding:12px 14px;border:1px solid #D5DCE4;border-radius:12px;background:#FFFFFF}
.lp-form .full{grid-column:1/-1}
.lp-btn{display:inline-block;background:#F39019;color:#0B2D4A;padding:14px 24px;border-radius:999px;text-decoration:none;font-weight:700;border:0;font:700 15px Inter,sans-serif;cursor:pointer}
.lp-btn.ghost{background:transparent;color:#FFFFFF;border:1px solid rgba(255,255,255,.5)}
.lp-reads a.r{display:block;padding:12px 0;border-bottom:1px solid #ECE6DC;text-decoration:none;font-weight:600}
.lp-crumbs{font-size:13px;color:#9FB4C8}.lp-crumbs a{color:#C8D7E6}
'''


def shell():
    src = open(os.path.join(ROOT, 'programs.html'), encoding='utf-8').read()
    head_end = src.index('</header>') + len('</header>')
    top = src[:head_end]
    foot = src[src.index('<footer'):]
    # header: no page is "current" on the landing pages
    top = top.replace('<a href="programs.html" aria-current="page" style="color: #0B2D4A; font-weight: 600; text-decoration: none">Programs</a>',
                      '<a href="programs.html" style="color: #1C1C1E; text-decoration: none">Programs</a>')
    top = top.replace('</style>', EXTRA_CSS + '  </style>', 1)
    return top, foot


def page(d):
    why = ''.join(f'<div class="lp-card"><h3>{t}</h3><p>{p}</p></div>' for t, p in d['why'])
    topics = ''.join(f'<li>{t}</li>' for t in d['topics'])
    fmt = ''.join(f'<div><strong>{k}</strong>{v}</div>' for k, v in d['fmt'])
    proof = ''.join(f'<span>{n}<em>{s}</em></span>' for n, s in d['proof'])
    faq = ''.join(f'<details><summary>{E(q)}</summary><p>{E(a)}</p></details>' for q, a in d['faq'])
    reads = ''.join(f'<a class="r" href="blog/{s}.html">{E(t)} →</a>' for s, t in d['reads'])
    q, who, role = d['quote']
    others = [x for x in LANDING if x is not d]
    also = ' · '.join(f'<a href="{x["file"]}">{x["crumb"]}</a>' for x in others)
    return f'''
<main>
<section style="background: #0B2D4A; padding: 56px 0 64px">
  <div class="wrap" style="display: flex; flex-wrap: wrap; gap: 40px; align-items: center">
    <div style="flex: 1 1 480px; display: flex; flex-direction: column; gap: 18px; min-width: 0">
      <nav class="lp-crumbs" aria-label="Breadcrumb"><a href="index.html">Home</a> › <a href="programs.html">Programs</a> › <span>{d['crumb'].replace('&', '&amp;')}</span></nav>
      <span style="font-size: 13px; font-weight: 600; letter-spacing: .14em; text-transform: uppercase; color: #F7A940">{d['kicker']}</span>
      <h1 style="font-size: 44px; color: #FFFFFF; line-height: 1.12">{d['h1']}</h1>
      <p style="font-size: 18px; color: #C8D7E6">{d['lede']}</p>
      <div style="display: flex; gap: 12px; flex-wrap: wrap"><a class="lp-btn" href="#request">Request sponsorship</a><a class="lp-btn ghost" href="{d['pdf']}" download>Download program sheet (PDF)</a></div>
      <p style="font-size: 14px; color: #9FB4C8">2000+ learners · 35+ workshops · 30+ partner organisations across India</p>
    </div>
    <div style="flex: 1 1 380px; min-width: 0"><img src="{d['img']}" alt="{E(d['img_alt'])}" width="760" height="560" fetchpriority="high" style="width: 100%; height: 420px; object-fit: cover; border-radius: 24px; display: block"></div>
  </div>
</section>

<section style="padding: 72px 0; background: #F6F8FB">
  <div class="wrap" style="display: flex; flex-direction: column; gap: 24px">
    <h2 style="font-size: 32px">{d['why_h']}</h2>
    <div class="lp-grid">{why}</div>
  </div>
</section>

<section style="padding: 72px 0">
  <div class="wrap" style="display: flex; flex-direction: column; gap: 24px">
    <h2 style="font-size: 32px">{d['topics_h']}</h2>
    <ul class="lp-topics">{topics}</ul>
    <p style="color: #5C5C63; font-size: 15px">Every participant leaves with a do-it-yourself worksheet. We teach women to plan for themselves; a registered adviser is optional and always her own choice.</p>
  </div>
</section>

<section style="padding: 72px 0; background: #0B2D4A">
  <div class="wrap" style="display: flex; flex-direction: column; gap: 24px">
    <h2 style="font-size: 32px; color: #FFFFFF">Format and logistics</h2>
    <div class="lp-fmt">{fmt}</div>
  </div>
</section>

<section style="padding: 72px 0; background: #FBF8F3">
  <div class="wrap" style="display: flex; flex-direction: column; gap: 24px">
    <h2 style="font-size: 32px">{d['proof_h']}</h2>
    <div class="lp-proof">{proof}</div>
    <figure style="margin: 12px 0 0; background: #FFFFFF; border-radius: 22px; padding: 30px; border: 1px solid #ECE6DC; max-width: 880px">
      <blockquote style="margin: 0; font-size: 18px; line-height: 1.6; color: #1C1C1E">“{q}”</blockquote>
      <figcaption style="margin-top: 14px; font-size: 14px; color: #5C5C63"><strong style="color: #0B2D4A">{who}</strong> · {role}</figcaption>
    </figure>
  </div>
</section>

<section style="padding: 72px 0">
  <div class="wrap" style="display: flex; flex-wrap: wrap; gap: 40px">
    <div class="lp-faq" style="flex: 2 1 520px; display: flex; flex-direction: column; gap: 12px; min-width: 0">
      <h2 style="font-size: 32px; margin-bottom: 8px">Frequently asked questions</h2>
      {faq}
    </div>
    <aside class="lp-reads" style="flex: 1 1 280px; min-width: 0">
      <h2 style="font-size: 22px; margin-bottom: 8px">Related guides</h2>
      {reads}
      <p style="margin-top: 18px; font-size: 14px; color: #5C5C63">Also see: {also} · <a href="programs.html">All five programs</a></p>
    </aside>
  </div>
</section>

<section id="request" style="padding: 72px 0; background: #F6F8FB">
  <div class="wrap" style="display: flex; flex-direction: column; gap: 20px; max-width: 900px">
    <h2 style="font-size: 32px">Request sponsorship for your group</h2>
    <p style="color: #5C5C63">Tell us about your group (30+ participants) and preferred dates.</p>
    <form class="lp-form" action="https://formspree.io/f/xqerqnwv" method="POST">
      <input type="hidden" name="subject" value="{E(d['subject'])}">
      <input type="hidden" name="_subject" value="Sponsorship request: {E(d['crumb'])} (landing page)">
      <label>Full name<input type="text" name="name" autocomplete="name" required></label>
      <label>Phone<input type="tel" name="phone" autocomplete="tel" required></label>
      <label>Work email<input type="email" name="email" autocomplete="email" required></label>
      <label>Organisation<input type="text" name="organization" autocomplete="organization" required></label>
      <label>City / state<input type="text" name="city"></label>
      <label>Expected participants<input type="number" name="participants" min="30" placeholder="30+"></label>
      <label class="full">Message<textarea name="message" rows="4" placeholder="Preferred dates, on-site or online, language"></textarea></label>
      <div class="full"><button class="lp-btn" type="submit">Request sponsorship</button></div>
    </form>
    <p style="font-size: 13px; color: #6B7280">Or email <a href="mailto:reachout@wena.co.in">reachout@wena.co.in</a> · call <a href="tel:+919599299830">+91 95992 99830</a></p>
  </div>
</section>
</main>
'''


def faq_graph(d):
    return [{'@type': 'Question', 'name': q, 'acceptedAnswer': {'@type': 'Answer', 'text': a}} for q, a in d['faq']]


def main():
    top, foot = shell()
    for d in LANDING:
        fp = os.path.join(ROOT, d['file'])
        out = top + page(d) + foot
        old = open(fp, encoding='utf-8').read() if os.path.exists(fp) else ''
        # keep the SEO head that build_seo.py wrote last time
        m = re.search(r'<!-- SEO:START -->.*?<!-- SEO:END -->', old, re.S)
        if m:
            out = re.sub(r'<!-- SEO:START -->.*?<!-- SEO:END -->', lambda _: m.group(0), out, count=1, flags=re.S)
        if out != old:
            open(fp, 'w', encoding='utf-8').write(out)
            print('wrote', d['file'])


if __name__ == '__main__':
    main()
