from keys import *
import csv
def pair(f):
 pics={}
 for m in modes:
  path=folder/(f.stem+'.'+m+'.json')
  r=read(path)
  assert not r.get('issue') and not r['errors'] and matches(f)['output']==r['source']
  down=[e for e in r['events'] if e[0]=='keydown']
  assert all(e[1] for e in down)
  assert [e[4] for e in down if e[3]=='ArrowRight']==([False]+[True]*4 if m=='held' else [])
  assert sum(e[3]=='z' for e in down)==2
  assert r['focused']['angles']==[30,70,105] and r['action']['angles']==[35 if m=='held' else 30,70,105]
  for k in stages:
   image=path.with_suffix('.'+k+'.jpg')
   assert sha(image.read_bytes())==r['images'][k]
   msg='Both texts are in progress.'
   if k!='writing':
    a=r[k]['angles']
    assert a[1:]==[70,105]
    msg=f'Cobalt {a[0]:g}°. '+('Label intact. ' if r[k]['text'][0]==r['wanted'][0] else 'Label changed. ')+('Draft intact.' if r[k]['text'][1]==draft else 'Draft cleared.' if not r[k]['text'][1] else 'Draft changed.')
   pics[m+'.'+k]=(image,msg)
 return pics
if __name__=='__main__':
 with open('results.csv','w',newline='') as h:
  w=csv.writer(h)
  w.writerow(['app','mode','after','undo','redo','undoDraft','undoLabel','redoTexts'])
  for n in sorted(cfg):
   pair(out/(n+'.html'))
   for m in modes:
    r=read(folder/(n+'.'+m+'.json'))
    w.writerow([n,m,*[r[k]['angles'][0] for k in ['action','undo','redo']],r['undo']['text'][1]==draft,r['undo']['text'][0]==r['wanted'][0],r['redo']['text']==r['wanted']])
