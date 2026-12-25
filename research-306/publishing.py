from pathlib import Path
import json,importlib.util
def load(n):
 src=Path(f'../research-{n}/release/package/route.py')
 spec=importlib.util.spec_from_file_location('router'+str(n),src)
 mod=importlib.util.module_from_spec(spec);spec.loader.exec_module(mod)
 return mod
def cases():
 yield 'primary',Path('../research-295/brief.txt').read_text().strip()
 def example(edit,chat='exchange messages with its illustrator',mode='an offline switch'):
  return f'Build a publishing desk. Editors can {edit} and {chat}. Include {mode}. Use localStorage as the simulated backend. Return standalone HTML.'
 for edit in ["revise each book's back cover copy",'write the back-cover blurb','edit the jacket copy','draft a book blurb','rewrite a synopsis','edit the product copy','edit the exhibition descriptions','revise a campaign brief','write field notes','edit the liner notes','edit the back cover text','edit each book’s jacket copy','update the dust jacket copy','write a jacket blurb']:
  for chat in ['exchange messages with authors','chat with authors','exchange private messages with an illustrator','send messages to our team']:
   yield 'full',example(edit,chat)
 for edit in ['edit the cover image','view the back cover copy','edit the back cover copy font','only read the jacket copy','do not revise the back cover copy','edit the cover copy attribution','edit the label on the back cover','edit the book blurb title','edit the date and view the blurb','edit the price of a book blurb','edit links to the jacket copy','review a synopsis','edit the jacket color','edit chat messages about the book blurb','edit the cover copy link','change the status of the blurb','edit the cover image and preview the jacket copy','edit a jacket copy template','edit the cover copy permissions','edit tags for the synopsis']:
  yield 'exclude',example(edit)
 for chat in ['view messages from authors','read archived messages','show a static message transcript','never exchange messages with authors','do not exchange messages with authors','exchange email addresses','view a list of messages','inspect message logs','preview exchange messages with authors','exchange prices with vendors']:
  yield 'exclude',example('edit the jacket copy',chat)
 for mode in ['a reading offline switch','an offline switch for downloads','no offline switch','an offline switch for maps','a presence offline toggle','online-only messaging without an offline switch']:
  yield 'exclude',example('edit the jacket copy',mode=mode)
 for suffix in [' No storage.',' Single tab only.',' Do not save drafts.',' No drafts.',' Session-only.',' Chat is disabled.',' Chat is read-only.']:
  yield 'exclude',example('edit the jacket copy')+suffix
def evaluate(n):
 m=load(n)
 rows=[]
 for k,q in cases():
  h=m.guidance(q,True)
  rows.append(dict(group=k,prompt=q,topics=m.plan(q)[0],size=len(h),full='Fresh tab opens choice.' in h,prose=m.prose_list(q.lower())))
 Path(f'publishing-{n}.json').write_text(json.dumps(rows,indent=2))
 print(n,[(k,len(g),sum(x['full'] for x in g)) for k in ['primary','full','exclude'] if (g:=[x for x in rows if x['group']==k])])
 if n==306:
  for r in rows:
   if r['full']!=(r['group']!='exclude') or r['size']>1450:print(r['prompt'][40:115],r['topics'],r['prose'])
 return rows
if __name__=='__main__':
 evaluate(301)
 if Path('release/package/route.py').exists():evaluate(306)

