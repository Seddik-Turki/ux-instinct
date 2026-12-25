from cases import *
brief=Path('../research-200/brief.txt').read_text().strip()
print('Only synthetic assets, same user actions in every variation.')
positive=['Give each listing a watercolor illustration and a price.','Give every spoon its own illustration.','Every spoon has an original illustration.','Add a line illustration per item.','Give each ceramic piece a small illustration of the vase.','Give every item a full-page illustration, a caption and a stock code.','Include a glaze illustration beside each item.','Show a specimen illustration for each product.','Each product gets an illustration.','Give each piece a hand-drawn illustration of its glaze.','Add an illustration to each product.','Give every product an illustration with a caption.']
negative=['Create an illustration of the finished catalogue app.','Draw a single illustration of an editor where you can edit descriptions and chat.','Prepare a static illustration for the landing page.','Give each chapter an illustration of the chat window.','Give each item an illustration of a dashboard.','Give each item a UI illustration.','Give each product a screenshot of the interface.','Give every product a chat illustration.']
def replace(x):return brief[:brief.index('Give every')]+x+' '+brief[brief.index('Include an offline'):]
for n in [199,202]:
 m=load(n)
 rows=[]
 for q,want in [(brief,True)]+[(replace(x),True) for x in positive]+[(replace(x),False) for x in negative]:
  cue=m.guidance(q,True)
  actual='focused field' in cue
  rows.append(dict(q=q,want=want,actual=actual,chars=len(cue)))
 print(n,[i for i,row in enumerate(rows) if row['want']!=row['actual']],len(rows),rows[0]['chars'])
 Path('stress-'+str(n)+'.json').write_text(json.dumps(rows,indent=2))
 for k in [189,191,193,197,200]:
  q=Path('../research-'+str(k)+'/brief.txt').read_text().strip()
  s=m.guidance(q,True)
  if k!=200:assert s==load(199).guidance(q,True)
  if k==200:Path('kiln-'+str(n)+'.txt').write_text(s)

