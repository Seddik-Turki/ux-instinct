import sys
from pathlib import Path
lab=Path.cwd()
sys.path.insert(0,str(lab.parent/'research-244'))
from common import *
src=out/'show1-sol-nudge.html'
raw=get(src)
assert raw.count('  @media (max-height: 580px) {')==1
style='''  @media (max-width: 470px) {
    .episode-tab { flex-direction: column; align-items: center; gap: 5px; padding: 5px 3px; text-align: center; }
    .episode-tab > span { min-width: 0; max-width: 100%; }
    .episode-tab strong { overflow-wrap: anywhere; font-size: 13px; }
    .episode-tab .thumb { inline-size: 100%; block-size: 34px; flex-basis: 34px; }
  }
'''
fixed=lab/'stack.html'
fixed.write_text(raw.replace('  @media (max-height: 580px) {',style+'  @media (max-height: 580px) {'),encoding='utf8')
fixed.with_suffix('.json').write_text(json.dumps(dict(source=matches(src)['output'],output=sha(fixed.read_bytes()))))
check=r"""()=>{
 const tabs=[...document.querySelectorAll('.episode-tab')],data=[];
 for(const [i,tab] of tabs.entries()){
  const b=tab.getBoundingClientRect(),t=tab.querySelector('strong'),r=document.createRange();r.selectNodeContents(t);
  const fragments=Array.from(r.getClientRects()),icons=tabs.filter(x=>x!==tab).map(x=>x.querySelector('.thumb').getBoundingClientRect());
  const gap=(a,b)=>Math.max(a.left-b.right,b.left-a.right,a.top-b.bottom,b.top-a.bottom);
  data.push({title:t.textContent,lines:fragments.length,over:Math.round(Math.max(0,...fragments.flatMap(x=>[b.left-x.left,x.right-b.right]))*10)/10,gap:Math.round(10*Math.min(...fragments.flatMap(x=>icons.map(y=>gap(x,y)))))/10})
 }
 return data
}"""
with sync_playwright() as pw:
 b=pw.chromium.launch(channel='msedge')
 for f,kind in [(src,'original'),(fixed,'stack')]:
  with application(b,f,390) as (tab,errors):
   p=tab()
   p.set_default_timeout(9800)
   p.wait_for_timeout(960)
   rows=[]
   for lang in ['english','arabic']:
    if lang=='arabic':p.click('#arabic');p.wait_for_timeout(550)
    for width in [320,340,360,375,380,381,385,390,393,400,410,414,430,450,470,471,480,520]:
     p.set_viewport_size(dict(width=width,height=860))
     p.wait_for_timeout(160)
     tabs=p.evaluate(check)
     assert len(tabs)==3
     rows.append(dict(width=width,lang=lang,tabs=tabs,over=max(x['over'] for x in tabs),gap=min(x['gap'] for x in tabs)))
     if width in [320,381,390,470,471]:
      p.locator('.rail').screenshot(path=lab/f'{kind}-{lang}-{width}.png')
   assert not errors,errors
   (lab/f'{kind}-results.json').write_text(json.dumps(rows,indent=2))
   print(kind,len(rows),[(x['lang'],x['width'],x['gap']) for x in rows if x['over']>1],flush=True)
 b.close()
