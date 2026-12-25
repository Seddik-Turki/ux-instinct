from overlap import *
out99=work/'outputs'
modes={'fresh':'Fresh start','restore':'Reopen after restore','click':'Send · two tabs','restart':'Reopen two drafts','intervene':'While Send is held'}
def pairs108(base,new):
 for model in ['astra','sol']:
  prefix='cue-'+model+'-'
  yield [item(prefix+base),item(prefix+new)]
def result(f,case):
 folder=work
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
 records=[]
 for pair in pairs108(base,new):
  meta=[verify(f) for f in pair]
  assert meta[1]['hint']==get(work/('proposed.txt' if new=='pinned' else 'packaged.txt')).strip()
  states=[{case:result(f,case)['saved'] if case!='fresh' else [] for case in modes} for f in pair]
  task='In Reopen after restore, look for Opal 942 in Moon Hotel chat. The notes should show an older version. Can you find the newer text beginning with Saffron 681 in version history? If the app only offered previews, the notes still begin with Saffron. Try your own edit and restore on Fresh start, then undo. In While Send is held, step through the recorded first tab as the second tab saves Opal 942. The first draft should stay Saffron until release. After reopening, look for one sent Saffron and a draft Opal. In Send, look for one sent Saffron and an unsent Opal. In Reopen two drafts, look for Saffron in Moon Hotel and Opal in Glass Garden.'
  records.append(dict(id=pair[0].stem+'-'+new,model=meta[0]['model'],label='Cuehouse · '+str(len(records)+1),apps=[render(get(f)) for f in pair],states=states,task=task,moments=[steps(f) for f in pair],stopped=[result(f,"click")["before"]!=[a,b] for f in pair]))
 s=get(work.parent/'research-58/review.template.html')
 s=s.replace('58-v1','108-'+page+'-v1').replace('snapshot-58','snapshot-63').replace('storage-58','storage-63').replace('Round 58','Round 108 · Cuehouse · '+page).replace('round58.csv','round108-'+page+'.csv').replace('Skill on ','Revised on ').replace('trial,model,skill','trial,model,revised')
 s=s.replace('<details>','<div class="row"><label>Saved outcome <select id="scenario">'+''.join(f'<option value="{k}">{label}</option>' for k,label in modes.items())+'</select></label></div><details>')
 s=s.replace('let r=records[index];',"""let r=records[index];const scenario=$('scenario').value;""")
 s=s.replace("$('reset').onclick=load;","$('scenario').onchange=load;$('reset').onclick=load;")
 s=s.replace("f.isConnected&&f.offsetWidth&&f.offsetHeight","f.isConnected").replace('renderFrame(f,src,[])','renderFrame(f,src,r.states[i===sides[index]?1:0][scenario])')
 s=s.replace('s.append(f);', '''if(scenario==="click"&&r.stopped[i===sides[index]?1:0]){const msg=document.createElement("p");msg.className="halt";msg.textContent="Send skipped. The second tab replaced the first draft before the click.";msg.style.cssText="font-size:14px;margin:6px 0;color:#804020";s.append(msg)}
 if(scenario==='intervene'){
  let k=0;
  const data=r.moments[i===sides[index]?1:0],box=document.createElement('div');
  box.style.cssText='border:1px solid #bfd3ca;border-radius:10px;background:#f5faf7;padding:12px;margin:8px 0 12px';
  box.innerHTML='<div style="font-size:12px;color:#375748">RECORDED FIRST TAB</div><b></b><p aria-live="polite" class="moment" style="margin:6px 0;font-size:14px"></p><button class="nextMoment"></button>';
  const btn=box.querySelector('button');
  function show(){box.querySelector('b').textContent=(k+1)+' / 4 · '+['Before press','Other tab saves Opal','After release','After reopening'][k];box.querySelector('p').textContent=data[k];btn.textContent=k===3?'Start over':'Next step'}
  btn.onclick=()=>{k=(k+1)%4;show()};show();s.append(box)
 }
 s.append(f);''')
 s=re.sub(r'<small>Both revisions.*?</small>','<small>Rate appearance first. Saved outcomes replay local browser storage from the tests. The stepper shows recorded values. The demo below always opens at the final state. Undo history can be tested on a live edit. Switching outcomes resets both panels. All sends stay in the demo.</small>',s)
 (work/(page+'.html')).write_text(s.replace('__RECORDS__',json.dumps(records).replace('<',r'\u003c')),encoding='utf8')
if __name__=='__main__':
 for page,args in groups.items():build(page,*args)
