from pathlib import Path
old=Path('../research-241')
def get(name):return (old/name).read_text(encoding='utf8')
def put(name,s):Path(name).write_text(s,encoding='utf8')
s=get('replay.html')
s=s[:s.index('<option')]+''.join(f'<option value="{key}">{title}</option>' for key,title in [('back','Browser Back · 1'),('back2','Browser Back · 2'),('awake','Switch tabs · 1'),('awake2','Switch tabs · 2')])+s[s.index('</select>'):]
put('replay.html',s.replace('Chat focus','Signal 419').replace('In log?','Pine in log?'))
s=get('replay.js')
put('replay.js',"""let step=0;
function drawSequence(){
 const mode=$('method').value,count=8,back=mode.startsWith('back');
 $('story').textContent='Send Signal 419 offline. Open a second tab. Type Pine 826 in the first without sending it. '+(back?'Navigate away in the first tab, reconnect in the second and go Back in the first.':'Reconnect in the second tab and switch back to the first.');
 $('move').textContent=(step+1)+' / 8 · '+['Writer sends offline','Second tab opens','Writer types a draft','Second tab reconnects',back?'Writer returns via Back':'Writer regains focus','Writer closed · second tab','Both closed · reopen','Switch project'][step];
 $('explain').textContent='Gold marks changes between observations, including tab switches. In chat means one visible copy without a queue label. Use ← and → on the replay buttons.';
"""+s[s.index(" $('backStep').disabled=step===0;"):])
s=get('compare.py')
s="""from inspect_runs import *
import re
root=Path.cwd()
def get(p):return p.read_text(encoding='utf8')
def build(page,base):
 rows=[]
 for n,title in [(234,'Floret'),(244,'Nightjar')]:
  data=read(Path(f'previews-{n}.json'))
  for i in range(4):
   name='show'+str(1+i//2)+'-'+('astra' if i%2==0 else 'sol')
   apps=[];sequences=[]
   for arm in ['control','nudge']:
    key=name+'-'+arm
    m,html=data[key]
    apps.append(html)
    sequences.append({mode:present(trial(n,key,mode)) for mode in modes})
   task='Try sending offline, then start a second draft. Can you tell which message will go out? Open the recorded test to see what happened when another tab reconnected.'
   rows.append(dict(id=f'delay{n}-'+name+'-control-nudge',model=m,label=title+' · Pair '+str(i+1),task=task,apps=apps,samples=sequences))
"""+s[s.index(' s=get(root.parent'):]
s=s.replace('241','249').replace('Floret · Draft history','Offline handoff').replace('2.17.51 on ','Skill on ')
s=s[:s.index('Rate design first')]+'Rate design first. Each preview simulates its own storage. The recorded test used two real tabs per app. Restart pair clears both previews.'+s[s.index('</small>\',s)'):]
put('compare.py',s)
put('ballot_test.py',get('ballot_test.py').replace('241','249'))
s=get('check_sequence.py')
s='from inspect_runs import *\nfrom playwright.sync_api import sync_playwright\n'+s[s.index('checks=[]'):]
s=s[:s.index('    order=')]+"""    n=234 if i<4 else 244
    prefix='show'+str(1+(i%4)//2)+'-'+('astra' if i%2==0 else 'sol')+'-'
    order=[prefix+a for a in p.evaluate("[0,1].map(j=>j===sides[index]?'nudge':'control')")]
"""+s[s.index('    assert not p.locator'):]
s=s[:s.index('       if name')]+"""       expected=present(trial(n,name,mode))[t]
"""+s[s.index('       assert rows'):]
put('check_sequence.py',s.replace('241','249').replace('range(4)','range(8)').replace('range(7)','range(8)').replace('448','1024').replace("mode=='pending'","mode=='back'"))
