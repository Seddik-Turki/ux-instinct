from pathlib import Path
old=Path('../research-405')
for f in ['steps.py','allFull.py','ballot_test.py','live_tab.py','visual.js']:
 s=(old/f).read_text(encoding='utf8')
 s=s.replace('405','406').replace('Close during drag','Upper arm · Widen').replace('close.start','upperwide.start').replace('return.reload','upperfixed.reload')
 Path(f).write_text(s,encoding='utf8')
Path('failures.json').write_text('{}')
s=(old/'gallery_build.py').read_text(encoding='utf8')
s=s[s.index("if __name__"):]
s=s.replace('405','406').replace('hide406-','size406-').replace('Knuckle · Recovery','Knuckle · Resize').replace('Knuckle recovery','Knuckle resize')
s=s[:s.index('Replay a')]+ 'Try dragging each joint. In Replay, compare a fixed window with widening it while holding the joint. Look for jumps and check Escape.'+s[s.index("keeps.')")+6:]
Path('gallery_build.py').write_text(Path('head.txt').read_text(encoding='utf-8-sig')+'\n'+s,encoding='utf8')


