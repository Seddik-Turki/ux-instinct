from pathlib import Path
base=Path('../research-337')
def source(name):return (base/name).read_text(encoding='utf8')
def put(name,s):Path(name).write_text(s,encoding='utf8')
steps=['held','focus','drop','written','undo','redo']
s=source('compare.py').replace('from workflow import *','from check import describe\nfrom workflow import *').replace('read(lab/"freeze.json")','read(root/"freeze.json")').replace("get(lab/'revised.txt')","get(root/'revised.txt')").replace("get(lab/'peer.js')","get(root/'peer.js')")
s=s.replace('tests.append({})','tests.append(describe(f))')
old="['pick.start','pick.arrow','cancel.held','cancel.cancel','resize.held','resize.tiny','resize.drop']"
s=s.replace(old,repr(steps)).replace("image=f.with_suffix('.'+step+'.jpg')","image=lab/(f.stem+'.'+step+'.jpg')\n     assert image.exists()")
s=s.replace('peer337','peer338').replace('337-Review','338-Review').replace('round337','round338').replace('Round 337 · Linked views','Round 338 · Interruptions').replace('Four new pairs. Use Sizes & gestures to compare recorded steps.','Same builds as Flytower 337. Replay shows native browser recordings.').replace('Sizes & gestures','Replay tests').replace('Flytower · Pair','Interruption · Pair')
s=s[:s.index("task='Pick the blue")]+"""task='Edit the script, type a chat draft, then undo in the script. Did the draft survive? Try Tab and Escape while dragging the column. Replay tests shows both sequences.'))
"""+s[s.index(" s=get(root.parent/"):]
put('compare.py',s)
s=source('visual.html')
s=s[:s.index('<option value="1280"')]+'<optgroup label="Drag interruption"><option value="held">1 · Hold drag</option><option value="focus">2 · Tab away</option><option value="drop">3 · Escape and release</option></optgroup><optgroup label="Script and chat"><option value="written">1 · Edit both</option><option value="undo">2 · Undo in script</option><option value="redo">3 · Redo in script</option></optgroup><optgroup label="Window widths">'+s[s.index('<option value="1280"'):s.index('<optgroup label="Keyboard">')]+'</optgroup>'+s[s.index('</select>'):]
s=s.replace('Recorded previews','Replay tests').replace('<div id="still"','<output id="reading" aria-live="polite" style="display:block;margin-bottom:8px;line-height:1.35"></output><div id="still"').replace('96dvh - 178px','94dvh - 245px')
put('visual.html',s)
put('visual.js',source('visual.js').replace(" const img=$('photo');"," $('reading').textContent=records[index].tests[j===sides[index]?1:0][w]||'';\n const img=$('photo');"))
for name in ['steps_test.py','ballot_test.py','live_tab.py']:
 s=source(name).replace('337/','338/').replace(old,repr(steps)).replace("root.name.split('-')[-1]","'338'").replace('from common import *','from interrupt import *').replace('from workflow import *','from interrupt import *')
 if name=='steps_test.py':s=s.replace("out/(version+","lab/(version+").replace("     assert base64", """     from check import describe
     assert p.locator('#reading').inner_text()==describe(out/(version+('-nudge' if j==side else '-control')+'.html'))[w]
     assert base64""")
 put(name,s)
