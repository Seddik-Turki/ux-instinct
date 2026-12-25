"""Render a self-contained local comparison from verified build records."""
import csv,json
from pathlib import Path
root=Path(__file__).resolve().parent
rows=list(csv.DictReader((root/'scores.csv').open(encoding='utf8')))
assert len(rows)==132
data=[[r[k] for k in 'group mode guide passed eligible tokens selected core features'.split()] for r in rows]
html="""<!doctype html><html lang=en><meta charset=utf-8><meta name=viewport content="width=device-width,initial-scale=1">
<title>UX Instinct • Routing study</title>
<style>
*{box-sizing:border-box}body{background:#f5f5ee;color:#172d28;font:16px/1.5 system-ui;margin:auto;padding:4vw;max-width:1150px}
header,section,.switch{display:flex;align-items:center;justify-content:space-between;gap:12px}header{font:bold 13px monospace;letter-spacing:.1em;border-bottom:1px solid;padding-bottom:16px}
h1{font:normal clamp(38px,6vw,74px)/1.03 Georgia;letter-spacing:-.045em;margin:46px 0 15px}p{max-width:76ch}button{font:inherit;color:inherit;border:1px solid #a7b8af;border-radius:22px;padding:6px 14px;background:none;cursor:pointer}button[aria-pressed=true]{background:#172d28;color:white}.switch{justify-content:start;flex-wrap:wrap;margin:30px 0 16px}
article{padding:20px;flex:1;background:white;border-radius:12px}article:last-child{background:#c5f6cf}b{font-size:34px;display:block;font-weight:550;letter-spacing:-.04em}i{display:block;height:7px;border-radius:8px;background:#172d28;margin:8px 0}small{color:#435951}
table{border-collapse:collapse;width:100%;font-variant-numeric:tabular-nums}td,th{padding:10px 6px;border-bottom:1px solid #ccd6cd;text-align:right}th:first-child,td:first-child{text-align:left}td:nth-child(4){font-weight:bold;color:#006438}h2{margin:36px 0 8px;font:28px Georgia}.scroll{overflow:auto}footer{border-top:1px solid;margin-top:32px;padding-top:14px;font-size:14px}a{color:inherit}
@media(max-width:720px){section{display:grid;grid-template-columns:1fr}article{padding:12px}b{font-size:24px}table{font-size:13px}button{font-size:14px}header{font-size:11px}}
</style>
<header><span>UX INSTINCT / 02</span><span>132 BUILDS · 1 MODEL</span></header>
<h1>How much guidance<br>does one task need?</h1>
<p>Same requests, three setups. Compare a compact project instruction with the full 16-topic library and the rules selected automatically for each request.</p>
<div class=switch><button aria-pressed=true>All tasks</button><button aria-pressed=false>Original tasks</button><button aria-pressed=false>New tasks</button></div>
<section aria-live=polite></section>
<h2>Behavior by task</h2>
<div class=scroll><table><thead><tr><th>Task<th>Lean<th>Full<th>Routed<th>Selected topics<th>Tokens</tr></thead><tbody></tbody></table></div>
<p><small>A pair passes when both checks succeed in the same build. Core counts measure requested features separately. Card bars show average guidance against 661 tokens. Model totals include input and output.</small></p>
<h2>Growing the catalog</h2>
<table><tr><th>Entries<th>Full text<th>Dashboard<th>Viewer<th>Static</tr>GROWTH</table>
<p>Only 16 topics are real. Padding the index with unrelated entries kept selected tokens stable, but lookup got slower. These extra entries were never sent to the model.</p>
<h2>Does it activate at the right time?</h2>
<p>On 24 additional hand-written prompts, 10 of 12 UI requests received exactly the intended topics. Only 6 of 12 unrelated requests stayed silent. For example, summarizing a chat log triggered composer rules. <a href="HOLDOUT.md">Inspect the prompts</a>.</p>
<footer>Model runs used automatic prompt prefixing for Full and Routed. Native hooks were exercised locally with simulated events. One missed nested button passed a separate click replay. Scores above retain the original result. Small samples limit generalization.<p><a href="RESULTS.md">Detailed results</a> &nbsp; <a href="scores.csv">Build data</a> &nbsp; <a href="README.md">Method</a></footer>
<script>
const rows=DATA,btn=[...document.querySelectorAll('button')],modes=['lean','all','routed'],names=['Lean','Full library','Routed'],groups=['dashboard both','dashboard bare','editor','viewer','landing','chat','dialog','suggestions','tabs'],labels=['Dashboard + skills','Dashboard alone','Editor','Viewer','Static page','Chat','Nested dialogs','Autocomplete','Tabs'];
const sum=(a,k)=>a.reduce((v,r)=>v+Number(r[k]),0),avg=(a,k)=>sum(a,k)/a.length,frac=(a,k)=>sum(a,k)+'/'+sum(a,k+1);
function draw(n){
 btn.forEach((b,i)=>b.setAttribute('aria-pressed',String(n===i)));
 const a=rows.filter(r=>!n||(groups.indexOf(r[0])<5?1:2)===n);
 document.querySelector('section').innerHTML=modes.map((m,i)=>{
 const t=a.filter(r=>r[1]===m),g=avg(t,2);
 return '<article>'+names[i]+' · '+t.length+' builds<b>'+frac(t,3)+' pairs</b>'+g.toFixed(1)+' guidance tokens<i style="width:'+g/6.61+'%"></i><small>'+Math.round(avg(t,5)).toLocaleString('en')+' total tokens / build<br>'+frac(t,7)+' core checks</small></article>'}).join('');
 document.querySelector('tbody').innerHTML=groups.map((g,i)=>{
 const t=a.filter(r=>r[0]===g),r=t.find(r=>r[1]==='routed');
 return !r?'':'<tr><td>'+labels[i]+modes.map(m=>'<td>'+frac(t.filter(r=>r[1]===m),3)).join('')+'<td>'+(r[6]||'—')+'<td>'+r[2]+'</tr>'}).join('');
}
btn.forEach((b,i)=>b.onclick=()=>draw(i));draw(0);
</script></html>"""
growth=json.loads((root/'scale.json').read_text())['growth']
table=''.join('<tr>'+''.join('<td>'+format(v,',') for v in [x['n'],x['all'],*x['selected'][:3]])+'</tr>' for x in growth)
(root/'Report.html').write_text(html.replace('GROWTH',table).replace('DATA',json.dumps(data)),encoding='utf8')

