from pathlib import Path as P
def rd(f):return P('../instinct',f).read_text(encoding='utf-8-sig')
s=rd('shell.html').replace('First drafts','Blind review').replace('<span id=progress>',"""<select id=mode aria-label="Comparison"><option value=base>Revised skill vs no skill</option><option value=upgrade>Revised vs previous skill</option></select><span id=progress>""")
s=s.replace('</style>',"""#mode{background:#204448;border-color:#49696d;color:#fff}#reason{font:inherit;min-width:140px;flex:1;padding:8px 12px;border:1px solid #b8c6c4;border-radius:7px}#next{font-weight:600}header{padding:9px 2vw}aside{padding-bottom:6px}#scenario{margin-bottom:4px}#save{background:#ffe8b1;border-color:#ecd49a;color:#2d281c}#why{margin:7px 0}#why label{font-weight:600}#note{flex:1}.frame{height:clamp(460px,62vh,940px)}@media(max-width:860px){header b{font-size:17px}#why label{display:none}}</style>""")
s=s.replace('<article>',"""<div class=row id=why><label for=reason>Review note</label><input id=reason placeholder="Optional · What made one version easier to use?" maxlength=400><button id=next>Next pair →</button><button id=save>Export votes</button></div><article>""").replace('<footer><div id=note></div><button id=save>Export votes</button></footer>','<footer><div id=note></div>Votes and notes stay in this tab until you export. Refresh clears them.</footer>')
s=s.replace('One build received UX Instinct automatically. Neither received design guidance.','Compare fresh baselines with the revised skill or compare the previous skill with the revised skill. The revised builds are shared across modes. Both sides use the same model and business prompt without design references. The side order is randomized.').replace('choice={},zoom','choice={},notes={},zoom')
s=s.replace("const key=()=>[app,", "const key=()=>[$('mode').value,app,")
s=s.replace("Object.keys(choice).length+' / 24 pairs judged'", "Object.keys(choice).filter(x=>x.startsWith($('mode').value+'|')).length+' / 24 judged in this mode'").replace("r.arm==='alone'?'No skill':'UX Instinct'","r.arm==='alone'?'No skill':r.arm==='previous'?'Previous skill':'Revised skill'")
s=s.replace("expand(-1);revealed=false;", "expand(-1);revealed=false;$('reason').value=notes[key()]||'';").replace("$('model').onchange=", "$('mode').onchange=$('model').onchange=")
s=s.replace('Select two orders. Search for Juniper, clear the query and check the selection. Open details and use Back.','Select two orders, change pages and return. Search for Juniper and clear the query. Which orders remain selected?').replace('Add two of the same item, then remove the line. Try to recover both units. Use TRAIL10 at checkout.','Add two units, remove the item and try to recover both. Also try reducing the last unit to zero.')
s=s[:s.index("$('save').onclick=")]+r"""
$('reason').oninput=()=>notes[key()]=$('reason').value;
$('next').onclick=()=>{
 const keys=[];for(const m of $('model').options)for(const r of $('rep').options)for(const a of Object.keys(apps))keys.push([$('mode').value,a,m.value,r.value].join('|'));
 const start=keys.indexOf(key()),ordered=keys.slice(start+1).concat(keys.slice(0,start));
 const [,a,m,r]=(ordered.find(x=>choice[x]===undefined)||ordered[0]).split('|');
 app=a;$('model').value=m;$('rep').value=r;read()
};
function cell(v){
 let s=String(v??'');if(/^\s*[=+\-@]/.test(s))s="'"+s;
 return /[",\n\r]/.test(s)?'"'+s.replaceAll('"','""')+'"':s
}
$('save').onclick=()=>{
 const keys=Object.keys(pairs).filter(k=>choice[k]!==undefined||notes[k]);
 const votes=keys.map(k=>{const i=choice[k],pair=pairs[k], [mode,...rest]=k.split('|');return [...rest,...pair.map(x=>x.id),['A','tie','B'][i],i===undefined?'':i===1?'tie':pair[i/2].arm,mode,notes[k]].map(cell).join(',')});
 const a=document.createElement('a');a.href=URL.createObjectURL(new Blob([['app,model,run,A,B,vote,winner,comparison,note',...votes].join('\r\n')],{type:'text/csv;charset=utf-8'}));a.download='ux-instinct-v2-votes.csv';a.click();setTimeout(()=>URL.revokeObjectURL(a.href),1000)
};
read()
</script></html>"""
P('shell.html').write_text(s,encoding='utf8')
for f in ['package.py','serve.py']:
 s=rd(f).replace('from harness import','from corrected_checks import').replace("   ports[uid]=start", "   if uid in ports:continue\n   ports[uid]=start").replace(" for pair in mapping().values():\n  for x in pair:z.writestr('apps/'+x['id']+'.html',pagecode(x['id']))"," for uid in {x['id'] for pair in mapping().values() for x in pair}:z.writestr('apps/'+uid+'.html',pagecode(uid))").replace('==52','==76')
 P(f).write_text(s,encoding='utf8')
s=rd('inspect_deck.py').replace("let [a,m,r]=k.split('|');app=a","let [mode,a,m,r]=k.split('|');$('mode').value=mode;app=a").replace("if k.endswith('astra|1')","if k.startswith('base|') and k.endswith('astra|1')").replace("p.locator('#vote button').first.click();",'''p.locator('#reason').fill('Focus, then "Undo"');p.locator('#vote button').first.click();''')
P('inspect_deck.py').write_text(s)

