from study import *
prior=root.parent/'research-365'
assert get(prior/'brief.txt')==get(root/'brief.txt')
assert read(prior/'freeze.json')['prompts']==read(root/'freeze.json')['prompts']
digests={}
selectors=read(root/'selectors.json')
for k,m,a in plan:
 if a!='control':continue
 n=k+'-'+m.split('-')[-1]+'-control'
 src=prior/'outputs'
 if not (src/(n+'.json')).exists():continue
 meta=read(src/(n+'.json'))
 assert meta['model']==m and meta['arm']=='control' and meta['valid'] and meta['hint']=='' and meta['output']==sha((src/(n+'.html')).read_bytes())
 if n not in read(prior/'selectors.json'):continue
 for f in src.glob(n+'.*'):
  if f.suffix in ['.attempt','.initial','.bak']:continue
  dest=out/f.name
  if not dest.exists():shutil.copyfile(f,dest)
  assert sha(dest.read_bytes())==sha(f.read_bytes())
  digests[f.name]=sha(dest.read_bytes())
 selectors[n]=read(prior/'selectors.json')[n]
(root/'selectors.json').write_text(json.dumps(selectors,indent=2))
(root/'allowed.json').write_text(json.dumps(list(dict.fromkeys(read(root/'allowed.json')+read(prior/'allowed.json')))))
(root/'baseline.json').write_text(json.dumps(digests,indent=2))
print('Verified',len(digests),'files')
