from pathlib import Path
prev=Path('../research-442')
for p in prev.iterdir():
 if p.suffix not in ['.py','.js'] and p.name!='base.html':continue
 if p.stem in 'study host launch prepare scaffold availability blocked remaining'.split():continue
 s=p.read_text(encoding='utf-8-sig').replace('442','449').replace('Sunyard','Foldline').replace('solar panel','wing').replace('Solar panel','Wing').replace('Recovered drafts','Folding screens')
 if p.stem=='inspect_builds':
  s=s.replace('research-436/UX-Instinct-v2.18.14','research-440/UX-Instinct-v2.18.15')
  s=s[:s.index('assert len(old)')]+"""assert len(old)==1445 and len(new)==1448 and all(t in new and t not in old for t in ['Use IIFE','Avoid edge-on starts','Clear sent draft on same rev','Test tab content'])
"""+s[s.index('for folder,archive_path'):]
 if p.stem=='verify':s=s.replace('3*len(cfg)-1','3*len(cfg)-sum(bool(c.get("blockedChat")) for c in cfg.values())')
 if p.stem=='review442':
  s=s[:s.index(' if blocked:')]+s[s.index(' for m in modes:',s.index(' if blocked:')):]
  s=s.replace('here/\'unavailable.jpg\'','None')
 if p.stem=='replays':s=s.replace('Panel 1','Wing 1').replace('Panel 2','Wing 2').replace('Two panel edits','Two wing edits')
 dest=Path(p.name.replace('442','449'))
 assert not dest.exists()
 dest.write_bytes(s.encode())
for name in ['failures','grips','selectors']:Path(name+'.json').write_text('{}')
Path('allowed.json').write_text('[]')
for d in ['deliveries','pending','trials','checks','survey','calibration','preview-checks']:Path(d).mkdir(exist_ok=True)
