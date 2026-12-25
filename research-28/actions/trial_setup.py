from pathlib import Path
import json,sys
root=Path(__file__).resolve().parent
prev=root.parent/'focus'
def save(name,s):
 p=root/name
 if p.exists():assert p.read_text(encoding='utf8')==s
 else:p.write_text(s,encoding='utf8')
briefs={
 'dispatch':'Build Cue, a backstage team chat for a theater company. The three channels are Stage, Sound and Wardrobe. Include a show-week conversation archive, message search, scheduling messages for later and a scheduled list. Stage and Sound both contain a message reading exactly “House opens at seven” among their other posts. Use local data and a simulated clock for the production week.',
 'museum':'Build Cutaway, a 3D viewer for a small exhibition. Show an original modular display stand with two shelves, each holding two different objects. Include a scene tree, entity picking, camera controls and Fit All. The curator can toggle visibility for each object. Use real geometric projection and no libraries.',
 'notes':'Create Proof, a writing workspace for field notes on textile techniques. Include a list of notebooks, an editor with file recovery from snapshots, and sync history. Populate three notes with multiple past versions. Two notes have the same title in separate notebooks.'}
s=(prev/'pilot.py').read_text(encoding='utf8')
s=s[:s.index('briefs=')]+'briefs='+repr(briefs)+'\n'+s[s.index("base='Return"):]
s=s.replace('v2.8.2.zip','v2.10.zip').replace('b1bc06748fb7e9824a1caee9e08ec47c199190ee7a6259317efc8253e593aac6','5768bd4d02d1af037816049bb90893743e3ae5b19a8cad9ac7ee81647f69aa1e')
save('pilot.py',s)
s=(prev/'gallery.py').read_text(encoding='utf8')
tasks={'dispatch':('Cue','Search for “House opens at seven” and open the Sound occurrence. Go back. Schedule a post in Stage, switch rooms and try to change its time or cancel it from the scheduled list.'),'museum':('Cutaway','Pick an object on the lower shelf, find it in the scene tree and hide it. Fit the remaining objects. Pick a visible object again after changing the viewport size.'),'notes':('Proof','Change the note body. Preview a snapshot, then cancel. Restore an older version, switch notebooks and check the identically titled note before returning.')}
s=s[:s.index('tasks=')]+'tasks='+repr(tasks)+'\n'+s[s.index('def compile_gallery'):]
save('gallery.py',s)
for name in ['harness.html','gallery.template.html','visual.py']:
 save(name,(prev/name).read_text(encoding='utf8').replace('2.8.2','2.10'))
import pilot
for k,v in briefs.items():
 ids,body=pilot.route.select(v)
 print(k,ids,len(body))
(root/'briefs.json').write_text(json.dumps(briefs,indent=2))

