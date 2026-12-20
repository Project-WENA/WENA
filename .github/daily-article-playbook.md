# WENA daily article playbook

Used by the daily scheduled task that drafts one blog article a day for wena.co.in.
The plan lives in `.github/content-calendar.csv` (one row per day, Asia/Kolkata dates).

## Flow (approve-first)

1. Find today's row in the calendar (Asia/Kolkata date). If there is none, or its status is not `planned`, stop and say so.
2. Research the row's `facts_to_verify` with web search before writing. Use official sources (RBI, SEBI, IRDAI, PFRDA, Income Tax Department, PIB, NPCI, government portals) wherever possible. If a fact cannot be confirmed, leave it out rather than guess. Tax law note: the Income-tax Act, 2025 replaced the 1961 Act from 1 April 2026; avoid old section numbers such as "80C" unless confirmed under the new Act.
3. Write `content/blog/<slug>.md` in the visual house format (see Writing rules) (front matter: title, date `YYYY-MM-DDT07:00` = today, image, excerpt). Pick an image that is already used by another post in `content/blog/` and was not used in the last 3 days.
4. Commit it on a new branch `draft/<date>-<slug>` and push that branch only. Do not touch `main` yet.
5. Send the founder the article for approval: title, excerpt and full text, plus the social posts (below). Ask: "Reply ok to publish, or tell me what to change."
6. On "ok": merge the branch into `main`, push, wait for the "Rebuild blog pages and sitemap" bot commit, then confirm the article URL returns 200 and carries the AdSense code `ca-pub-2129249319707125`. Mark the calendar row `published` in the same push.
7. On changes: edit, show the changed parts, ask again. Nothing goes live without an explicit ok.
8. If there is no reply, nothing is published. The next day's run proceeds independently; the unpublished draft branch stays available.

## Writing rules

- Audience: women first, especially corporate working women in India; also students, entrepreneurs, families as the row says.
- **Visual, low-text format (required).** About 450–650 words of visible text. Readers should be able to learn the topic by scanning. Build each article from the visual blocks below (raw HTML inside the markdown; styles live in `tools/article.css`), using plain prose only for a 1–2 sentence intro and short connecting lines. The model article is `content/blog/year-end-financial-checklist-for-working-women-10-things.md`; read it before writing.
  - Always: `<div class="tldr"><b>In 30 seconds</b><ul><li>…</li></ul></div>` first (3 bullets), then `<p class="lead">…</p>`.
  - Use at least three of: key dates or key numbers `<div class="dates"><div class="date [hot]"><strong>…</strong><span>…</span></div>…</div>`; numbered step/idea cards `<div class="cards"><div class="card"><span class="n">1</span><h4>…</h4><p>one or two short sentences</p><span class="tag [hot]">…</span></div>…</div>` (use an even number of cards); callouts `<div class="callout">` (tip) or `<div class="callout warn">` (watch out); a markdown table for comparisons or worked examples (numbers calculated in code); a tickable checklist `<ul class="check"><li><label><input type="checkbox"><span>…<small>optional note</small></span></label></li>…</ul>`.
  - Always end with a 3-question self-test `<div class="quiz"><details><summary>question</summary><p>answer</p></details>…</div>`, then a `**Go deeper:**` line with 2–4 links to related existing articles (`other-article.html`), then the disclaimer.
  - Keep every card, date and callout to one or two short sentences. No long paragraphs anywhere.
- Original and specific. Never copy or closely paraphrase other websites. One short quote at most per source.
- Education only: never recommend a specific product, fund, stock, insurer or bank. WENA founder is an educator, not a SEBI-registered investment adviser.
- End with the italic disclaimer used across the blog: general financial education and awareness; confirm current rules with the official source.
- Where the founder has given a personal line or session story for the article, include it in her voice. Otherwise do not invent anecdotes, quotes, testimonials or session details.

## WENA brand rules (must follow)

- Never use the word "money" anywhere (titles, body, social posts). Use finances, savings, funds, cash, rupees, etc.
- Never describe WENA sessions as "free". Never write "SEBI-sponsored" or "pre-sponsored". Say "sponsored educational financial awareness sessions".
- Sessions are delivered by "our network of SEBI-certified trainers across India".
- WENA = Wellness Education Network & Alliance. Contact: reachout@wena.co.in, +91-9599299830.
- Do not make the brand feel like an NGO; tone is professional, warm and confident.

## Social posts to draft with every article (do not post them; the founder shares them)

Use the article URL with tracking: `https://wena.co.in/blog/<slug>.html?utm_source=<channel>&utm_medium=social&utm_campaign=daily-article`

- **WhatsApp community (WENA):** 3–5 short lines: a hook question, one useful takeaway, the link, and an invitation to reply with questions. Light emoji use (max 2).
- **LinkedIn:** 120–200 words, a professional hook, 3 takeaways as short lines, the link, 3–5 hashtags (#FinancialWellness #WomenAtWork #WENA plus topic tags).
- **Instagram:** caption under 120 words, a "save this" call to action, "link in bio" (no clickable link), 5–8 hashtags, and a 4-slide carousel outline (slide text only).
- **Facebook:** 60–100 words, friendly, with the link.

All social posts follow the brand rules above.
