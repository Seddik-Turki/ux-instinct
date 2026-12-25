from pathlib import Path
import shutil
base=Path('../research-414/fix');dest=Path('candidate');dest.mkdir(exist_ok=True)
s=(base/'route.py').read_text(encoding='utf8')
anchor='def angular_checks(matched,detail):'
s=s.replace(anchor,Path('detect.py').read_text(encoding='utf8')+'\n'+anchor)
a='   cue=angular_checks(matched,detail)'
assert s.count(a)==1
s=s.replace(a,a+"""
   if scene_text_restore(msg):
    note=' Clone saved text. Archive edits before restore. Restore text editions in one Undo from either field. Keep pose and chat. Offer Undo. Test reopen.'
    if len(cue+note)>LIMIT:
     cue=cue.replace('Test single-line Enter and Send separately on unchanged restored drafts.', 'Test Enter and Send on restored drafts.').replace('Type both, undo prose only. ', '')
    if len(cue+note)<=LIMIT:cue+=note""")
(dest/'route.py').write_text(s,encoding='utf8')
shutil.copyfile(base/'library.json',dest/'library.json')

