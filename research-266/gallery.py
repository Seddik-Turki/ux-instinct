from pathlib import Path
old=Path('../research-265')
def get(f):return (old/f).read_text(encoding='utf8')
def put(f,s):Path(f).write_text(s,encoding='utf8')
s=get('compare.py')
s="""from pathlib import Path
import sys,re,json
lab=Path.cwd()
sys.path.insert(0,str(lab.parent/'research-244'))
from preview import preview
import inspect_runs as obs
root=lab
def get(p):return p.read_text(encoding='utf8')
def build(page,base):
 apps=[];samples=[]
 for key in ('original','adjusted'):
  apps.append(preview(lab/(key+'.html')))
  samples.append({m:obs.present(obs.trial(key,m),m) for m in obs.modes})
 rows=[dict(id='save266',model='gpt-6.3-astra',label='Nightjar · Saving notes',task='Use the recorded tests to see how a second tab affected messages and notes. The live previews each simulate a single tab.',apps=apps,samples=samples)]
"""+s[s.index(' s=get(root.parent'):]
put('compare.py',s.replace('265','266').replace('Send then save','Saving notes').replace("'Skill on ','Skill on '","'Skill on ','Adjustment on '").replace('Rate design first.','The versions differ only in saving.'))
s=get('inspect_runs.py')
s=s[:s.index('def trial')].replace('def present(d):','def sent(d):')
s+="""
modes+=['clear','replace','idle','chat']
def trial(key,m):
 d=read(Path(key+'.'+m))
 assert d['source']==read(Path(key+'.json'))['output'] and d['setup'] and not d['errors']
 return d
def present(d,m):
 if m in ('online','offline'):return sent(d)
 if m in ('clear','replace'):
  return [[d[k] or 'Empty','—',('Saved' if d['notes'] else 'Lost edit') if k=='after' else 'Original'] for k in ['initial','peer','writer','before','after']]
 return [[d[k]['text'],d[k]['range'] or 'None','Yes' if d[k]['focus'] else 'No'] for k in ['selected','returned','replaced','undo','redo']]+[[d['saved'],'Chat draft',d['draft'] or 'Empty']]
"""
put('inspect_runs.py',s)
put('replay.html',get('replay.html').replace('</select>','<option value="clear">Clear draft</option><option value="replace">Replace draft</option><option value="idle">Leave tab idle</option><option value="chat">Edit while typing</option></select>'))
s=get('replay.js')
s=s.replace('count=8;',"""count=records[index].samples[0][mode].length;
 const heads=document.querySelectorAll('#replay th');
 const titles=count===6?['Document',step===5?'Field':'Selection',step===5?'Restored':'Focus']:['Draft','Signal 419','Notes'];
 titles.forEach((text,i)=>heads[i+1].textContent=text);""")
s=s.replace(" $('backStep').disabled=step===0;", """ if(count===5){
  $('story').textContent='Open two tabs with a draft. '+(mode==='clear'?'Erase it.':'Type Signal 580 instead.')+' Save notes in the other tab and close both.';
  $('move').textContent=(step+1)+' / 5 · '+['Write draft','Second tab opens','Change draft','Second tab before edit','Reopen'][step];
 }
 if(count===6){
  $('story').textContent='Select Pollen. '+(mode==='chat'?'Type Signal 419 in another tab.':'Leave another tab idle.')+' Replace the word with Willow. Undo, redo and save.';
  $('move').textContent=(step+1)+' / 6 · '+['Select','Return','Replace','Undo','Redo','Reopen'][step];
 }
 $('backStep').disabled=step===0;""")
put('replay.js',s)
s=get('check_sequence.py').replace('265','266').replace('for i in range(8)','for i in range(1)').replace("'nudge':'control'","'adjusted':'original'").replace('prefix+a','a').replace("range(8):","range(len(present(trial('original',mode),mode))):").replace("present(trial(n,name,mode))","present(trial(name,mode),mode)").replace('==512','==152')
put('check_sequence.py',s)
put('ballot_test.py',Path('../research-262/ballot_test.py').read_text().replace('262','266'))
