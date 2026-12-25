from pathlib import Path
import json
p=Path('selectors.json');s=json.loads(p.read_bytes())
n='show1-astra-control';s[n].update(history=['#storyTab','button#history'],versions=['#storyTab','button#history'],noHistory=True)
p.write_text(json.dumps(s,indent=2))
def patch(file,x,y):
 p=Path(file+'.py');s=p.read_text(encoding='utf8');p.write_text(s.replace(x,y,1),encoding='utf8')
if 'History button did not open' not in Path('probe.py').read_text(encoding='utf8'):patch('probe',"snap('history',True);click(p,n,'restore')","""snap('history',True)
    if cfg[n].get('noHistory'):
     assert not p.locator('dialog[open]').count()
     r['unavailable']='History button did not open'
     path.write_text(json.dumps(r));print(n,m,r['unavailable']);return
    click(p,n,'restore')""")
patch('gallery_build',"  if m=='sent':","""  if cfg[n].get('noHistory') and m in ('restore','undo','essay','boundary'):
   path=base/'checks'/(n+'.restore.json');r=read(path)
   assert r['unavailable'] and r['source']==matches(f)['output']
   for k in seq:
    if m=='restore' and k in ['edition','latest','history']:
     img=path.with_suffix('.'+k+'.jpg')
     assert sha(img.read_bytes())==r[k]['sha']
     res[m+'.'+k]=img,dict(edition='Edition saved',latest='Later edits and chat',history='Clicked History · no dialog opened')[k]
    else:res[m+'.'+k]=None,'Unavailable · the History button did not open the list of editions.'
   continue
  if m=='sent':""")
patch('score',"  for k in seq:assert", """  if r.get('unavailable'):
   row['restoreUnavailable']=True
   continue
  for k in seq:assert""")
patch('audit',"  a=z['latest']['angles']","  if z.get('unavailable'):continue\n  a=z['latest']['angles']")
patch('audit',"if all((dest/","if all((cfg[n].get('noHistory') and m in ('undo','essay','boundary')) or (dest/")


