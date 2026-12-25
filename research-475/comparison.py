from check import *
import render449,base64,chat,typing_test,writing_score,doors
lab=root
sizes={1280:'Desktop',680:'Split',390:'Phone'}
def gallery_pair(f,page):
 n=f.stem;batch={}
 info=read(root/'survey'/(n+'.json'))
 for w,title in sizes.items():
  v=info[str(w)]
  path=root/'survey'/f'{n}.{w}.jpg'
  assert sha(path.read_bytes())==v['image']
  batch['screen.'+str(w)]=path,f'{title} · {w} × 860'
 return batch|writing_score.pair(f,False)|chat.inspect_case(f)[0]|typing_test.inspect_case(f)[0]|doors.inspect_case(f)[0]
def arms(page):
 return ['control','prior'] if page=='Review' else ['prior','nudge']
def build(page):
 render449.lab=root
 html=get(root/'base.html')
 screen='<optgroup label="Screen widths">'+''.join(f'<option value="screen.{w}">{t}</option>' for w,t in sizes.items())+'</optgroup>'
 (root/'visual.html').write_text(html[:html.index('<optgroup')]+screen+writing_score.options()+chat.options()+typing_test.options()+doors.options()+html[html.index('</select>',html.index('<optgroup')):],encoding='utf8')
 rows=[]
 for i in [1,2]:
  for model in models:
   key='show'+str(i)+'-'+model.split('-')[-1]
   row=dict(id='folio475-'+key,label='Folio · Cabinet '+str(len(rows)+1),model=model,apps=[],tests=[],samples=[],task='Judge the opening design first. Try editing the brief, chatting with the maker and adjusting a door. Use Replay tests for the recorded interruptions.')
   for arm in arms(page):
    f=out/(key+'-'+arm+'.html')
    assert matches(f)['arm']==arm
    pics=gallery_pair(f,page)
    row['apps'].append(render449.app(f))
    row['tests'].append({k:t for k,(img,t) in pics.items()})
    row['samples'].append({k:base64.b64encode(img.read_bytes()).decode() if img else '' for k,(img,t) in pics.items()})
   rows.append(row)
 assert not (root/(page+'.html')).exists()
 render449.build(rows,page)
if __name__=='__main__':
 for page in ['Review','Revision']:build(page)
