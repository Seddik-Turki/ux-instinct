import json,csv
from pathlib import Path as P
from collections import Counter
from statistics import mean
def load(f):return list(csv.DictReader(P(f).open(encoding='utf-8-sig')))
current=load('builds.csv')
past=load('../instinct/builds.csv')
assert len(current)==len(past)==48
names=dict(desk='Customer support',press='Publishing',orders='Fulfillment',shop='Retail')
arms=[[x for x in data if x['arm']==a] for data in [past,current] for a in ['alone','skill']]
def summary(k):
 def selected(r):return k in ('all',r['app'],r['model'],r['rep'])
 cells=[[int(r['score']) for r in arm if selected(r)] for arm in arms]
 denom=8*len(cells[0])
 return '| '+names.get(k,'Round '+k if k.isdigit() else k)+' | '+' | '.join(f'{sum(c)}/{denom}' for c in cells)+' |'
report=['# UX Instinct · Undo and bulk actions','',
'[Blind review](Compare.html) · [Local review with browser history](Local-review.zip) · [Install the skill](release/INSTALL.md) · [Download v2.1](UX-Instinct-v2.1.zip)','',
'Choose Revised skill vs no skill for 24 fresh pairs. Choose Revised vs previous skill for another 24 comparisons using the same revised builds against archived outputs. The second mode is a historical comparison. You may recognize repeated designs. Use Expand for a larger view, then record a preference and optional reason before revealing the labels. Export votes before refreshing.','',
'## Your previous judgments','',
'Your four votes were all GPT-6.2 Astra, run 1. You chose the skill for the support inbox and the unassisted build for publishing, fulfillment and retail. Automated checks favored the skill in all four. The new comparisons start with no votes. The old choices inform what to examine, but we do not know which design decisions drove them. [Verified votes](prior-votes.csv)','',
'## Browser checks','',
'| Slice | Prior control | Previous skill | Fresh control | Revised skill |','|---|---:|---:|---:|---:|',*[summary(k) for k in [*names,'gpt-6.2-astra','gpt-6.1-sol','1','2','3','all']],'']
def index(rows):return {(x['app'],x['model'],x['rep']):int(x['score']) for x in rows}
latest=index(arms[3])
for j,name in [(2,'fresh no-skill builds'),(1,'archived previous-skill builds')]:
 reference=index(arms[j]);d=[v-reference[k] for k,v in latest.items()]
 report.append(f"Against {name}, revised builds scored higher in {sum(x>0 for x in d)} pairs, tied in {d.count(0)} and scored lower in {sum(x<0 for x in d)}.")
 report.append('')
report+=['## Individual checks','','Each column counts passes out of six builds. The same two models contributed three fresh generations each.','','| App | Behavior | Prior control | Previous skill | Fresh control | Revised skill |','|---|---|---:|---:|---:|---:|']
a=load('../instinct/behaviors.csv');b=load('behaviors.csv')
for r in a:
 x=next(t for t in b if (t['app'],t['check'])==(r['app'],r['check']))
 report.append(f"| {names[x['app']]} | {x['check']} | {r['baseline']} | {r['skill']} | {x['baseline']} | {x['skill']} |")
report+=['','## Additional diagnostics','','These exploratory probes are separate from the main scores. One tries a status update after selecting a row, changing pages and picking a second row. The other tries keyboard recovery after decrementing the last unit. A missing update can mean an unsupported control flow. It is not proof of a defect.','','| App | Condition | Observations |','|---|---|---|']
for k,f in [('shop','zero'),('orders','payload')]:
 for key,arm in zip(['Previous skill','Fresh control','Revised skill'],arms[1:]):
  obs=[json.loads(P('verified' if k=='orders' else 'extra',r['id']+'.json').read_text()) for r in arm if r['app']==k]
  counts=Counter(o.get(f,'inconclusive') for o in obs)
  report.append('| '+names[k]+' | '+key+' | '+', '.join(f'{n} {v}' for v,n in counts.items())+' |')
report+=['','## Interpretation','',
'This is a development rerun using four known briefs. The only difference in the new base requests is the deterministic skill prefix in the treatment. Historical changes mix model variation and skill changes. A higher check count does not demonstrate higher human preference. Browser tests exercise specific conventions in local business prototypes, with simulated storage and writes. No live transactions or customer data were involved.','',
f"On identical-code replay, {len(load('variations.csv'))} of 384 checks differed. The first pass supplies the scores. See [per-build evidence](builds.csv), [per-check totals](behaviors.csv), [per-run results](runs.csv), [replay differences](variations.csv), [exact prompts](briefs.md) and [method](METHOD.md)."]
P('README.md').write_text('\n'.join(report)+'\n',encoding='utf8')
print('\n'.join(report[12:27]+report[-13:]))

