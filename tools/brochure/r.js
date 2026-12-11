const {chromium}=require('playwright');(async()=>{const b=await chromium.launch();const p=await b.newPage({viewport:{width:1672,height:941}});
await p.goto('file://'+__dirname+'/brochure.html');await p.waitForTimeout(800);
const of=await p.evaluate(()=>[...document.querySelectorAll('.page')].map((pg,i)=>{const r=pg.getBoundingClientRect();let bad=[];pg.querySelectorAll('*').forEach(e=>{const q=e.getBoundingClientRect();if(q.width&&(q.bottom>r.bottom+1||q.right>r.right+1))bad.push(e.tagName+':'+(e.textContent||'').trim().slice(0,30))});return i+1+': '+bad.slice(0,3).join(' | ')}));console.log(of.join('\n'));
await p.pdf({path:__dirname+'/WENA-company-brochure.pdf',width:'1672px',height:'941px',printBackground:true});await b.close()})()
