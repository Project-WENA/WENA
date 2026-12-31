# WENA daily article playbook

Used by the daily scheduled task that drafts one blog article a day for wena.co.in.
The plan lives in `.github/content-calendar.csv` (one row per day, Asia/Kolkata dates).

## Flow (approve-first)

1. Find today's row in the calendar (Asia/Kolkata date). If there is none, or its status is not `planned`, stop and say so.
2. Research the row's `facts_to_verify` with web search before writing. Use official sources (RBI, SEBI, IRDAI, PFRDA, Income Tax Department, PIB, NPCI, government portals) wherever possible. If a fact cannot be confirmed, leave it out rather than guess. Tax law note: the Income-tax Act, 2025 replaced the 1961 Act from 1 April 2026; avoid old section numbers such as "80C" unless confirmed under the new Act.
3. Write `content/blog/<slug>.md` in the visual house format (see Writing rules) (front matter: title, date `YYYY-MM-DDT07:00` = today, image, excerpt). Every post needs its OWN cover image, never one already used by another post in `content/blog/` (check with `grep -h '^image:' content/blog/*.md`). Use a free Unsplash photo (not Unsplash+ / plus.unsplash.com) hotlinked as `https://images.unsplash.com/photo-<id>?auto=format&fit=crop&w=1200&q=80`; prefer Indian people/settings or clean object shots that match the topic; no dollar bills, no AI images, no poverty/NGO personas.
4. Commit it on a new branch `draft/<date>-<slug>` and push that branch only. Do not touch `main` yet.
5. Send the founder the article for approval: title, excerpt and full text, plus the social posts (below), including the reel video and its YouTube title and description. Ask: "Reply ok to publish, or tell me what to change."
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

## Marketing after the founder says "ok" (WENA accounts only, never personal handles)

Make 4 carousel slides (1080x1080) for the article using `.github/social/slide-template.py` as the design template: cover, key dates or numbers, checklist or steps, call to action. WENA logo on every slide.

Also make one vertical reel (1080x1920, under 60 seconds, aim for 25–30) from the same content using `.github/social/reel-template.py`: cover, key numbers, rules or steps, call to action ending on `wena.co.in/blog`. WENA logo on the cover and the last scene. Simple, plain background music only: use the original track the template generates, never a commercial song.

Article URL with tracking: `https://wena.co.in/blog/<slug>.html?utm_source=<source>&utm_medium=<medium>&utm_campaign=daily-article&utm_content=<group>`

Post through the founder's Chrome (Claude in Chrome), in this order:
1. **LinkedIn, WENA company page** (admin URL `https://www.linkedin.com/company/104739622/admin/page-posts/published/`): photo post with the 4 slides; 120–200 words, 3 takeaways, 3–5 hashtags; no link in the post. Then immediately add the **first comment as WENA** with the link (utm_source=linkedin&utm_medium=social).
2. **Facebook, WENA page** via Meta Business Suite (`https://business.facebook.com/latest/home`, asset WENA): 60–100 words, the link, the 4 slides (utm_source=facebook&utm_medium=social).
3. **Instagram, wena_india**: carousel with the 4 slides, caption under 120 words, "link in bio", 5–8 hashtags. Instagram may also cross-post to the "Wena Wena" Facebook profile; that is acceptable.
4. **YouTube, WENA channel (@WenaFinancialConfidence)**: upload the reel as a Short through YouTube Studio (`https://studio.youtube.com/`); check the channel shown is WENA before uploading. Every day, starting from the 30 Dec 2026 article; do not go back to older articles.
   - Title: article title + " | WENA" (under 100 characters). Replace the default "Link:" title and the default description.
   - Description: the approved Facebook text, the article link (utm_source=youtube&utm_medium=social), the channel link, 3 hashtags. Links in Shorts descriptions are usually not clickable, so the web address must also be visible in the video.
   - Audience: "No, it's not made for kids". Wait until YouTube's checks say "No issues found", then publish as Public. Never click Promote.
   - Copy the Short's link for the WhatsApp message.
5. **WhatsApp** (utm_source=whatsapp&utm_medium=group): short message (hook, one takeaway, article link, then a line "Watch the 30-second version:" with the YouTube Short link, a question). Put the article link first so its preview shows. If the Short is not live, leave that line out. Post WhatsApp after YouTube, and keep it to this one message; never send the Short separately. Use Shift+Enter for line breaks; Enter sends.
   - **Every day (founder's choice, Dec 2026):** "Welcome to WENA" in the community "WENA | www.wena.co.in" and "Welcome to WENA" in the community "WENA" (utm_content=wena-community); IL 100BM Community Group (utm_content=il). One post per group per day, never more.
   - **BNI MASCOTS SOCIAL & TRAINING GROUP: ask the founder every time (founder's choice, 24 Dec 2026).** Do not include it by default. In each approval message, ask separately whether to post today's article in the BNI group, and post there only if she says yes for that day (utm_content=bni; end with "Feel free to share it with anyone who'd find it useful.").
   - **IL Delhi Chapter: removed from the list (founder's choice, 31 Dec 2026).** Its admin's rules allow no external links except Iron Lady event links and no business promotions. Do not post there unless the founder says the admin has agreed.
   - Never post in: BNI MASCOTS PRIORITY VISITORS GRP; IL Sales & Marketing (admins only); Mascots Women's Connect unless the founder asks for that day. Before posting in any group, read its latest messages; if the group is discussing something serious or sensitive, skip it and tell the founder.

## Engagement (commenting strategy)

- LinkedIn: link always goes in the first comment, posted as WENA.
- Each morning, check the previous day's WENA posts on LinkedIn, Facebook and Instagram for comments and questions. Draft short, helpful replies in WENA's voice and include them in the approval message; post them as WENA only after the founder's ok.
- Suggest (do not post) 3 relevant posts from the WENA LinkedIn feed (HR leaders, women's networks, BNI members) where a thoughtful WENA comment would add value, with a draft comment for each.

All posts and comments follow the brand rules above.
