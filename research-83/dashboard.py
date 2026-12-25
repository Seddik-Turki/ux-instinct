import json,csv
from pathlib import Path
rows=list(csv.DictReader(open('checks.csv')))
assert len(rows)==6
Path('Results.html').write_text("""<!doctype html><html lang="en"><meta charset=utf-8><meta name="viewport" content="width=device-width, initial-scale=1"><title>Quire · Results</title>
<style>
*{box-sizing:border-box}body{background:#f7f6ef;color:#1c302e;margin:5vw auto;padding:0 22px;max-width:940px;font:16px/1.5 system-ui}header,nav,.line{display:flex;justify-content:space-between;align-items:center;gap:12px;flex-wrap:wrap}header{border-bottom:1px solid #bcc6bc;padding-bottom:14px}a{color:#19594a}h1,h2{font-family:Georgia,serif;font-weight:400;margin:20px 0 8px}h1{font-size:clamp(36px,6vw,62px);line-height:1.1}h2{font-size:25px}section{border-block-start:1px solid #bac5bc;margin:22px 0}select{background:transparent;font:inherit;border:1px solid #879990;padding:8px;color:inherit;border-radius:6px}.bar{height:10px;background:#dfe6dc;margin:5px 0 17px;overflow:hidden;border-radius:4px}.bar b{display:block;height:100%;background:#317563}.inline b{background:#ba4b26}.note,small{font-size:14px;color:#415c53}strong{font-variant-numeric:tabular-nums}p{max-width:72ch}label{font-weight:600}select:focus-visible,a:focus-visible{outline:3px solid #c15024;outline-offset:4px}</style>
<header><b>QUIRE &nbsp; / &nbsp; STUDY 83</b><nav><a href="Review.html">Blind review</a><a href="Interrupted.html">Recovery</a><a href="checks.csv">CSV</a></nav></header>
<h1>What did the extra command cost?</h1><p>One response per condition on each model. The previous guided runs attempted local checks that failed. The inline runs received the same short advice directly. Input counts include cached tokens unless you filter them out.</p>
<div class="line"><label for="metric">Compare token counts</label><select id="metric"><option value="inputTokens">All input</option><option value="uncached">Uncached input</option><option value="cached">Cached input</option><option value="outputTokens">Output</option></select></div>
<main aria-live="polite"></main><p class="note">All bars share a scale within each measure. Recovery means the app reopened with the last confirmed prefix and no provisional spelling. Counts come from the CLI and cannot establish billing, speed or reliability. The older runs used the same brief in study 82. Cache conditions varied.</p>
<script>
const data=ROWS,sel=document.querySelector('select'),main=document.querySelector('main'),names={control:'Brief alone',guided:'Deferred lookup',inline:'Inline advice'};
function show(){const k=sel.value,max=Math.max(1,...data.map(r=>+r[k]));main.replaceChildren();
for(const m of new Set(data.map(r=>r.model))){
const section=document.createElement('section');main.append(section);const h=document.createElement('h2');h.textContent=m;section.append(h);
for(const r of data.filter(r=>r.model===m)){let row=document.createElement('div');row.className=r.arm;
row.innerHTML='<div class="line"><span>'+names[r.arm]+'</span><small>'+(r.duringIntact==='True'?'Recovered':'Unfinished text restored')+' · '+r.commands+' commands</small><strong>'+Number(r[k]).toLocaleString()+'</strong></div><div class="bar"><b style="width:'+100*r[k]/max+'%"></b></div>';section.append(row)}
}}
sel.onchange=show;show()</script></html>""".replace('ROWS',json.dumps(rows)),encoding='utf8')
