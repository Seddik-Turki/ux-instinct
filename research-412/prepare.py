from pathlib import Path
import shutil,json
old=Path('../research-410')
for name in 'adapter.py allFull.py allowed.json ballot_test.py both_fields.py child-storage.js common.py compare.py compose.py delivery.py frames.py full_test.py gallery_build.py inventory.py isolated.py live_tab.py outcomes.py overlap.js overlap.py peer.js preview.py probe.py queue_summary.py reconnect.py responsive.py restart.py rev_allFull.py rev_live_tab.py rev_steps.py score.py special.py steps.py supplement.py survey.py toolbar.js visual.js'.split():
 p=Path(name);assert not p.exists()
 s=(old/name).read_text(encoding='utf8').replace('410','412')
 if name=='gallery_build.py':
  s=s[:s.index(' if f.parent==out')]+s[s.index(" return root/'smoke'"):]
  s=s[:s.index("  elif m!='layout' and")]+s[s.index("  elif m!='layout':"):]
 if name in ['live_tab.py','rev_live_tab.py']:
  s=s[:s.index('   original=')]+s[s.index('   button='):]
  s=s[:s.index('   if original:')]+'   assert sent and not errors,(n,errors)\n'+s[s.index('   q.close()'):]
 if name=='outcomes.py':s=s.replace("assert arm=='revised' and 'astra' in n and not r['message']","raise RuntimeError((n,smoke['errors']))")
 p.write_text(s,encoding='utf8')
for d,pattern in [('survey','*-control.*'),('checks','*-control.*'),('outputs','*-control.*'),('layout','408-*'),('earlier','*'),('smoke/research-408','*'),('smoke/research-410','*-control.*')]:
 target=Path(d.replace('410','412'));target.mkdir(parents=True,exist_ok=True)
 for p in (old/d).glob(pattern):
  if p.suffix in ['.html','.json','.jpg'] and 'issue' not in p.name:shutil.copyfile(p,target/p.name)
c=json.loads((old/'selectors.json').read_text(encoding='utf8'))
Path('selectors.json').write_text(json.dumps({k:v for k,v in c.items() if k.endswith('control')},indent=2))
Path('failures.json').write_text('{}')
s=(old/'diagnose.py').read_text(encoding='utf8')
Path('smoke.py').write_text("from probe import *\n"+s[s.index('def smoke('):s.index("if __name__")]+"""
diag=root/'smoke'/root.name
with sync_playwright() as pw:
 b=pw.chromium.launch(channel='msedge')
 for n in sys.argv[1:] or cfg:
  if (diag/(n+'.json')).exists():continue
  f=out/(n+'.html')
  matches(f);smoke(b,f,n)
""")
