from pathlib import Path
base=Path('../research-338')
num=Path.cwd().name.split('-')[-1]
def source(name):return (base/name).read_text(encoding='utf8')
def put(name,s):Path(name).write_text(s,encoding='utf8')
groups={'Rotate':[('turn.top','Start'),('turn.grab','Grab'),('turn.turn','Turn 32°'),('turn.drop','Release'),('turn.undo','Undo'),('turn.redo','Redo')],'Interruption':[('cancel.escape','Escape'),('cancel.drop','Late release')],'Resize':[('resize.turn','Hold'),('resize.resize','Narrow window'),('resize.tiny','Move 2 px'),('resize.drop','Release')],'Brief and chat':[('written','Write both'),('back','Undo brief'),('forward','Redo brief'),('sent','After send and undo')]}
steps=[key for g in groups.values() for key,txt in g]
old="['held', 'focus', 'drop', 'written', 'undo', 'redo']"
s=source('compare.py').replace("sys.path.insert(0,str(lab.parent/'research-337'))","").replace(old,repr(steps)).replace("image=lab/","image=out/")
s=s.replace('338',num).replace('Interruption · Pair','Pinwheel · Pair').replace('Same builds as Flytower 337. Replay shows native browser recordings.','Replay shows native browser captures.').replace('Interruptions','Pinwheel')
s=s[:s.index("task='Edit the script")]+"""task='Try the top view. Drag the blue leaf, press Escape before release, then try a second turn and undo. Edit the brief and chat. Does undo stay in the right field?'))
"""+s[s.index(" s=get(root.parent/"):]
put('compare.py',s)
s=source('visual.html')
options=''.join('<optgroup label="'+group+'">'+''.join('<option value="'+key+'">'+txt+'</option>' for key,txt in g)+'</optgroup>' for group,g in groups.items())
s=s[:s.index('<optgroup')]+options+s[s.index('<optgroup label="Window widths">'):]
put('visual.html',s)
put('visual.js',source('visual.js'))
for name in ['steps_test.py','ballot_test.py','live_tab.py']:
 s=source(name).replace('338',num).replace('Lantern','Pinwheel').replace('from interrupt import *','from workflow import *').replace(old,repr(steps)).replace("lab/(version+","out/(version+")
 s=s.replace("if k=='note' and 'edit' in cfg[n]:act(z,n,'edit')","if k=='note' and 'edit' in cfg[n] and (not loc(z,n,k).is_visible() or loc(z,n,k).evaluate('e=>e.readOnly')):act(z,n,'edit')")
 put(name,s)
