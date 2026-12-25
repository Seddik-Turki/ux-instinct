from study import *
previous=root.parent/'research-325'
assert get(previous/'brief.txt')==get(root/'brief.txt')
assert read(previous/'freeze.json')['prompts']==read(root/'freeze.json')['prompts']
digests={}
selectors=read(root/'selectors.json')
for k,m,a in plan:
 if a!='control':continue
 name=k+'-'+m.split('-')[-1]+'-control'
 def transfer(relative):
  src=previous/relative
  dest=root/relative
  dest.parent.mkdir(exist_ok=True)
  if not dest.exists():shutil.copyfile(src,dest)
  assert sha(src.read_bytes())==sha(dest.read_bytes())
  digests[relative]=sha(src.read_bytes())
 meta=read(previous/'outputs'/(name+'.json'))
 assert meta['model']==m and meta['arm']=='control' and meta['valid'] and meta['hint']=='' and meta['output']==sha((previous/'outputs'/(name+'.html')).read_bytes())
 for ext in ['html','json','offline','peer']+[str(w)+suffix for w in [320,390,600,768,1280] for suffix in ['', '.jpg']]+['fit'+str(w) for w in [320,390,600,768,1280]]:
  transfer('outputs/'+name+'.'+ext)
 for kind in ['chat','note','saved']:transfer(name+'.'+kind+'.json')
 for kind in ['chat','note']:
  for ext in ['json','choice']:transfer('conflicts/'+name+'.'+kind+'.'+ext)
 for mode in ['keys','browser']:
  relative='after_send/'+name+'.'+mode+'.json'
  if (previous/relative).exists():transfer(relative)
 selectors[name]=read(previous/'selectors.json')[name]
assert len(digests)>=104
(root/'selectors.json').write_text(json.dumps(selectors,indent=2))
(root/'baseline.json').write_text(json.dumps(digests,indent=2))
print('Verified',len(digests),'files')
