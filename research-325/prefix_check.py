from workflow import *
s=get(root/'stale.py')
s=s[s.index('def trial'):s.index('with sync_playwright()')].replace('  u.fill(newer+initial)',"""  u.click()
  u.press('Control+Home')
  for _ in first:b.keyboard.press('Shift+ArrowRight')
  assert u.evaluate('e=>e.isContentEditable?getSelection().toString():e.value.slice(e.selectionStart,e.selectionEnd)')==first
  b.keyboard.insert_text(newer)""")
exec(s)
name=sys.argv[1]
f=out/(name+'.html')
with sync_playwright() as pw:
 b=pw.chromium.launch(channel='msedge')
 with application(b,f,1280) as (tab,errors):
  r=dict(name=name,errors=errors,source=matches(f)['output'])
  trial(tab,name,'note',r)
  print({k:v for k,v in r.items() if type(v)==bool},errors)
  f.with_suffix('.prefix').write_text(json.dumps(r))
 b.close()
