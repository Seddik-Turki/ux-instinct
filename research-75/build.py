from pathlib import Path
import zipfile,hashlib
base=Path('../research-72/UX-Instinct-v2.16.2-preview.zip')
assert hashlib.sha256(base.read_bytes()).hexdigest()=='8463f910b5226a48f0f8f03a8493e505ac0c3236a5e59ed17677648a744f2c73'
with zipfile.ZipFile(base) as z:
 z.extractall('baseline')
 files={k:z.read(k) for k in z.namelist()}
def sub(k,a,b):
 assert files[k].count(a.encode())==1,(k,a)
 files[k]=files[k].replace(a.encode(),b.encode())
for folder in ['package/','ux-instinct/scripts/']:
 k=folder+'route.py'
 sub(k," pending=r'(?:replies|messages?|posts?)", " pending=r'(?:(?:holds?|queues?) (?:replies|messages?|posts?) (?:until|till|for)|(?:replies|messages?|posts?)")
 sub(k,"are held) (?:until|for|till)'","are held) (?:until|for|till))'")
 sub(k,'Escape reverts the active drag. Undo one move per release. Keep camera separate.','For object edits, commit once on release. Escape, cancel, lost capture or blur restore pose and preserve redo. Keep camera separate.')
 sub(k,"  if has(moving+r' ",r"""  actors=r'(?:users?|visitors?|artists?|designers?|people|staff|directors?|players?|crews?|shoppers?|editors?|you)'
  passive=objects+r' (?:can be|may be|is|are) (?:dragged|moved|repositioned|rearranged|rotated|slid|placed)'
  direct=r'(?:(?:draggable|movable|repositionable) |(?:'+actors+r' (?:slides|drags|moves|repositions|rearranges|rotates) |'+moving+r' each of )(?:the |a |an |selected ){0,2})'+objects
  automatic=r'(?:automatically|by (?:a |the )?(?:script|timer|system)|on load|without user input)'
  if has(automatic,text) and not has(actors+r' (?:can |may )?'+moving,text):
   passive=r'(?!)'
  if has(passive+'|'+direct,text) and not has(r'(?:without|no|cannot|can.t|omit|avoid|exclude|disable|never|not) (?:any )?(?:'+direct+'|'+passive+')',text):
   include('manipulation')
   include('media')
  if has(moving+r' """)
 sub(folder+'library.json','Snapshot on grab. Escape restores the pose and ends capture. Clear on release, blur, cancel or lost capture. Commit each changed drag as one scene undo step.', 'For edits, snapshot on grab. Owner release commits a change as one scene undo step. Earlier Escape, cancel, blur or lost capture restores pose and preserves redo. Ignore late events.')
sub('PROJECT-COMPACT.md','Commit a changed drag on release as one undo step. While dragging, Escape restores the starting pose and ends capture. Finish on cancel, lost capture or blur without stray motion.', 'Commit a change once on the owning pointer’s release. On earlier Escape, cancellation, lost capture or blur, restore the pose and preserve redo. End capture and ignore late events.')
sub('README.md','2.16.2 preview','2.16.3 preview')
sub('README.md','The editor fallback now','For 3D object edits, interrupted previews now roll back while keeping redo. Test move, undo, interrupted drag, redo. The editor fallback now')
files['test_interrupt.py']=Path('test_interrupt.py').read_bytes()
dest=Path('UX-Instinct-v2.16.3-preview.zip')
with zipfile.ZipFile(dest,'w') as z:
 for k,v in sorted(files.items()):z.writestr(zipfile.ZipInfo(k),v,compress_type=zipfile.ZIP_DEFLATED)
with zipfile.ZipFile(dest) as z:
 assert z.testzip() is None
 z.extractall('release')
print(hashlib.sha256(dest.read_bytes()).hexdigest())
