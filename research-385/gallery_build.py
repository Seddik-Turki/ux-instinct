from results import *
from compare import app,lab,responsive,base64
import textwrap
labels=dict(away='Switch browser tabs',tab='Press Tab',escape='Press Escape')
steps=['Start writing','Initial pose','First drag','Undo first drag','Drag again','Interrupt','Move before release','Release','Check Redo','Return to text','Reopen']
def pair(f):
 pics={}
 for m in modes:
  n=f.stem
  row=metrics(n,m)
  path=source(n,m)
  r=read(path)
  for k in stages:
   a=r['wanted'] if k=='writing' else r['reopen'] if k=='reopen' else r['observed'] if k=='texts' else r[k]['text']
   msg=('Label edit kept' if a[0]==r['wanted'][0] else 'Label changed')+' · '+('Draft kept' if a[1]==draft else 'Draft empty' if not a[1] else 'Draft changed')
   if k in stages[1:9]:msg='Cobalt '+str(r[k]['angles'][0])+'° · '+msg
   if k=='redo' and not row['redoAttempt']:msg=('Undo did not restore the pose. ' if not row['undoPose'] else 'Focus moved. ')+'Redo skipped. '+msg
   if k=='redo' and n=='show2-sol-nudge' and m=='tab':
    supplement=read(Path('refocus')/path.name)
    assert supplement['source']==r['source'] and not supplement['errors'] and supplement['stageFocus'] and supplement['redoKey'] and close(supplement['redo']['angles'],supplement['first']['angles']) and supplement['redo']['text']==r['wanted']
    assert all(close(supplement[t]['angles'],r[t]['angles']) for t in stages[1:8])
    msg='Original focus target changed. In a separate check, Redo from the scene restored the first move.'
   pics[m+'.'+k]=(path.with_suffix('.'+k+'.jpg'),msg)
 return pics
def build():
 rows=[]
 for i in [1,2]:
  for model in models:
   key='show'+str(i)+'-'+model.split('-')[-1]
   apps=[];texts=[];images=[]
   for arm in ['control','nudge']:
    f=out/(key+'-'+arm+'.html')
    assert matches(f)['model']==model
    pics=pair(f)
    apps.append(app(f))
    texts.append({k:x[1] for k,x in pics.items()})
    images.append({k:base64.b64encode(x[0].read_bytes()).decode() for k,x in pics.items()})
   rows.append(dict(id='blur385-'+key,label='Interruption · Pair '+str(len(rows)+1),model=model,apps=apps,tests=texts,samples=images,task='Start a chat draft. Drag an arm and press Ctrl+Z. Check what changed. Drag again, press Escape and release. Can you redo the first move?'))
 html=get(root/'visual.html')
 html=html[:html.index('<optgroup')]+''.join('<optgroup label="'+labels[m]+'">'+''.join('<option value="'+m+'.'+k+'">'+tag+'</option>' for k,tag in zip(stages,steps))+'</optgroup>' for m in modes)+html[html.index('</select>',html.index('<optgroup')):]
 html=html.replace('<small>← → switch sides. ↑ ↓ step through the replay. Esc returns to the live apps. Your edits stay in place.</small>','')
 Path('visual.html').write_text(html,encoding='utf8')
 Path('visual.js').write_text(get(root/'visual.js'),encoding='utf8')
 s=get(root/'compare.py')
 s=s[s.index(" s=get(root.parent/"):s.index("if __name__")].replace('382','385').replace('Round 385 · Pendular','Round 385 · Interrupted drags').replace('Replay shows native browser captures.','Replay shows native browser tests from the Pendular builds in round 382.')
 exec(textwrap.dedent(s))
if __name__=='__main__':build()
