from pathlib import Path
old=Path('../research-406')
for f in ['steps.py','allFull.py','ballot_test.py','live_tab.py','visual.js','gallery_build.py']:
 s=(old/f).read_text(encoding='utf8')
 s=s.replace('406','413').replace('Upper arm · Widen','Two fingers').replace('upperwide.start','double.start').replace('upperfixed.reload','single.reload')
 if f=='gallery_build.py':
  s=s[:s.index('sections=')]+"""sections=[('One finger',['Start','Drag upper arm','Cancel contact','Reload']),('Two fingers',['Start','Drag upper arm','Touch lower arm','Move second finger only','Cancel both','Reload'])]
"""+s[s.index('def pair'):]
  s=s.replace("{d['width']} px · ","").replace('Knuckle · Resize','Knuckle · Touch').replace('Knuckle resize','Knuckle touch').replace('size413-','hand413-')
  s=s[:s.index('Try dragging')]+ 'Use Replay tests to compare one and two fingers. Watch both joint angles as the second finger moves and all contacts are cancelled.'+s[s.index("Escape.')")+7:]
 Path(f).write_text(s,encoding='utf8')
Path('failures.json').write_text('{}')
