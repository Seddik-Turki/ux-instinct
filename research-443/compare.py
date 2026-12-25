from measure import *
import render442,base64,shutil
def pair(case):
 d=base/case
 r={}
 for w in widths:
  t=read(d/(str(w)+'.json'))
  assert t['source']==sha((d/'scene.html').read_bytes())
  assert t['start']==[26,41]
  for k in ('','a','b'):
   v=t['hits'][k] if k else t
   pic=d/(str(w)+k+'.jpg')
   assert v['image']==sha(pic.read_bytes())
   if k:
    i='ab'.index(k)
    assert v['end'][1-i]==t['start'][1-i]
    cap=f"Panel {k.upper()} · {t['start'][i]:g}° to {v['end'][i]:g}° · Target near center {v['span']} px high"
   else:
    cap='Initial view · '+str(w)+' × 860'
   r[str(w)+k]=(pic,cap)
 return r
def build():
 prepare()
 render442.lab=base
 html=get(root/'base.html')
 tags=''.join('<optgroup label="'+label+'">'+''.join('<option value="'+str(w)+k+'">'+s+'</option>' for k,s in [('','Start'),('a','Drag panel A'),('b','Drag panel B')])+'</optgroup>' for w,label in zip(widths,['Desktop','Split view','Phone']))
 (base/'visual.html').write_text(html[:html.index('<optgroup')]+tags+html[html.index('</select>',html.index('<optgroup')):],encoding='utf8')
 shutil.copy(root/'visual.js',base/'visual.js')
 row=dict(id='angle443',label='Sunyard · First view',model='Matched prototype',apps=[],tests=[],samples=[],task='Try to tilt both panels without moving the camera first. Which view makes it easier to see and grab each panel? Check Phone width too.')
 for case in cases:
  data=pair(case)
  row['apps'].append(render442.app(base/case/'scene.html'))
  row['tests'].append({k:v[1] for k,v in data.items()})
  row['samples'].append({k:base64.b64encode(v[0].read_bytes()).decode() for k,v in data.items()})
 p=base/'Review.html'
 assert not p.exists()
 render442.build([row])
 s=get(p).replace('442-Review-v1','443-Review-v1').replace('Round 442 · Recovered drafts','Round 443 · First view').replace('round442-','round443-').replace('Skill on ','Prototype on ').replace('1 and 2 are the original tabs. 3 is a fresh visit.','Each recorded drag starts from the original tilt.')
 p.write_text(s,encoding='utf8')
if __name__=='__main__':build()
