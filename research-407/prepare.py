from pathlib import Path
old=Path('../research-406')
for f in ['steps.py','allFull.py','ballot_test.py','live_tab.py','visual.js']:
 s=(old/f).read_text(encoding='utf8')
 s=s.replace('406','407').replace('Upper arm · Widen','Close mid-composition').replace('upperwide.start','close.start').replace('upperfixed.reload','enter.reload')
 Path(f).write_text(s,encoding='utf8')
Path('failures.json').write_text('{}')
s=(old/'gallery_build.py').read_text(encoding='utf8')
s=s[s.index("if __name__"):]
s=s.replace('406','407').replace('size407-','type407-').replace('Knuckle · Resize','Knuckle · Typing').replace('Knuckle resize','Knuckle typing')
s=s[:s.index('Try dragging')]+ 'Test chat while editing notes. Replay shows Enter during Japanese composition and reopening after an interrupted draft.'+s[s.index("Escape.')")+7:]
Path('gallery_build.py').write_text(Path('head.txt').read_text(encoding='utf-8-sig')+'\n'+s,encoding='utf8')
