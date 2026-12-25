from pathlib import Path
def put(f,s):Path(f).write_text(s,encoding='utf8')
def src(n,f):return (Path('../research-'+str(n))/f).read_text(encoding='utf8')
for f in ['common.py','frames.py','preview.py','child-storage.js','workflow.py','probe.py','choices.py','inside.py','scout.py','fit_report.py','inspect_build.py','responsive.py','toolbar.js','toolbar.py','watch.py','ballot_test.py']:
 s=src(303,f).replace('303','319')
 if f=='frames.py':
  s=s.replace(s.splitlines()[4],' allowed=[]').replace('the two reviewed','only reviewed')
 put(f,s)
for f in ['compare.py','verify.py','note.py','peer.js','stale.py','audit.py']:
 s=src(316,f).replace('316','319').replace('303','319').replace('Kiln','Loom').replace('Juniper','Tidal').replace('These are the same apps as round 319.', 'Four new pairs. The recorded tests use separate browser tabs.')
 if f=='stale.py':
  s=s.replace('def trial(tab,n,k,r):','def trial(tab,n,k,r,explicit=False):').replace(" r['first']=value(t)"," r['first']=value(t)\n if explicit:\n  save(a,n)\n  field(a,n,k).click()").replace("  f=out/(n+'.html')","  if len(sys.argv)>1 and sys.argv[1]!=n:continue\n  f=out/(n+'.html')").replace("for k in ['chat','note']:", "for mode in ['chat','note','saved']:\n   k='note' if mode=='saved' else mode").replace("n+'.'+k+'.json'","n+'.'+mode+'.json'").replace("field=k,source=", "field=mode,source=").replace("try:trial(tab,n,k,r)","try:trial(tab,n,k,r,mode=='saved')")
 if f=='audit.py':s=s.replace("len(rows)==16","len(rows)==24").replace("['chat','note']","['chat','note','saved']")
 put(f,s)
s=src(308,'after_send.py').replace('303','319').replace('  src=folder/',"  if len(sys.argv)>1 and sys.argv[1]!=name:continue\n  src=folder/")
put('after_send.py',s)
put('selectors.json','{}')

