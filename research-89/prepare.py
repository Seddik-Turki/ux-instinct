from pathlib import Path
import zipfile,sys,shutil
prev=Path('../research-88')
p=Path('candidate')
p.mkdir(exist_ok=True)
with zipfile.ZipFile(next(prev.glob('*candidate.zip'))) as z:
 for n in ('library.json','route.py'):
  b=z.read('package/'+n)
  if n=='route.py':
   old=b"   cue=fallback(ids)\n"
   assert b.count(old)==1
   b=b.replace(old,old+b"""   if 'editor' in ids:
    cue+=' Save only the changed document. Never flush a stale collection on switch or close. Preserve newer edits from other tabs.'
""")
  (p/n).write_bytes(b)
sys.path.insert(0,'candidate')
import route
shutil.copyfile('../research-83/brief.txt','brief.txt')
q=Path('brief.txt').read_text().strip()
hint=route.guidance(q,True)
assert 'stale collection' in hint and 'preedit' in hint
Path('proposed.txt').write_text(hint,encoding='utf8')
s=(prev/'host.py').read_text().replace('86/UX-Instinct-v2.17.0-preview','88/UX-Instinct-v2.17.1-candidate').replace('c15ba53570cd0e78c7a27fb4b9e38533f60b96e6fe98cff5ea0b5d250c736699','cf12475efad0508caf9d7f386b08ada11bfb9c179ab751d94ccb074db00a66c5')
Path('host.py').write_text(s)
s=(prev/'study.py').read_text().replace("'rack1':get(root/'brief.txt').strip(),'rack2':","'folio':").replace("for m in models]","for m in reversed(models)]")
Path('study.py').write_text(s)

