from pathlib import Path
import hashlib,zipfile
base=Path('../research-326')
src=next(base.glob('UX*.zip'))
assert hashlib.sha256(src.read_bytes()).hexdigest()=='b64d2c90091a9a148e36550c38fa6e1c278170b08c9010295d561d545900f86c'
with zipfile.ZipFile(src) as z:data={k:z.read(k) for k in z.namelist()}
for k in ['README.md','INSTALL.md']:data[k]=data[k].replace(b'2.17.76 candidate',b'2.17.77 candidate')
for k in ['package/route.py','ux-instinct/scripts/route.py']:
 s=data[k].decode()
 a='def prose_list(text):'
 assert s.count(a)==1
 s=s.replace(a,r"""# Local prose edits need a direct writing target, not a property of that target.
LOCAL_PROSE=r'(?:chapters?|manuscripts?|(?:short )?stor(?:y|ies)|documents?|(?:field |project )?reports?|(?:reference |user )?guides?|lessons?|tutorials?|press releases?|scripts?|transcripts?|(?:episode )?summar(?:y|ies)|essays?|listing copy|catalog(?:ue)? entr(?:y|ies)|agendas?|proposals?)'
def local_prose_target(text):
 if not (has(r'local ?storage|indexeddb|browser storage',text) and has(r'standalone|single.file',text) and has('html',text)):return False
 if not has(r'writer|author|editor|writing|editorial|publishing|magazine|manuscript|book|story|novel|document|prose|media|journal|press|lesson|planning|course|content|copywriter',text):return False
 if has(r'python|javascript|shell script|screen reader|database|log file|automation script|report builder|read.only|no editing',text):return False
 for match in re.finditer(r'\b(?:edit(?:ing|able|s)?|revis(?:e|ing|es)|draft(?:ing|s)?|writ(?:e|ing|es)|update|rewrite|compose) (?:(?:the|each|an?|their|our|its|your|this|my) )?(?:(?:current|entire|new|selected|full|first) )?'+LOCAL_PROSE+r'(?=$|[,.!?;]| (?:and|or|while|alongside|using|before|after|in|with|for)\b)',text):
  if re.search(r'\b(?:how to|never|do not|not|cannot|without|avoid|prevent|disable|no|can.t|don.t|unable to|instead of|rather than|automatically|disallow|only allowed to view)(?: [\w-]+){0,3} $',text[:match.start()]):continue
  return True
 return False

def prose_list(text):
 if local_prose_target(text):return True""")
 a=' # Disambiguate a person as recipient'
 assert s.count(a)==1
 s=s.replace(a,r""" if local_prose_target(text) and has(r'(?:make|build|design|create|implement) [^.!?]{0,75}(?:app|workspace|newsroom|desk|editor|site|tool)',text):
  # Avoid the content-generation exclusion only for an explicit in-app editing action.
  text=re.sub(r'\b((?:editors?|authors?|writers?|users?|people) can )(?:edit|write|draft|update|revise) (?:the |an? )?'+LOCAL_PROSE+r'(?= (?:and|while) (?:chat|message)\b)',r'\1revise the document',text)
"""+a)
 a='(?:titles?|names?|labels?|tags?|colou?rs?|fonts?|length|count|layout|style|metadata)'
 assert a in s
 s=s.replace(a,a[:-1]+r'|(?:publication |release |print |delivery )?(?:dates?|schedule|deadline)|status|url|links?|permissions?)')
 a=' # Artwork requested inside an interactive product should not silence editor checks.'
 assert s.count(a)==1
 s=s.replace(a,r""" # Tutorial content inside an editor is distinct from a tutorial about chat.
 if local_prose_target(text):
  text=re.sub(r'\b((?:editors?|authors?|writers?|users?|people) can (?:edit|write|draft|update|revise) (?:the |a )?)tutorial(?= (?:and|while) (?:chat|message)\b)',r'\1document',text)
"""+a)
 data[k]=s.encode()
data['test_copy.py']+=b"""
 def test_local_body_scope(self):
  prefix='Build a writing workspace. A writer can '
  end=' and chat with the team. Include an offline switch. Use localStorage. Return standalone HTML.'
  for body in ['write a chapter','edit the manuscript','revise a document','draft a proposal']:
   self.assertIn('Also on remote Send.',route.guidance(prefix+body+end,True))
  for meta in ['edit the manuscript title','edit the product description publication date','revise a document link','edit the chapter deadline','never edit the manuscript']:
   self.assertNotIn('Also on remote Send.',route.guidance(prefix+meta+end,True))
"""
for f in base.glob('*.py'):
 if f.name!='build.py':
  Path(f.name).write_text(f.read_text(encoding='utf8').replace('326','331').replace('323','326'),encoding='utf8')
dest=Path('UX-Instinct-v2.17.77-candidate.zip')
with zipfile.ZipFile(dest,'w') as z:
 for k,v in sorted(data.items()):z.writestr(zipfile.ZipInfo(k),v,zipfile.ZIP_DEFLATED)
with zipfile.ZipFile(dest) as z:
 assert not z.testzip()
 z.extractall('release')
print(hashlib.sha256(dest.read_bytes()).hexdigest())
