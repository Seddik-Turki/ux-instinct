from final import *
from template import assemble,base64
from states import replay
from random import Random
def build():
 proof=[];records=[]
 files=[(model,f) for n,_,model,_,f,r in jobs() if n==515]
 Random(522).shuffle(files)
 for j,(m,f) in enumerate(files,1):
  k='layout522-'+str(j)
  row=dict(id=k,label=f'Marquee · {j}',task='Bring the left wing five degrees closer. Then adjust the right one. For the recorded size, choose A or B alone and Landscape.',model=m,apps=[],samples=[{},{}],tests=[{},{}])
  app=render(f)
  assert '</head>' in app
  css,js=repair(f.stem)
  patch=app.replace('</head>','<style>'+css+'</style><script>'+js+'</script></head>',1)
  row['apps']=[app,patch]
  for side,prefix in enumerate(['base','final']):
   name=prefix+'-'+f.stem
   r=read(Path(name+'.json'))
   assert r['source']==sha(f.read_bytes()) and not r['errors']
   if side:assert (r['css'],r['js'])==(css,js)
   assert len(r['rows'])==2
   for ix,suffix in enumerate(['0','1','start'],1):
    img=Path(name+'-'+suffix+'.jpg').read_bytes()
    if ix<3:
     v=r['rows'][ix-1]
     assert v['index']==ix-1 and v['image']==sha(img) and v['back']==r['start']
     assert v['plus']==[a+int(ix==i+1) for i,a in enumerate(r['start'])]
     if side:assert v['hit'] and v['stage']['y']>=0 and v['stage']['y']+v['stage']['height']<=360
    key='view.'+str(ix)
    row['samples'][side][key]=base64.b64encode(img).decode()
    row['tests'][side][key]=['Left wing','Right wing','Opening'][ix-1]
    proof.append([k,side,ix,sha(img)])
  records.append(row)
 assert len(records)==12
 s=assemble(records,522,'Landscape editor','Layout change')
 pre,body=s.split('const records=',1)
 body,post=body.split('const ballotKey=',1)
 for a,b in [('Desktop','Left wing'),('Phone','Right wing'),('Landscape</button></div>','Opening</button></div>'),('1280 × 860','Left wing'),('390 × 844','Right wing'),('680 × 360','Opening')]:
  if a in ('Desktop','Phone'):pre=pre.replace('>'+a+'</button>','>'+b+'</button>',1)
  elif a.startswith('Landscape'):pre=pre.replace('data-w="3">Landscape','data-w="3">Opening')
  else:pre=pre.replace('>'+a+'</option>','>'+b+'</option>')
 post=post.replace('[1280,390,680][width522-1]','680')
 s=pre+'const records='+body+'const ballotKey='+post
 s=s.replace('Choose a design to try the apps. Select an image to enlarge it.','Compare the two views at 680 × 360. Select an image to enlarge it, then choose a design.')
 Path('frames.json').write_text(json.dumps(proof))
 Path('Review.html').write_text(s,encoding='utf8')
 print(len(s),len(proof))
if __name__=='__main__':build()
