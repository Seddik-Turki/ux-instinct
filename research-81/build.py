import hashlib,zipfile,json
from pathlib import Path
base=Path('../research-79/UX-Instinct-v2.16.4-preview.zip')
assert hashlib.sha256(base.read_bytes()).hexdigest()=='84503d2cd8ad9a50662919410d07c77d21379938e14c8e21b68e98abec280222'
with zipfile.ZipFile(base) as z:
 z.extractall('baseline')
 files={k:z.read(k) for k in z.namelist()}
def sub(k,a,b):
 assert files[k].count(a.encode())==1,(k,a)
 files[k]=files[k].replace(a.encode(),b.encode())
cue='Exclude IME preedit from drafts and undo. Confirm once. Cancel keeps redo.'
for folder in ['package/','ux-instinct/scripts/']:
 k=folder+'library.json'
 old=next(x['text'] for x in json.loads(files[k]) if x['id']=='editor')
 new='In a focused editor with Save, intercept Ctrl/Cmd+S for it. Preserve typing and native undo. '+cue+' Capture selection before dialogs. Restore range and focus on dismissal.'
 assert len(new)<=len(old)
 sub(k,old,new)
 k=folder+'route.py'
 sub(k,' # Keep optional details',""" if 'reviewedits' in ids and 'editor' not in ids:
  note='"""+cue+"""'
  if len(body)+len(note)+1<=LIMIT:body+=chr(10)+note
 # Keep optional details""")
 sub(k,'Undo text and review together. Reopen eligible drafts with the decision and earlier typing intact, separate from saved versions.', 'Undo text and review together. Reopen drafts with decision and prior typing, apart from versions. Exclude IME preedit from saves.')
 sub(k,"  ('reviewedits','Undo a review decision together with its text. Keep earlier typing intact.'),","""  ('reviewedits','Undo the review decision and text together. Keep earlier typing. Exclude IME preedit from saves and undo.'),
  ('editor','Keep native undo. Exclude IME preedit from drafts and history. Confirm once. Cancel keeps redo.'),""")
guide=Path('../research-80/candidate.md').read_text(encoding='utf8').strip()
sub('PROJECT-COMPACT.md','- Writing. ','- Writing. '+guide+' ')
sub('ux-instinct/references/field.md','## editor · Specify how','## editor · '+guide+'\n\nConfirm 港 after converting みなと. One undo should restore the earlier typing. Verify that an interrupted draft contains no intermediate spelling. Undo an accepted proposal, cancel conversion and redo the proposal.\n\n## editor · Specify how')
sub('README.md','2.16.4 preview','2.16.5 preview')
sub('README.md','Keep text under IME','In editors, keep provisional IME text out of recovery and history. Confirm once and preserve redo on cancel. Keep text under IME')
files['test_editor_ime.py']=Path('test_editor_ime.py').read_bytes()
sub('test_preedit.py',"   self.assertNotIn('IME preedit',route.deferred(q))","""   ids,body=route.select(q)
   self.assertFalse({'chat','outbox'} & set(ids))
   self.assertNotIn('IME preedit local',route.deferred(q))
   if 'text editor' in q:
    self.assertIn('Exclude IME preedit',body)
    self.assertIn('native undo',body)
   else:
    self.assertNotIn('IME preedit',route.deferred(q))""")
for folder in ['package/','ux-instinct/scripts/']:
 sub(folder+'route.py'," if active & {'framing','picking'}:include('media')",r""" if active & {'framing','picking'}:include('media')
 if 'edits' in active and not readonly and has(r'writing (?:app|workspace)',text) and not has(r'analytics|usage report|marketing|landing page|statistics|dashboard',text):
  include('editor')""")
 sub(folder+'route.py','Reopen drafts with decision and prior typing, apart from versions.', 'Reopen eligible drafts with decision and typing apart from versions.')

dest=Path('UX-Instinct-v2.16.5-preview.zip')
with zipfile.ZipFile(dest,'w') as z:
 for k,v in sorted(files.items()):z.writestr(zipfile.ZipInfo(k),v,compress_type=zipfile.ZIP_DEFLATED)
with zipfile.ZipFile(dest) as z:
 assert z.testzip() is None and all(z.read(k)==v for k,v in files.items())
 z.extractall('release')
print(len(new),hashlib.sha256(dest.read_bytes()).hexdigest())
