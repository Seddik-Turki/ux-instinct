from pathlib import Path
base=Path('../research-107')
for f in ['qa.py','ballot_test.py','review.py']:
 s=(base/f).read_text(encoding='utf8').replace('107','108')
 if f=='qa.py':
  s=s.replace("base='control' if page=='Review' else 'recoverable' if page=='Original' else 'durable'",'base,new=groups[page]').replace('pairs108(base)','pairs108(base,new)').replace("('click','key','restore')","('click','key','restore','intervene')")
  s=s.replace("      t.elem(frame,'moon').click()", """      if mode=='intervene':
       panel=p.locator('#panels > section').nth(j)
       for tick,expected in enumerate(steps(selected)):
        assert panel.locator('.moment').inner_text()==expected,(selected.stem,tick)
        panel.locator('.nextMoment').click()
      t.elem(frame,'moon').click()""")
 if f=='review.py':
  s=s.replace("'restart':'Reopen two drafts'","'restart':'Reopen two drafts','intervene':'While Send is held'").replace('pairs108(base)','pairs108(base,new)').replace("prefix+'compact'","prefix+new")
  s=s[:s.index(' folder=')]+""" folder=work
 if f.stem.endswith('control'):
  folder=work.parent/'research-105' if case=='restore' else recent if case=='click' else work.parent/'research-107' if case=='intervene' else last
 return read(folder/'outputs'/(f.stem+'.'+case))
def steps(f):
 d=result(f,'intervene')
 def status(v):
  return 'Draft '+(v[1] or 'empty')+' · Sent '+str(v[2])+' Saffron, '+str(v[3])+' Opal'
 return [status(d['before'][0]),status(d['during'][0]),status(d['after']),status(d['moon'])]
groups={'Review':('control','pinned'),'Revision':('packaged','pinned'),'Original':('control','packaged')}
def build(page,base,new):
"""+s[s.index(' records=[]'):]
  s=s.replace("get(work/'proposed.txt')","get(work/('proposed.txt' if new=='pinned' else 'packaged.txt'))").replace("+'-compact'","+'-'+new").replace('states=states,task=task','states=states,task=task,moments=[steps(f) for f in pair]').replace('In Send,','In While Send is held, step through the recorded first tab as the second tab saves Opal 942. The first draft should stay Saffron until release. After reopening, look for one sent Saffron and a draft Opal. In Send,')
  s=s.replace('}s.append(f);',"""}
 if(scenario==='intervene'){
  let k=0;
  const data=r.moments[i===sides[index]?1:0],box=document.createElement('div');
  box.style.cssText='border:1px solid #bfd3ca;border-radius:10px;background:#f5faf7;padding:12px;margin:8px 0 12px';
  box.innerHTML='<div style="font-size:12px;color:#375748">RECORDED FIRST TAB</div><b></b><p aria-live="polite" class="moment" style="margin:6px 0;font-size:14px"></p><button class="nextMoment"></button>';
  const btn=box.querySelector('button');
  function show(){box.querySelector('b').textContent=(k+1)+' / 4 · '+['Before press','Other tab saves Opal','After release','After reopening'][k];box.querySelector('p').textContent=data[k];btn.textContent=k===3?'Start over':'Next step'}
  btn.onclick=()=>{k=(k+1)%4;show()};show();s.append(box)
 }
 s.append(f);""")
  s=s.replace("Restore shows the reopened document.","The stepper shows recorded values. The demo below always opens at the final state.")
  s=s[:s.index("if __name__==")]+"""if __name__=='__main__':
 for page,args in groups.items():build(page,*args)
"""
 Path(f).write_text(s,encoding='utf8')
for f in (base/'outputs').glob('*control.history'):Path('outputs',f.name).write_bytes(f.read_bytes())
