from pathlib import Path
f=Path('gallery_build.py')
s=f.read_text().replace('Focus intro','Focus rationale').replace('from probe import *','from motion import *')
s=s.replace('def pair(f):',"""groups.update(motion)
labels.extend(['Lower arm','Upper arm','Keyboard'])
armLabels=['Starting pose','Drag','Escape','Move and release','Reload','Commit drag','Undo','Redo']
names.extend([armLabels,armLabels,['Starting pose','Arrow tap','Hold arrow','Undo','Redo']])
def pair(f):""")
s=s.replace("   if m in ['retry','newer']:", """   if m in motion:
    assert sha(pic.read_bytes())==rec['sha']
    first,second=rec['angles']
    msg='Base '+format(first,'.2f').rstrip('0').rstrip('.')+'° · Elbow '+format(second,'.2f').rstrip('0').rstrip('.')+'°'
    edits=['Rationale','Notes','Draft']
    changed=[edits[i] for i,(x,y) in enumerate(zip(data['start']['values'],rec['values'])) if x!=y]
    msg+=' · '+(', '.join(changed)+' changed' if changed else 'All text unchanged')
    res[m+'.'+k]=(pic,msg)
    continue
   if m in ['retry','newer']:""")
f.write_text(s,encoding='utf8')

