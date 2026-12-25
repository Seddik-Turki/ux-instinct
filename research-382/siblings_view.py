from workflow import *
folder=root.parent/'research-384'/'captures'
steps=['before','second','first','sent','other','reopened']
def snapshots(f):
 r=read(folder/(f.stem+'.json'))
 assert r['source']==matches(f)['output'] and not r['errors'] and not r.get('issue')
 for k in steps:
  if k=='sent' and not r['attempt']:
   yield 'parallel.'+k,folder/(f.stem+'.first.jpg'),'First draft changed. No send attempted.'
   continue
  d=r[k]
  path=folder/(f.stem+'.'+k+'.jpg')
  assert sha(path.read_bytes())==d['image']
  yield 'parallel.'+k,path,'Blue posts · '+str(d['one'])+' · Mint posts · '+str(d['two'])+' · Draft · '+(d['value'].strip() or 'empty')
if __name__=='__main__':
 for n in cfg:
  assert len(list(snapshots(out/(n+'.html'))))==6
  r=read(folder/(n+'.json'))
  print(n,r['sync'],r['attempt'],r['success'],r['reopened']['value'])
