"""Generate one-page A4 program sheets (women-first, Dec 2026). Run: python3 programs.py && node render_programs.js"""
import html, os
HERE = os.path.dirname(os.path.abspath(__file__))
A = '../../assets/'

P = [
 dict(slug='corporates', no='01', tag='Primary focus', name='Corporates', title='Financial wellness for working women',
      hook='She earns well and manages a lot. One session helps her plan for herself, too.',
      who="Working women, women's networks and ERGs at corporates, IT and services firms",
      img='img/corporate-woman-laptop.jpg',
      why=['She often leaves long-term planning to others, even with a strong salary.',
           'Career breaks, caregiving and a longer life all need a plan of her own.',
           'Company benefits like EPF, NPS and insurance are often under-used.'],
      learn=['Reading the salary slip and CTC', 'Old vs new tax regime', 'Emergency fund and goal planning',
             'Health and term insurance check', 'Planning around a career break', 'Starting her own retirement plan'],
      get=['A session tailored to your workforce', 'DIY action checklist for every participant',
           'Short feedback summary for HR / D&I', 'Ideal for Women\'s Day and wellness weeks'],
      best="Women's Day (March), tax-proof season (Jan–Mar), wellness weeks, onboarding",
      quote='With remarkable clarity, Nitu simplified budgeting, saving, and investing into practical, relatable insights for the entire team.',
      by='Tapash Mukherjee', role='Manager – Strategic Operations, Iron Mountain India', pic='testimonial_tapash.jpg'),
 dict(slug='schools', no='02', tag='Schools', name='Schools', title='Financial wellness for women teachers & staff',
      hook='She shapes young futures every day. This session helps her secure her own.',
      who='Women teachers and support staff at public and private schools',
      img='img/teacher-tablet.jpg',
      why=['A fixed salary has to stretch across family, home and children\'s education.',
           'Her own savings and retirement often come last.',
           'Many teachers have never had a simple starting point for investing.'],
      learn=['Budgeting on a fixed salary', 'Emergency fund and family insurance', 'PF, PPF and NPS basics',
             'Setting goals for children\'s education', 'Starting to invest, step by step', 'Staying safe from financial fraud'],
      get=['A 45–60 minute session in the staff room or online', 'Hindi or English, as your staff prefer',
           'DIY worksheet for every teacher', 'A meaningful staff-development day'],
      best="Staff development days, start of term, Teachers' Day, Women's Day",
      quote='For many of our teachers, it was their very first step towards starting their own investment journey.',
      by='Geetika Ahuja', role='Principal, SD Senior Secondary School, Gurgaon', pic='testimonial_geetika.jpg'),
 dict(slug='colleges', no='03', tag='Colleges & universities', name='Colleges', title='First-salary ready: financial independence from day one',
      hook='The habits she builds before her first salary will last a lifetime.',
      who='Final-year young women at colleges, universities and professional institutes',
      img='img/college-women-laptop.jpg',
      why=['She is about to earn for the first time, often with no preparation.',
           'Credit cards, loan apps and online scams target new earners.',
           'Starting early is the biggest advantage she will ever have.'],
      learn=['A first-salary plan', 'Saving and investing basics', 'Understanding CTC and tax',
             'Credit cards, loan apps and scams', 'Health insurance from day one', 'Why independence starts early'],
      get=['Session on campus or online', 'Fits placement-readiness programmes',
           'DIY first-salary worksheet for every student', 'Feedback summary for the placement cell'],
      best='Final semester, before placements, women\'s cell and NCWEB events',
      quote="It's as important as any technical or interview-readiness training we offer.",
      by='Narender', role='Training & Placement Head, GITM, Gurugram', pic='testimonial_narender.jpg'),
 dict(slug='msmes', no='04', tag='MSMEs & businesses', name='MSMEs', title='Financial wellness for women founders and women workers',
      hook='Whether she runs the business or works in it, she deserves her own financial security.',
      who='Women founders, women-led MSMEs and women employees at small and medium businesses',
      img='img/msme-woman-founder.jpg',
      why=['Business and household finances often get mixed together.',
           'Women workers face advance requests, loan-app debt and fraud.',
           'Government schemes and formal credit stay out of reach without guidance.'],
      learn=['Founders: separating business and personal finances', 'Founders: cash flow, GST and tax basics',
             'Founders: MSME schemes and formal credit', 'Workers: budgeting on daily or monthly wages',
             'Workers: PF, ESI and government schemes', 'Everyone: avoiding loan traps and fraud'],
      get=['Session at the workplace, association meet or online', 'Hindi or English',
           'DIY checklist for every participant', 'A practical gesture of care for your team'],
      best='Association meets, festive bonus season, Women\'s Day, annual staff days',
      quote='In just one session, our team learnt practical financial wellness and investment principles that help build a stress-free life.',
      by='Sandeep', role='Owner, Sri Sai Hospital', pic='testimonial_sandeep.jpg'),
 dict(slug='ngos', no='05', tag='NGOs & communities', name='NGOs & CSR', title='Practical financial skills for women in communities',
      hook='She runs the household budget every day. The right basics help her save safely and protect her family.',
      who='SHG members, homemakers and community groups, through NGOs and CSR partners',
      img='img/woman-leading-session.jpg',
      why=['A bank account and savings in her own name build independence.',
           'Government schemes for pension and insurance are often unused.',
           'Fraud and informal loans put family savings at risk.'],
      learn=['Household budgeting and saving safely', 'Bank accounts and digital payments', 'Government schemes: APY, PMJJBY, PMSBY',
             'Insurance for her family', 'Avoiding loan traps and fraud', 'Starting small, growing steadily'],
      get=['Session in Hindi at the centre or community', 'Simple, visual examples',
           'Take-home checklist', 'Outcome summary for CSR reporting'],
      best="SHG meetings, CSR programme calendars, Women's Day",
      quote='It gave many of our women the confidence to start their own investment journey, however small.',
      by='Seema', role='Trustee, Lalit Foundation Trust, Delhi', pic='testimonial_seema.png'),
]

CSS = """
@page{size:A4;margin:0}*{box-sizing:border-box;margin:0;padding:0}
:root{--navy:#0B2D4A;--navy2:#12405F;--orange:#F39019;--od:#9A5200;--peach:#FDEBD3;--light:#F6F8FB;--muted:#5C5C63;--line:#E3E8EF}
body{font-family:Inter,sans-serif;color:#1C1C1E;-webkit-print-color-adjust:exact;print-color-adjust:exact}
.page{width:794px;height:1123px;position:relative;overflow:hidden;background:#fff}
h1,h2,h3,.m{font-family:Montserrat,sans-serif;color:var(--navy)}
.eb{font:700 10.5px Montserrat;letter-spacing:.16em;text-transform:uppercase;color:var(--od)}
ul{list-style:none}li{position:relative;padding-left:18px;margin-top:6px;font-size:13px;line-height:1.4}
li:before{content:"";position:absolute;left:0;top:6px;width:8px;height:8px;border-radius:50%;background:var(--orange)}
.chip{display:inline-block;background:var(--light);border:1px solid var(--line);border-radius:999px;padding:6px 12px;font:600 12px Inter;color:var(--navy);margin:0 6px 6px 0}
"""

def page(p):
    e = html.escape
    li = lambda xs: ''.join(f'<li>{e(x)}</li>' for x in xs)
    return f"""<!doctype html><html><head><meta charset="utf-8"><title>WENA – {e(p['name'])} program</title><style>{CSS}</style></head><body>
<section class="page">
 <div style="position:absolute;left:0;top:0;right:0;height:430px;background:var(--navy)">
  <img src="{A}{p['img']}" style="position:absolute;right:0;top:0;width:330px;height:430px;object-fit:cover">
  <div style="position:absolute;left:40px;top:34px;width:400px">
   <div style="display:flex;align-items:center;gap:10px"><span style="background:#fff;border-radius:10px;padding:6px 8px"><img src="{A}logo-360.png" style="height:34px;display:block"></span><span style="font:600 9.5px Montserrat;letter-spacing:.16em;color:#C8D7E6">WELLNESS EDUCATION NETWORK &amp; ALLIANCE</span></div>
   <div class="eb" style="color:var(--orange);margin-top:44px">Program {p['no']} · {e(p['tag'])}</div>
   <h1 style="color:#fff;font-size:33px;line-height:1.12;margin-top:10px;font-weight:800">{e(p['title'])}</h1>
   <p style="color:#E7EEF5;font:italic 600 15px/1.45 Montserrat;margin-top:16px;border-left:4px solid var(--orange);padding-left:12px">{e(p['hook'])}</p>
   <p style="color:#C8D7E6;font-size:12.5px;margin-top:16px;line-height:1.45"><b style="color:#fff">For:</b> {e(p['who'])}</p>
  </div>
 </div>
 <div style="position:absolute;left:40px;right:40px;top:452px;display:grid;grid-template-columns:1fr 1fr;gap:18px">
  <div><div class="eb">Why it matters</div><ul style="margin-top:6px">{li(p['why'])}</ul></div>
  <div><div class="eb">What she learns to do herself</div><ul style="margin-top:6px">{li(p['learn'])}</ul></div>
 </div>
 <div style="position:absolute;left:40px;right:40px;top:650px;background:var(--navy);border-radius:16px;padding:16px 20px;display:grid;grid-template-columns:96px 1fr 1fr 1fr;gap:14px;align-items:start">
  <div class="m" style="color:#fff;font-weight:800;font-size:15px;line-height:1.15">How it<br>works</div>
  <div><div class="m" style="color:var(--orange);font-weight:800;font-size:13px">1 · LEARN</div><p style="color:#C8D7E6;font-size:11.5px;margin-top:3px;line-height:1.4">A 45–60 min sponsored session by our network of SEBI-certified trainers across India.</p></div>
  <div><div class="m" style="color:var(--orange);font-weight:800;font-size:13px">2 · ACT</div><p style="color:#C8D7E6;font-size:11.5px;margin-top:3px;line-height:1.4">A do-it-yourself worksheet to start on her own. A registered expert only if she chooses.</p></div>
  <div><div class="m" style="color:var(--orange);font-weight:800;font-size:13px">3 · SUSTAIN</div><p style="color:#C8D7E6;font-size:11.5px;margin-top:3px;line-height:1.4">Guides, a women's community circle and simple tools to keep going.</p></div>
 </div>
 <div style="position:absolute;left:40px;right:40px;top:775px;display:grid;grid-template-columns:1.1fr 1fr;gap:18px">
  <div><div class="eb">What your organisation gets</div><ul style="margin-top:4px">{li(p['get'])}</ul></div>
  <div style="background:var(--peach);border-radius:14px;padding:14px 16px">
   <p style="font:italic 12.5px/1.45 Inter;color:#3D2A10">"{e(p['quote'])}"</p>
   <div style="display:flex;align-items:center;gap:8px;margin-top:10px"><img src="{A}{p['pic']}" style="width:32px;height:32px;border-radius:50%;object-fit:cover"><div style="font-size:11px;line-height:1.3"><b class="m">{e(p['by'])}</b><br><span style="color:#6B4A1F">{e(p['role'])}</span></div></div>
  </div>
 </div>
 <div style="position:absolute;left:40px;right:40px;top:925px">
  <span class="chip">45–60 minutes</span><span class="chip">On-site or online</span><span class="chip">Hindi or English</span><span class="chip">Groups of 30+ for sponsorship</span><span class="chip" style="background:var(--peach);border-color:#F6D3A6">Best time: {e(p['best'])}</span>
 </div>
 <div style="position:absolute;left:0;right:0;bottom:0;height:86px;background:var(--orange);padding:0 40px;display:flex;align-items:center;justify-content:space-between">
  <div><div class="m" style="font-weight:800;font-size:17px">Request a sponsored session</div><div style="font-size:11.5px;color:#2B2112;margin-top:3px">Tell us about your group. We'll tailor the topics and language.</div></div>
  <div style="text-align:right;font:600 12.5px/1.55 Inter;color:var(--navy)">reachout@wena.co.in<br>+91 95992 99830 · www.wena.co.in</div>
 </div>
 <p style="position:absolute;left:40px;right:40px;bottom:94px;font-size:9px;color:var(--muted)">WENA sessions are sponsored educational financial awareness sessions, for education only. WENA does not sell or recommend investment, insurance or loan products and takes no commissions.</p>
</section></body></html>"""

for p in P:
    open(os.path.join(HERE, f"program-{p['slug']}.html"), 'w').write(page(p))
print('ok')
