// Renders program-*.html to PDFs in ./out (A4). Usage: node render_programs.js
const {chromium} = require('playwright'); const fs = require('fs'); const path = require('path');
(async () => {
  const out = path.join(__dirname, 'out'); fs.mkdirSync(out, {recursive: true});
  const b = await chromium.launch(); const p = await b.newPage({viewport: {width: 794, height: 1123}});
  for (const f of fs.readdirSync(__dirname).filter(f => /^program-.*\.html$/.test(f))) {
    await p.goto('file://' + path.join(__dirname, f)); await p.waitForTimeout(400);
    const over = await p.evaluate(() => { const r = document.querySelector('.page').getBoundingClientRect(); return [...document.querySelectorAll('.page *')].filter(e => { const q = e.getBoundingClientRect(); return q.width && (q.bottom > r.bottom + 1 || q.right > r.right + 1); }).length; });
    await p.pdf({path: path.join(out, 'WENA-' + f.replace('.html', '.pdf')), format: 'A4', printBackground: true});
    console.log(f, 'overflow:', over);
  }
  await b.close();
})();
