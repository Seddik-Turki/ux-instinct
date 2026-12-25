from workflow import *
folder=root/'captures'
labels={'same':'Second tab sends','competing':'New draft in first tab'}
steps={'origin':'First tab','peer':'Open second tab','newer':'Replace draft in first tab','before':'Before Send in second tab','sent':'After Send in second tab','home':'Return to first tab','undo':'Undo in first tab','redo':'Redo in first tab','final':'Close both and reopen'}
def keys(mode):return [k for k in steps if k!='newer' or mode=='competing']
def options():
 return ''.join('<optgroup label="'+label+'">'+''.join('<option value="'+m+'.'+k+'">'+steps[k]+'</option>' for k in keys(m))+'</optgroup>' for m,label in labels.items())
def samples(f):
 result={}
 for mode in labels:
  name='382-'+f.stem+'.'+mode
  if cfg[f.stem].get('fatal'):
   for step in keys(mode):result[mode+'.'+step]=(f.with_suffix('.1280.jpg'),'Startup failed. Initial screen shown.')
   continue
  r=read(folder/(name+'.json'))
  assert r['source']==matches(f)['output'] and not r['errors'] and not r.get('issue'),(name,r.get('issue'),r.get('errors'))
  prev=None
  for step in keys(mode):
   if step in r:
    item=r[step]
    pic=folder/(name+'.'+step+'.jpg')
    assert sha(pic.read_bytes())==item['image']
    prev=pic
    caption='Matching posts · '+str(item['count'])+' · Draft · '+(item['chat'].strip() or 'empty')
   else:
    assert prev and r['outcome']!='Passed'
    pic=prev
    caption=r['outcome']+'. Last observed step shown.'
   result[mode+'.'+step]=(pic,caption)
 return result
