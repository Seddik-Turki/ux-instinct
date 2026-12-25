from pathlib import Path
import sys,hashlib,json
here=Path(__file__).resolve().parent
def sha(b):return hashlib.sha256(b).hexdigest()
def read(p):return json.loads(p.read_text(encoding='utf8'))
def folder(n):return here.parent/f'research-{n}'
sizes=[(1280,860),(390,844),(680,360)]
names={509:'Plinth',515:'Marquee',516:'Fieldwork'}
def jobs():
 for n,name in names.items():
  d=folder(n)
  freeze=read(d/'freeze.json')
  assert all(sha((d/k).read_bytes())==v for k,v in freeze['files'].items())
  for run,model,arm in freeze['plan']:
   stem=f"{run}-{model.split('-')[-1]}-{arm}"
   f=d/'outputs'/(stem+'.html')
   if not f.with_suffix('.json').exists():continue
   r=read(f.with_suffix('.json'))
   assert (r['app'],r['model'],r['arm'])==(run,model,arm)
   assert r['prompt']==freeze['prompts'][run]
   assert r['hint']==('' if arm=='control' else (d/('revised.txt' if arm=='nudge' else 'prior.txt')).read_text(encoding='utf8').strip())
   if r['valid']:assert sha(f.read_bytes())==r['output']
   yield n,run,model,arm,f,r
def render(f):
 sys.path.insert(0,str(folder(504)))
 from render449 import app
 from compat import install
 install()
 a=app(f)
 assert a.count('__SAVED__')==1 and 'snapshot-63' in a
 return a
if __name__=='__main__':
 a=list(jobs())
 print('receipts',len(a),'valid',sum(r['valid'] for *_,r in a),'command traces',sum(len(r['traces']) for *_,r in a))
 print('attempts',sum(len(list((folder(n)/'outputs').glob('*.attempt'))) for n in names))

