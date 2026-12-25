from pathlib import Path
import shutil
base=Path('../research-382/fix')
d=Path('candidate')
d.mkdir(exist_ok=True)
shutil.copyfile(base/'library.json',d/'library.json')
source=(base/'route.py').read_text(encoding='utf8')
a=' # Camera orbit and passive spin are not angular edits.'
b=r''' # Only strip a restriction whose object is clearly separate from the model.
 inert=r'(?:read[- ]only|view[- ]only|non[- ]?interactive)'
 ref=r'(?:(?:reference|audit|revision|event|activity|parts?|product|assembly|version|visitor|model|operator|design|status|price|stage|change|sample|project|gallery|chat) ){0,2}(?:lists?|drawings?|manuals?|legends?|logs?|labels?|tables?|scripts?|documents?|notes?|comments?|transcripts?|specifications?|specs?|diagrams?|blueprints?|metadata|history|text|instructions?|guides?|reports?|charts?|descriptions?|timelines?|checklists?|captions?|annotations?|sidebar|prices?)'
 text=re.sub(r'\b'+inert+r' (?:copy of (?:the )?)?'+ref+r'\b|\b'+ref+r' (?:is|are|remains?|must (?:be|remain)|should (?:be|remain)) '+inert+r'\b','reference',text)
 text=re.sub(r'\b(?:auto[- ]rotate (?:the )?camera|automatic rotation of (?:the )?camera|automatic camera rotation)\b','camera motion',text)
'''
assert source.count(a)==1
source=source.replace('def angular_edit(text):','def angular_context(text):'+chr(10)+b+' return text'+chr(10)+chr(10)+'def angular_edit(text):'+chr(10)+' text=angular_context(text)')
source=source.replace("def intent(text):","def intent(text):"+chr(10)+" if 'noninteractive' in text and angular_edit(text):text=angular_context(text)")
a="  after=text[m.end():m.end()+90]"
b=r'''  if re.search(r'\b(?:nobody|no one|neither|cannot|never|forbid|prevent|do not allow|film of|video of|footage of|animation of)(?: [\w-]+){0,5} $',before):continue
  if re.search(r'\b(?:says?|saying|reads?|reading|captioned|titled|labelled|labeled|display(?:ing)?|show(?:ing)?|print(?:ing)?)\s*[:=]?\s*[\x22\x27“‘]$',before):continue
  if re.search(r'\b(?:how to|instructions? to|caption reads|text reads|panel says|caption says|label reads|button reads|sign says|only (?:the )?(?:motor|engine|simulation|machine|clock|timer|controller) (?:can|may|will)) [\x22\x27“‘]?$',before):continue'''
assert source.count(a)==1
source=source.replace(a,a+'\n'+b)
source=source.replace('\n contextual(text,scene,include)', '''\n contextual(text,scene,include)
 if scene and angular_edit(text) and not has(r'static preview|view.only model|read.only scene',text):include('manipulation')''')
(d/'route.py').write_text(source,encoding='utf8')


