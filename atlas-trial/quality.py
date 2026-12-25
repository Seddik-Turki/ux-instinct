from report import *
import sensitivity
verify()
assert all(len(list(P(d).glob('*.json')))==144 for d in ('runs','reviews','observed','detail_observed'))
assert len(list(P('sensitivity').glob('*.json')))==36
data=[]
for r in csv.DictReader(open('checks.csv',encoding='utf-8-sig')):
 q=r['criterion']
 if re.match('(?:Reset,|From reset,)',q,re.I):
  uid=r['id'];s=json.loads(read('sensitivity/'+uid+'.json'))
  assert s['sha']==digest(P('runs',uid+'.html').read_bytes())
  assert s['prompt']==digest(sensitivity.task(checks[r['app']],P('runs',uid+'.html').read_bytes().decode('utf8')).encode())
  alt=s['results'][int(r['check'])-1]
  r.update(clarified=alt['status'],clarified_reason=alt['reason'])
  data.append(r)
assert len(data)==36
save('sensitivity.csv',data)
def result(arm):
 g=[r for r in data if r['arm']==arm]
 prev=sum(r['status']=='supported' for r in g)
 curr=sum(r['clarified']=='supported' for r in g)
 score=sum(r['status']=='supported' for r in csv.DictReader(open('checks.csv',encoding='utf-8-sig')) if r['arm']==arm)
 return score+curr-prev
a,b=map(result,['alone','skill'])
print('sensitivity',a,b)
rows=list(csv.DictReader(open('diagnostics.csv',encoding='utf-8-sig')))
for mode in ('live','offline'):
 logs=P(mode+'.log').read_text(encoding='cp1252').splitlines()
 assert logs[0]=='72' and logs[-1]=='PASS' and len(logs)==3
for r in rows:
 for arm in ['alone','skill']:assert sum(int(r[arm+'_'+k]) for k in ['detected','absent','unresolved'])==6
txt=f"""
## Reviewer sensitivity

Some decisions treated test setup as a product requirement. For example, resetting between registration attempts means the harness starts fresh. It does not require a visible reset button. A second blinded source review clarified this for all 36 builds in the three affected scenarios. Changing only the three criteria beginning with Reset or From reset yields **{a}/288 ({a/288:.1%}) without and {b}/288 ({b/288:.1%}) with guidance**. This rerun also includes ordinary reviewer variation. The original analysis above is preserved. See [both readings](sensitivity.csv).

## What ran in Edge

Each cell counts observed signals out of six attempts per condition. A signal is narrower than the full four-part manual workflow. For example, fullscreen on F does not verify the separate presentation button or Escape. Text matches can miss equivalent wording or detect unrelated text. Neither counts as a user preference. In three furniture builds no cart action was found and the post-cart probe was inconclusive.

| Scenario | Browser signal | Alone | With skill |
|---|---|---:|---:|
"""
for r in rows:
 txt+=f"| {r['scenario']} | {r['diagnostic']} | {r['alone_detected']}/6 | {r['skill_detected']}/6 |\n"
txt+='\n[Inspect browser evidence and code review together](Review.html) · [Diagnostic counts including inconclusive probes](diagnostics.csv)\n'
P('Results.md').write_text(read('Results.md').split('## Reviewer sensitivity')[0].rstrip()+'\n'+txt,encoding='utf8')
print('verified',len(rows))

