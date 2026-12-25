from pathlib import Path
import json,shutil
old=Path('../research-414')
new=Path('../research-416')
for n in ['grips','selectors']:
 f=n+'.json'
 a,b=[json.loads((p/f).read_text(encoding='utf8')) for p in [old,new]]
 Path(f).write_text(json.dumps({**{k:v for k,v in a.items() if k.endswith('control')},**b},indent=2))
for k in ['adapter','frames','special','preview','compare','responsive','live_tab','steps','allFull','ballot_test','identify','live_edit']:
 f=k+'.py';s=(old/f).read_text(encoding='utf8').replace('414','421')
 if k=='steps':s=s.replace('Focused Undo','Edit after restore').replace('cross.edited','boundary.restored').replace('smoke.reload','chat.reopen')
 if k=='live_edit':s=s.replace("cfg[n]=read(f.parent.parent/'selectors.json')[n]",'')
 Path(f).write_text(s,encoding='utf8')
for f in ['visual.js','peer.js','toolbar.js','child-storage.js','allowed.json','failures.json']:
 shutil.copyfile(old/f,f)
s=(old/'common.py').read_text()
s="""from pathlib import Path
import json,hashlib,sys,re
root=Path(__file__).resolve().parent
out=root/'outputs'
out.mkdir(exist_ok=True)
get=lambda p:p.read_text(encoding='utf8')
read=lambda p:json.loads(get(p))
sha=lambda x:hashlib.sha256(x).hexdigest()
models=['gpt-6.3-astra','gpt-6.2-sol']
"""+s[s.index('import time,csv'):s.index('def field(')]+"""
sys.path.insert(0,str(root))
"""
s=s.replace("assert sha(prompt(meta['app']).encode())==meta['prompt']==read(root/'freeze.json')['prompts'][meta['app']]","""base=root.parent/('research-414' if meta['arm']=='control' else 'research-416')
 assert sha(get(base/'brief.txt').strip().encode())==meta['prompt']==read(base/'freeze.json')['prompts'][meta['app']]
 assert meta==read(base/'outputs'/f.with_suffix('.json').name)""")
Path('common.py').write_text(s)
from common import *
for n in read(root/'selectors.json'):
 for ext in ['.html','.json']:
  f=(old if n.endswith('control') else new)/'outputs'/(n+ext)
  if not (out/f.name).exists():shutil.copyfile(f,out/f.name)
 matches(out/(n+'.html'))
s=Path('../research-419/probe.py').read_text(encoding='utf8')
s=s.replace("   if m=='cross':","""   if m=='chat':
    for k,t in zip(fields,['Gold 39. ','Leaf 42. ','Send 54.']):insert(p,n,k,t)
    snap('before');click(p,n,'send');snap('sent')
    insert(p,n,'chat','Draft 67.');snap('draft')
    p.keyboard.press('Control+z');snap('undo')
    p.keyboard.press('Control+z');snap('again')
    p.keyboard.press('Control+Shift+z');snap('redo')
    p.close();p=openpage();show(p,n,'chat');snap('reopen')
   elif m=='cross':""").replace(".count('Proof 83')",".count('Send 54.' if m=='chat' else 'Proof 83')")
Path('probe.py').write_text(s,encoding='utf8')

