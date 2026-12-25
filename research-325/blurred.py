from workflow import *
s=get(root/'stale.py')
s=s[s.index('def trial'):s.index('with sync_playwright()')].replace('  u.fill(newer+initial)',"""  t.evaluate('e=>e.blur()')
  r['blurred']=t.evaluate('e=>document.activeElement!==e')
  u.fill(newer+initial)""")
exec(s)
with sync_playwright() as pw:
 b=pw.chromium.launch(channel='msedge')
 for name in sys.argv[1:]:
  f=out/(name+'.html')
  with application(b,f,1280) as (tab,errors):
   r=dict(name=name,errors=errors,source=matches(f)['output'])
   trial(tab,name,'note',r)
   print(name,{k:v for k,v in r.items() if type(v)==bool},errors,flush=True)
   f.with_suffix('.blurred').write_text(json.dumps(r))
 b.close()
