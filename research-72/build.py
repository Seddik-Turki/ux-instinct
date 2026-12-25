from pathlib import Path
import zipfile,hashlib
base=Path('../research-70/UX-Instinct-v2.16.1-preview.zip')
assert hashlib.sha256(base.read_bytes()).hexdigest()=='bdb99ff1719aca8c225a699391578c9e1e508fa4dc9b1a32d3d554458b14c065'
with zipfile.ZipFile(base) as z:
 z.extractall('baseline')
 files={k:z.read(k) for k in z.namelist()}
s=files['package/route.py'].decode()
s=s.replace(" if not intent(text):",r""" # Scope editing to a product user. Keep direct copywriting exclusions intact.
 if has(r'(?:finish|make|build|create|implement|design) [^.!?]{0,75}(?:article|manuscript|document|text) editor',text):
  text=re.sub(r'\b((?:writers|authors|users|editors|people) (?:can |to )?)edit (?:the |an )?article\b',r'\1revise the text',text)
  text=re.sub(r'\bread-only (?:project|workspace|sandbox)\b','',text)
 if not intent(text):""")
s=s.replace("(?:edits|replacements|changes)',text)", "(?:edits?|replacements?|changes?)',text)").replace("(?:edits|changes|replacements)',text)", "(?:edits?|changes?|replacements?)',text)")
s=s.replace("restored=r'(?:","restored=r'(?:(?:has|have) (?:service|signal|coverage|reception) again|")
s=s.replace(" active={h[3] for h in hits}",r""" if has(r'(?:never|does not|do not|cannot|can.t) (?:queue|queues|hold|holds) (?:any )?(?:messages?|replies|sends?)',text):
  hits=[h for h in hits if h[3]!='outbox']
 if has(r'(?:omits?|excludes?|without|no) (?:all |any )?(?:previous|prior|older|earlier|past) versions?',text) and not has(r'(?:show|keep|view|browse) (?:a )?revision history',text):
  hits=[h for h in hits if h[3]!='versions']
 active={h[3] for h in hits}""")
s=s.replace("def fallback(ids):","""def fallback(ids):
 if 'reviewedits' in ids and ('versions' in ids or 'editor' in ids):
  return 'Undo text and review together. Reopen eligible drafts with the decision and earlier typing intact, separate from saved versions.'""")
for k in ['package/route.py','ux-instinct/scripts/route.py']:files[k]=s.encode()
files['test_recovery.py']=Path('test_recovery.py').read_bytes()
files['README.md']=files['README.md'].replace(b'2.16.1 preview',b'2.16.2 preview',1).replace(b'This preview updates the English selector',b'The editor fallback now pairs review undo with draft recovery when command execution fails. No model preference is inferred. This preview updates the English selector',1)
dest=Path('UX-Instinct-v2.16.2-preview.zip')
with zipfile.ZipFile(dest,'w') as z:
 for k,v in sorted(files.items()):z.writestr(zipfile.ZipInfo(k),v,compress_type=zipfile.ZIP_DEFLATED)
with zipfile.ZipFile(dest) as z:
 assert z.testzip() is None
 z.extractall('release')
print(hashlib.sha256(dest.read_bytes()).hexdigest())
