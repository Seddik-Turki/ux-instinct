from measure import *
import render442,base64,shutil
name='.'
methods={str(w):str(w)+' px' for w in widths}
labels=dict(start='Start',orbit='Orbit',zoom='Zoom in')
def sequence(m):return list(labels)
def pair(case):
 data={}
 r=read(base/(case+'.results.json'))
 for m in methods:
  for k in labels:
   key=m+'.'+k
   row=r[key]
   pic=base/(case+'.'+key+'.jpg')
   assert sha(pic.read_bytes())==row['image']
   data[key]=(pic,m+" px · "+labels[k]+" · Check both angle labels and the heading.")
 return data
def build():
 render442.lab=base
 html=get(root/'base.html')
 tags=''.join('<optgroup label="'+title+'">'+''.join('<option value="'+m+'.'+k+'">'+labels[k]+'</option>' for k in sequence(m))+'</optgroup>' for m,title in methods.items())
 (base/'visual.html').write_text(html[:html.index('<optgroup')]+tags+html[html.index('</select>',html.index('<optgroup')):],encoding='utf8')
 shutil.copy(root/'visual.js',base/'visual.js')
 row=dict(id='labels452',label='Sunyard · Angle labels',model='Matched prototype',apps=[],tests=[],samples=[],task='Choose Phone or Replay tests at 390 px. Check whether you can read the whole heading and both angles before and after orbiting. Try dragging a label.')
 for k in cases:
  data=pair(k)
  row['apps'].append(render442.app(base/name/(k+'.html')))
  row['tests'].append({id:text for id,(pic,text) in data.items()})
  row['samples'].append({id:base64.b64encode(pic.read_bytes()).decode() for id,(pic,text) in data.items()})
 p=base/'Review.html'
 assert not p.exists()
 render442.build([row])
 s=get(p).replace('442-Review-v1','452-Review-v1').replace('Round 442 · Recovered drafts','Round 452 · Angle labels').replace('round442-','round452-').replace('Skill on ','Prototype on ').replace('1 and 2 are the original tabs. 3 is a fresh visit.','Both sides use the same underlying model. This comparison focuses on the viewer.')
 p.write_text(s,encoding='utf8')
if __name__=='__main__':build()
