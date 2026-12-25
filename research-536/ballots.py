"""Read-only analysis of submitted round 530 reviews. Never query a partial ballot for side choices."""
import hashlib,json,sqlite3
from pathlib import Path
from collections import Counter,defaultdict
from contextlib import closing
root=Path(__file__).resolve().parent.parent
study=root/'research-530'
key='530/Review'
def fingerprint():
 return hashlib.sha256((study/'Review.html').read_text(encoding='utf-8-sig').encode()).hexdigest()
def layout():
 manifest=json.loads((study/'freeze.json').read_text())
 for file in ('prepare.py','ballot.py','task.js'):
  if hashlib.sha256((study/file).read_bytes()).hexdigest()!=manifest['files'][file]:raise ValueError('Review code changed')
 groups={(r['app'],r['model'],r['repeat']) for r in manifest['plan']}
 assert len(groups)==8
 return {'check530-'+str(i+1):k for i,k in enumerate(sorted(groups,key=lambda k:(k[2],k[1],k[0])))}
def count_only(db,digest):
 return [dict(zip(('current','pairs','design','interaction','first','prompted','revealed'),r)) for r in db.execute("""
 WITH v AS (select b.rowid AS id,json_extract(b.payload,'$.digest')=? AS current,
  json_extract(j.value,'$.design') is not null AS d,
  json_extract(j.value,'$.behavior') is not null AS i,
  json_extract(j.value,'$.task.first[0]') is not null AND json_extract(j.value,'$.task.first[1]') is not null AS f,
  json_extract(j.value,'$.task.hint')=1 AND json_extract(j.value,'$.task.prompted[0]') is not null AND json_extract(j.value,'$.task.prompted[1]') is not null AS p,
  json_extract(j.value,'$.revealed') AS revealed
  from ballots b,json_each(b.payload,'$.votes') j where gallery=?)
 SELECT current,count(*),sum(d),sum(i),sum(d AND i AND f),sum(p),sum(revealed) FROM v GROUP BY id ORDER BY id""",(digest,key))]
def score(votes,groups):
 if len(votes)!=8 or {v['trial'] for v in votes}!=set(groups):raise ValueError('Incomplete or duplicate comparisons')
 scores=defaultdict(Counter)
 for v in votes:
  app,model,repeat=groups[v['trial']]
  if v['model']!=model or v['candidate'] not in ('A','B'):raise ValueError('Invalid pairing')
  c=Counter()
  for field in ('design','behavior'):
   if v[field+'AfterReveal']:raise ValueError('Unblinded preference')
   x=v[field]
   if x not in ('A','B','Tie'):raise ValueError('Missing preference')
   winner='Tie' if x=='Tie' else 'candidate' if x==v['candidate'] else 'baseline'
   if winner!=v[field+'Winner']:raise ValueError('Inconsistent preference')
   c[field+'_'+winner]+=1
  if v['designWinner']=='baseline' and v['behaviorWinner']=='candidate':c['design_loss_interaction_win']+=1
  for phase in ('first','prompted'):
   a,b=v['task'][phase]
   if not v['task']['hint'] or any(x not in ('done','stuck','skip') for x in [a,b]):raise ValueError('Missing outcome')
   candidate,plain=(a,b) if v['candidate']=='A' else (b,a)
   if 'skip' in (candidate,plain):c[phase+'_skipped_pairs']+=1
   else:
    c[phase+'_matched']+=1
    c[phase+'_skill_done']+=int(candidate=='done')
    c[phase+'_plain_done']+=int(plain=='done')
  for label in ['all',model,app,app+' / '+model]:scores[label].update(c)
 return dict(scores)
def analyze(db,digest,groups):
 db.execute('BEGIN')
 try:
  counts=count_only(db,digest)
  result={'counts':counts,'reports':[]}
  current=[c for c in counts if c['current']]
  if not current or any(c['pairs']!=8 or c['first']!=8 or c['prompted']!=8 for c in current):
   return result
  for (payload,) in db.execute("SELECT payload FROM ballots WHERE gallery=? AND json_extract(payload,'$.digest')=? ORDER BY rowid",(key,digest)):
   result['reports'].append(score(json.loads(payload)['votes'],groups))
  return result
 finally:db.rollback()
def display(result):
 lines=['# Round 530 · human review','', '[Open the blind comparison](http://127.0.0.1:48731/530/Review)','']
 for i,c in enumerate(result['counts'],1):
  if not c['current']:lines.append(f'Ballot {i} belongs to an earlier gallery and is excluded.');continue
  lines.append(f"Ballot {i} has {c['design']}/8 design choices, {c['interaction']}/8 interaction choices, {c['first']}/8 complete first passes and {c['prompted']}/8 complete guided checks. {c['revealed']} pairs were revealed after voting.")
 if not result['reports']:
  lines+=['','Results remain masked until every current ballot has both passes for all eight pairs. Partial answers are saved.']
 for i,scores in zip((j for j,c in enumerate(result['counts'],1) if c['current']),result['reports']):
  lines+=['',f'## Complete ballot {i}','','Each preference column shows skill wins / ties / plain wins. The task columns show skill completions / plain completions out of matched attempts. A Skip on either side excludes the pair from that task denominator only.','','| Group | Opening design | Interaction | On your own | With instructions | Design loss and interaction win |','|---|---|---|---|---|---|']
  for label,c in scores.items():
   def pref(k):return ' / '.join(str(c[k+'_'+x]) for x in ['candidate','Tie','baseline'])
   def tasks(k):return f"{c[k+'_skill_done']} / {c[k+'_plain_done']} of {c[k+'_matched']}" if c[k+'_matched'] else 'No matched attempts'
   lines.append(f"| {label} | {pref('design')} | {pref('behavior')} | {tasks('first')} | {tasks('prompted')} | {c['design_loss_interaction_win']} |")
  lines+=['','The screen scenario is Pleat and wardrobe is Selvedge. Results are descriptive. Two repetitions per model and app cannot establish equivalent design quality. Ballots are reported separately because multiple ballots can come from one reviewer.']
 return '\n'.join(lines)+'\n'
if __name__=='__main__':
 uri=(root/'review-hub/private/votes.sqlite3').as_uri()+'?mode=ro'
 with closing(sqlite3.connect(uri,uri=True)) as db: report=display(analyze(db,fingerprint(),layout()))
 Path(__file__).with_name('progress.md').write_text(report,encoding='utf8')
 print('Review status generated')

