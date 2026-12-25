from pathlib import Path
import os,sys
here104=Path.cwd()
os.chdir('../research-101')
sys.path.insert(0,str(Path.cwd()))
from overlap import *
out99=work/'outputs'
modes={'fresh':'Fresh start','stale':'One draft · two tabs','repeat':'Two intentional sends'}
def pairs104(base):
 for model in ['astra','sol']:
  prefix='cue-'+model+'-'
  yield [item(prefix+base),item(prefix+'durable')]
def result(f,case):
 return read(here104/'outputs'/(f.stem+'.'+case))
def label(f,case):
 if case=='fresh':return ''
 d=result(f,case)
 if 'issue' in d:
  assert f.stem=='cue-sol-control' and 'AssertionError' in d['issue']
  return 'No replay. The Offline switch reset. Try the live demo below.'
 if not d['eligible']:return 'The second tab opened without the draft. Only the first send ran.'
 if case=='stale':return 'The second tab still offered Send. The test retried it.' if d['retry'] else 'The second tab no longer offered the same send.'
 return 'The same text was typed again after reopening.'
def build(page,base):
 records=[]
 for pair in pairs104(base):
  meta=[verify(f) for f in pair]
  assert meta[1]['hint']==get(work/'proposed.txt').strip()
  states=[{case:result(f,case).get('saved',[]) if case!='fresh' else [] for case in modes} for f in pair]
  task='Check Moon Hotel. One draft should leave one copy of Saffron 681 after reconnecting. Two intentional sends should leave two. The composer should be empty and nothing should appear in Glass Garden. Check the status above each demo before judging.'
  records.append(dict(id=pair[0].stem+'-durable',model=meta[0]['model'],label='Cuehouse · '+str(len(records)+1),apps=[render(get(f)) for f in pair],states=states,task=task,info=[{case:label(f,case) for case in modes} for f in pair]))
 s=get(work.parent/'research-58/review.template.html')
 s=s.replace('58-v1','104-'+page+'-v1').replace('snapshot-58','snapshot-63').replace('storage-58','storage-63').replace('Round 58','Round 104 · Cuehouse · '+page).replace('round58.csv','round104-'+page+'.csv').replace('Skill on ','Revised on ').replace('trial,model,skill','trial,model,revised')
 s=s.replace('<details>','<div class="row"><label>Saved outcome <select id="scenario">'+''.join(f'<option value="{k}">{label}</option>' for k,label in modes.items())+'</select></label></div><details>')
 s=s.replace('let r=records[index];',"""let r=records[index];const scenario=$('scenario').value;""")
 s=s.replace("$('reset').onclick=load;","$('scenario').onchange=load;$('reset').onclick=load;")
 s=s.replace("f.isConnected&&f.offsetWidth&&f.offsetHeight","f.isConnected").replace('renderFrame(f,src,[])','renderFrame(f,src,r.states[i===sides[index]?1:0][scenario])')
 s=s.replace('s.append(f);',"""const status=document.createElement('p');status.textContent=r.info[i===sides[index]?1:0][scenario];status.style.cssText='font-size:14px;margin:6px 0';s.append(status,f);""")
 s=re.sub(r'<small>Both revisions.*?</small>','<small>Rate appearance first. Saved outcomes replay local browser storage from the tests. When offline mode failed the fresh demo appears with an explanation. Switching outcomes resets both panels. All sends stay in the demo.</small>',s)
 (here104/(page+'.html')).write_text(s.replace('__RECORDS__',json.dumps(records).replace('<',r'\u003c')),encoding='utf8')
if __name__=='__main__':
 build('Review','control')
 build('Revision','bound')

