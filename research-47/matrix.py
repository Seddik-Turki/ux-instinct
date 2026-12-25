"""Metamorphic routing check. Rows share templates and are not independent prompts."""
from pathlib import Path
import json,importlib.util,sys
root=Path(__file__).resolve().parent
def load(n):
 path=root.parent/f'research-{n}/release/package/route.py'
 spec=importlib.util.spec_from_file_location('v'+str(n),path)
 m=importlib.util.module_from_spec(spec)
 spec.loader.exec_module(m)
 return m
domains={True:['essay','manuscript','article','proofreading','text','translation','screenplay','document','contract','chapter','copy','newsroom copy'],False:['3D scene','game level','audio','photo','vehicle route','map','asset placement','floor plan','scheduling','budget','pixel art','video timeline']}
reviews=['accept or reject proposed changes','accept or reject suggested changes','accept or reject proposed revisions']
completions=['',' Include an author name combobox.',' Do not include autocomplete.']
def cases():
 for wants,names in domains.items():
  for name in names:
   for decision in reviews:
    for i,suffix in enumerate(completions):
     yield name,wants,i==1,f'Build a {name} editor. Let the team {decision}.{suffix}'
def run(target):
 m=load(target)
 out=[]
 for d,a,b,q in cases():
  topics,body=m.select(q)
  assert len(body)<=1450
  x='reviewedits' in topics
  y='suggestions' in topics
  out.append(dict(domain=d,prompt=q,review=a,completion=b,topics=topics,correct_review=x==a,correct_completion=y==b,passed=x==a and y==b))
 (root/f'matrix-{target}.json').write_text(json.dumps(out,indent=2))
 print(target,len(out),sum(x['passed'] for x in out),sum(x['correct_review'] for x in out),sum(x['correct_completion'] for x in out),sorted({x['domain'] for x in out if not x['passed']}))
for t in sys.argv[1:]:run(int(t))
