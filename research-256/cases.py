from pathlib import Path
import importlib.util,sys,json
def load(n):
 p=Path('../research-'+str(n)+'/release/package/route.py')
 spec=importlib.util.spec_from_file_location('r'+str(n),p)
 m=importlib.util.module_from_spec(spec)
 spec.loader.exec_module(m)
 return m
def cases():
 yield Path('../research-193/brief.txt').read_text().strip(),True
 for phrase in ['edit the English translation','draft a translation','revise translations','edit a literary translation','write a Japanese translation','rewrite the translated text','edit the target text','update the translation','edit a translation of each chapter','edit each translation','revise the translated passage','edit the French translation and glossary','edit the translation draft','write the target-language text','edit a translated paragraph','edit translations for each passage']:
  yield 'Build an app to '+phrase+' and chat with proofreaders.',True
 for phrase in ['read the translation','edit translation metadata','edit translation status','edit translation fonts','edit the price of the translation','draft a translation quote','edit a link to the translation','edit a translation request','edit a translation deadline','edit target text size','revise translation notes','edit translation file names','edit the translation order','write a comment about a translation','edit a message containing the translation','edit a review of translated text','edit the translation API key','edit a translation memory','edit the translation language','view a translated passage','edit the target text color','edit machine translation settings','edit the translation of a button label','read about how to edit the translation','learn to edit the translation','automatically update the translation','never edit translations','edit the translation cost','edit a translation invoice','edit translations of menu labels','edit the translation score']:
  yield 'Build an app to '+phrase+' and chat with proofreaders.',False
 for q in ['Create a landing page for an app to edit translations and chat','Create a read-only tool to edit translations and chat','Build an app to edit translations without chat','Make a translation editor with no chat','Create a tutorial about how to edit the English translation and chat','Build a translation editor and chat is disabled']:
  yield q,False
if __name__=='__main__':
 for n in sys.argv[1:]:
  r=load(n)
  rows=[]
  for i,(q,want) in enumerate(cases()):
   hint=r.guidance(q,True)
   ok=('Scope undo and redo' in hint)==want and len(hint)<=1450
   if not ok:print(i,q[:72],len(hint))
   rows.append(dict(prompt=q,want=want,hint=hint,ok=ok))
  print(n,sum(t['ok'] for t in rows),len(rows))
  Path('cases-'+n+'.json').write_text(json.dumps(rows,indent=2))






