from trial import *
def old(f):return read('../atlas-trial/'+f)
def save(f,s):P(f).write_text(s,encoding='utf8')
s=old('shell.html')
names=['Mediation','Research chat','Music studio','3D joinery','3D pottery','3D molecules','Grant planner','Recipe workbook']
a={k:[names[i],k+' · '+names[i],v.splitlines()[0]] for i,(k,v) in enumerate(cases.items())}
s=re.sub(r'const apps=.*?;\n',lambda _:'const apps='+json.dumps(a)+';\n',s).replace("app='Mooring'","app='Accord'").replace('UX Instinct 2.3','UX Instinct 2.4').replace('ux-atlas-230','ux-field-240').replace('v23-votes','v24-votes').replace(' / 72 judged',' / 48 judged').replace('Only one side receives automatic UX guidance.','One side runs the automatic selector. When no topic matches, both sides receive identical input.').replace("r.arm==='previous'?'Previous skill':'UX Instinct 2.4'","['Allot','Portion'].includes(app)?'Selector silent':'UX Instinct 2.4'")
save('shell.html',s)
s=read('smoke.py').replace("any('UX Instinct' in x for x in labels)","any('UX Instinct' in x or 'Selector silent' in x for x in labels)").replace(" print(len(keys),flush=True)"," print(len(keys),flush=True)\n assert len(keys)==48")
save('smoke.py',s)
s=old('validate.py').replace('==144','==96').replace("command=[sys.executable,'smoke.py',target]","command=[sys.executable,'-X','utf8','smoke.py',target]").replace("encoding='cp1252'","encoding='utf8'")
save('validate.py',s)
s=old('bundle.py').replace("v2.3","v2.4")
s=s[:s.index(' results={n:')]+""" results={n:P(n).read_bytes() for n in ['METHOD.md','checks.csv','builds.csv','activation.csv','diagnostics.csv','Results.md','holdout.md','author.json','frozen.json','lock.json','jobs.json','pairs.json','trial.py','assess.py','probes.py','browser.py','deck.py','shell.html','offline.js','report.py','metrics.html','Review.html','Compare.html','smoke.py','UX-Instinct-v2.4.zip']}
 for d in ['runs','reviews','observed']:
  for p in P(d).iterdir():
   if p.suffix=='.json':results[p.as_posix()]=p.read_bytes()
   if p.suffix=='.html':results[p.as_posix()+'.txt']=p.read_bytes()
 pack('Evidence.zip',results)
if __name__=='__main__':build()
"""
save('bundle.py',s)
save('Local.md',read('Local.md').replace('Import votes accepts the early deck CSV.','Import votes accepts a matching export from this trial.').replace('Both sides use the same brief.','Both sides use the same brief. On Allot and Portion the selector is silent, so both prompts are identical.'))

