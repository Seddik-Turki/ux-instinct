from pathlib import Path
import re
get=lambda f:Path(f).read_text(encoding='utf8')
s=get('../research-284/replay.html')
s=re.sub(r'<option value="handoff".*?</select>',r'<option value="row">Pick Iris from inventory</option></select>',s)
s=s.replace('Ember','Poppy').replace('Cobalt','Iris').replace('Sunbeam','Honey')
Path('replay.html').write_text(s,encoding='utf8')
s=get('../research-284/replay.js').replace('pedestal','planter').replace('Starting gallery','Starting pavilion')
s=s[:s.index('cues.handoff')]+"""cues.row=['Starting scene.','Click Iris in the inventory.','Tap Right once.','Undo.','Redo.'];
"""+s[s.index('let step='):]
s=re.sub("const key=mode==='near'.*?mode!==","const key=mode!==",s)
s=s.replace('if(failed){','if(failed||!trace){').replace('Stage failed to render','Action unavailable in this app')
Path('replay.js').write_text(s,encoding='utf8')
s=get('compare.py')
assert 'trace=' not in s
s=s.replace('rows=[]',"""from traces import *
assert read(root/'freeze.json')==json.loads(json.dumps(sign()))
rows=[]""").replace('apps=[];','apps=[];trace=[];').replace('   apps.append',"""   assert meta['hint']==('' if arm=='control' else get(root/'revised.txt').strip())
   trace.append(probe(f))
   apps.append""").replace('apps=apps,','apps=apps,trace=trace,')
s=s.replace("Path('Review.html').write_text","""s=s.replace('</details>',get(lab/'replay.html')+'</details>',1).replace('function load(){',get(lab/'replay.js')+'\\nfunction load(){drawSteps();',1)
Path('Review.html').write_text""")
Path('compare.py').write_text(s,encoding='utf8')

