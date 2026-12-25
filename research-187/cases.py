from pathlib import Path
import json,sys,importlib.util
def load(n):
 path=Path(f'../research-{n}/release/package/route.py')
 spec=importlib.util.spec_from_file_location('route'+str(n),path)
 mod=importlib.util.module_from_spec(spec)
 spec.loader.exec_module(mod)
 return mod
stem='Build a workspace for three programmes. Users can '
end=' and chat with the team. Include an offline switch and a message outbox. Use localStorage. Return standalone HTML.'
edits=['edit the programme essay','revise an essay','write essays','edit the curatorial essay','draft a review essay','edit the essay and its title','edit an essay for each screening','rewrite the introduction']
negative=['read the programme essay','edit the essay title','edit essay fonts','edit the essay author','change the essay length','edit an essay thumbnail','edit the essay cover','edit messages about an essay','edit the colour of the essay','edit a link to the essay','edit a comment on the essay','edit the essay deadline','edit the essay prompt','edit search filters for essays','edit the order of essays','edit essay scores','edit essay metadata','edit the file name of an essay','edit an essay rubric','edit the price of an essay']
moves=['change the order of the films','change the order of films','revise the film sequence','adjust the order of the short films','set the screening order','move films earlier or later','change the running order','reorder films']
exclude=['change the order of the films by popularity','view the order of films','change the film order number','change the film order status','automatically change the order of films','change the order of films based on votes','change the order of films automatically','change the order of film titles alphabetically','edit a film order confirmation','change the order of film purchases','read a guide on how to change the order of films','change the film order history','change the film order details','change the film order settings']
def cases():
 yield ('real',Path('../research-186/brief.txt').read_text(),True,True)
 for words in edits+negative:yield ('editor',stem+words+end,words in edits,False)
 for words in moves+exclude:yield ('order',stem+words+', edit the liner notes'+end,True,words in moves)
if __name__=='__main__':
 for n in sys.argv[1:]:
  m=load(n)
  rows=[]
  for i,(group,q,e,k) in enumerate(cases()):
   h=m.guidance(q,True)
   actual=('both drafts selectable' in h,'Alt+Up/Down' in h)
   rows.append(dict(q=q,group=group,want=(e,k),actual=actual,size=len(h),ok=(e,k)==actual))
  print(n,len(rows),sum(x['ok'] for x in rows),'failed',[i for i,x in enumerate(rows) if not x['ok']],max(x['size'] for x in rows))
  Path('cases-'+n+'.json').write_text(json.dumps(rows,indent=2))
