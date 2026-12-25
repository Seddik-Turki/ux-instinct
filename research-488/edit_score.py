from edits import *
def inspect_case(f,m,rev=False):
 folder=lab/("reverse" if rev else "edits")
 n=f.stem;path=folder/f'{n}.{m}.json';r=read(path)
 meta=matches(f)
 assert r['source']==meta['output'] and r['mode']==m and r['hidden']
 pics={}
 txt=lambda k:r[k]['text']
 wall=txt('start');notes=txt('notes')
 assert wall and notes and wall!=notes and not wall.startswith(prefix) and not notes.startswith(note)
 for k in order(m):
  a=r[k];p=path.with_suffix('.'+k+'.jpg')
  assert a['active'] and a['visible'] and sha(p.read_bytes())==a['image']
  state={wall:'Original synopsis',notes:'Original specs',prefix+wall:'Edited synopsis',note+notes:'Edited specs'}.get(txt(k),'Other text')
  pics[('rev-' if rev else '')+m+'.'+k]=p,state+(' · Focused' if a['focus'] else ' · Unfocused')
 row=dict(app=n,arm=meta['arm'],mode=m,closedFirst='wall' if rev else 'notes',errors=len(r['errors']),local=txt('edit')==prefix+wall,other=txt('remote')==note+notes,focus=r['return']['focus'],resume=txt('return')==(wall if m=='after' else prefix+wall),undo=txt('undo')==wall,redo=txt('redo')==prefix+wall,savedWall=txt('wall')==prefix+wall,savedNotes=txt('saved')==note+notes)
 row['complete']=all(list(row.values())[5:]) and not row['errors']
 return pics,row
if __name__=='__main__':
 rows=[inspect_case(out/(n+'.html'),m,rev)[1] for n in cfg for m in modes for rev in [False,True] if ((lab/("reverse" if rev else "edits"))/f'{n}.{m}.json').exists()]
 print(len(rows))
 for arm in ['control','prior','nudge']:
  for m in ['wall','notes']:
   group=[r for r in rows if r['arm']==arm and r['closedFirst']==m]
   if group:print(arm,m,len(group),{k:sum(r[k] for r in group) for k in list(group[0])[4:]})
 if len(rows)==48:
  with open('edit_score.csv','w',newline='') as g:
   w=csv.DictWriter(g,fieldnames=rows[0]);w.writeheader();w.writerows(rows)
