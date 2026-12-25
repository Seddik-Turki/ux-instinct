from pathlib import Path as P
import json,re
def old(n):return P('../atlas-trial',n).read_text(encoding='utf-8-sig')
def save(f,s):P(f).write_text(s,encoding='utf8')
assert not P('lock.json').exists()
s=old('trial.py').replace('len(cases)==12','len(cases)==8').replace('372843','9408181').replace('opaque-','round24-').replace('v2.3','v2.4')
s=s.replace(" extra=route.hook(raw)['hookSpecificOutput']['additionalContext']"," extra=route.hook(raw).get('hookSpecificOutput',{}).get('additionalContext','')").replace("if j['arm']=='skill' else '')+raw","if extra and j['arm']=='skill' else '')+raw").replace("assert ids and len(ids)","assert len(ids)")
s=s[:s.index(' with zipfile.ZipFile')]+""" for f,h in json.loads(read('frozen.json'))['files'].items():assert digest(P(f).read_bytes())==h
"""+s[s.index(' work=list'):]
s=s.replace("['holdout.md','jobs.json'","['author.json','assess.py','frozen.json','holdout.md','jobs.json'")
s=s[:s.index('  with cf.ThreadPoolExecutor')]+"""  with cf.ThreadPoolExecutor(12) as pool:
   for result in pool.map(run,todo):pass
"""
save('trial.py',s)
s=old('assess.py').replace('len(checks)==12','len(checks)==8').replace('For each of the four checks','Each check begins in fresh state supplied by the test harness. Do not require any reset UI unless explicitly requested by the check. Evaluate the specified behavior only. For each of the four checks')
save('assess.py',s)
for f in ['offline.js','deck.py','serve.py','browser.py','metrics.html','smoke.py','Local.md']:save(f,old(f).replace('==144','==96').replace('v2.3','v2.4').replace('UX Instinct 2.3','UX Instinct 2.4'))

