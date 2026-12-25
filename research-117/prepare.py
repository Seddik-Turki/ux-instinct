from study import *
prev=root.parent/'research-114'
for n in 'common.py navigation.py probe.py camera.py measure_build.py capture.py layout.py bounds.js measure.js ink.js release.py scout.py tabtest.py canvas_keys.py reach.py compare.py live.py ballot_test.py qa.py repeat.py'.split():
 s=get(prev/n)
 if n in ('live.py','compare.py','qa.py','ballot_test.py'):s=s.replace('114','117')
 if n=='compare.py':
  s=s.replace("hint='' if arm=='control' else get(root/'revised.txt').strip()","hint='' if arm=='control' else get((root if arm=='nudge' else root.parent/'research-114')/'revised.txt').strip()")
  s=s.replace("build('Review','control','nudge')","build('Review','control','nudge')\nbuild('Revision','prior','nudge')")
  s=s.replace("    apps.append(code)","    assert listener in code\n    apps.append(code)")
  s=s.replace('Tab to Kiln and tap Right. Try clicking Kiln first, then hold Right and undo once. How far does it go back?', 'Click Kiln. Hold Right until it moves several steps, release and press Ctrl+Z once. Did it return to the start? Now tap Right twice and undo once. Did only one tap disappear?')
  s=s.replace('Revised on ', '2.17.18 on ')
 if n=='live.py':
  s=s.replace('/117/Review\'','/117/\'+sys.argv[1]').replace("Path('live.json')","Path('live'+sys.argv[1]+'.json')")
  s=s.replace(" p.keyboard.press('ArrowRight')"," p.keyboard.down('ArrowRight')\n first=coordinates(panel)\n for _ in range(6):p.keyboard.down('ArrowRight')\n p.keyboard.up('ArrowRight')")
  s=s.replace('after[1][0]>before[1][0]','after[1][0]>first[1][0]>before[1][0]')
 if n=='ballot_test.py':s=s.replace("['Review']","['Review','Revision']")
 Path(n).write_text(s,encoding='utf8')
for f in (prev/'outputs').glob('stage*.html'):
 meta=read(f.with_suffix('.json'))
 assert meta['output']==sha(f.read_bytes())
 dest=out/f.name.replace('nudge','prior')
 for suffix in ['.html','.json','.1280','.390']:
  dest.with_suffix(suffix).write_bytes(f.with_suffix(suffix).read_bytes())

