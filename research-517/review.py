from source import *
import re,base64
def assemble(records,number,title,condition):
 raw=Path('../research-514/Review.html').read_text(encoding='utf8')
 prefix,body=raw.split('const records=',1)
 s=prefix+'const records=@@DATA@@;\nconst ballotKey='+body.split('const ballotKey=',1)[1]
 s=s.replace('const ballotKey=',body.split('\n',1)[1].split('const ballotKey=',1)[0]+'const ballotKey=',1)
 s=s.replace('storage-67','storage-63').replace('snapshot-67','snapshot-63')
 s=s.replace('Round 514 · Landscape layout','Round 514 · '+title).replace('Layout change on ',condition+' on ').replace('Flap views','Opening views')
 s=s[:s.index('<optgroup')]+ '<optgroup label="Opening views">'+''.join(f'<option value="view.{j}">{w} × {h}</option>' for j,(w,h) in enumerate(sizes,1))+'</optgroup>'+s[s.index('</select>',s.index('<optgroup')):]
 s=s.replace('<button data-w="3">Small</button><button data-w="4">Landscape</button><button id="flipState" aria-pressed="false">After arrow key</button>','<button data-w="3">Landscape</button>')
 s=s.replace("let width514=4","let width514=1").replace("[1280,390,320,680][(width514-1)%4]","[1280,390,680][width514-1]")
 s=s.replace("b.id==='flipState'?width514>4:Number(b.dataset.w)===(width514-1)%4+1","Number(b.dataset.w)===width514").replace("b.id==='flipState'?(width514>4?width514-4:width514+4):Number(b.dataset.w)+(width514>4?4:0)","Number(b.dataset.w)")
 s=s.replace('Toggle After arrow key to see the focused control. Select an image to enlarge it.','').replace('id="caption514"','id="caption514" aria-live="polite"')
 s=s.replace("for(let field of ['design','behavior']){","""const locked=!!v.live;
 $('openLive').disabled=!v.design;
 $('caption514').textContent=locked?'Design vote locked. You can still compare the images.':v.design?'Opening the live apps locks your design vote.':'Choose a design to try the apps. Select an image to enlarge it.';
 $('design').setAttribute('title',locked?'First impression saved on this browser':'');
 for(let field of ['design','behavior']){""",1)
 s=s.replace('b.onclick=()=>{v[field]=x;',"""b.disabled=field==='design'?locked:!locked;
 b.onclick=()=>{if(field==='design'&&v.live)return;v[field]=x;""")
 s=s.replace("$('show').disabled=!!v.seen;","$('show').disabled=!!v.seen||!v.behavior;")
 s=s.replace("ballots[index].seen=true;", "if(!ballots[index].behavior)return;ballots[index].seen=true;")
 s=s.replace("document.body.classList.remove('stills');","if(!ballots[index].design)return;ballots[index].live=true;vote();document.body.classList.remove('stills');")
 s=s.replace('Show task after voting on design','Try this interaction')
 s=s.replace("r.id,r.model,labels[sides[i]],v.design", "v.seen?r.id:'pair-'+(i+1),v.seen?r.model:'',v.seen?labels[sides[i]]:'',v.design")
 s=s.replace('514',str(number))
 assert 'flipState' not in s and 'storage-67' not in s and s.count('@@DATA@@')==1 and 'v.seen?r.id' in s
 return s.replace('@@DATA@@',json.dumps(records).replace('<',r'\u003c'))
if __name__=='__main__':
 rows=source();proof=[]
 for r in rows:
  for side,app in enumerate(r['apps']):
   for j,(w,h) in enumerate(sizes,1):
    f=Path('frames')/f"{r['id']}-{side}-{w}.jpg"
    t=json.loads(f.with_suffix('.json').read_text())
    assert sha(app.encode())==t['app'] and sha(f.read_bytes())==t['image']
    assert t['stats'][:2]==[w,h] and t['stats'][3]>0 and not t['errors'],(f,t)
    r['samples'][side]['view.'+str(j)]=base64.b64encode(f.read_bytes()).decode()
    r['tests'][side]['view.'+str(j)]=f'{w} × {h}'
    proof.append([r['id'],side,j,t['image']])
 page=assemble(rows,517,'First impressions','Skill')
 Path('Review.html').write_text(page,encoding='utf8')
 Path('frames.json').write_text(json.dumps(proof))
 print(len(rows),len(proof))
