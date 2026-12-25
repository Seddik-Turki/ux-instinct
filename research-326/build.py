from pathlib import Path
import hashlib,zipfile
base=Path('../research-323')
src=next(base.glob('UX*.zip'))
assert hashlib.sha256(src.read_bytes()).hexdigest()=='66fd66a95c6946f36e0baba19978706ebccd1665f9d9a0a18d039fe500249b89'
with zipfile.ZipFile(src) as z:data={k:z.read(k) for k in z.namelist()}
for k in ['README.md','INSTALL.md']:data[k]=data[k].replace(b'2.17.75 candidate',b'2.17.76 candidate')
for k in ['package/route.py','ux-instinct/scripts/route.py']:
 s=data[k].decode()
 a='   # A brief is editable prose'
 assert s.count(a)==1
 s=s.replace(a,r"""   # Match the article itself. Editing a headline, a link or a schedule is a separate task.
   article=r"(?:(?:the|an?|our|their|each|your|its|my|this|every) )?(?:(?:news|magazine|feature|journal|long-form|new|draft|full|current|selected|entire|travel|research) ){0,2}articles?"
   if has(r'local ?storage|indexeddb',text) and has(r'standalone|single.file',text) and has(r'html',text) and re.match(article+r"(?=$|[,.;!?]|\s+(?:and|or|with|for|in|on|from|alongside|using|before|after|via|while|during|within|through|by|per|at)\b)",text[m.end():]) and not re.search(r"\b(?:don.t|not|doesn.t|mustn.t|read.only|forbid|prevent|disallow|no need to|no ability to|no way to|instead of|rather than)(?: \w+){0,2} $",text[:m.start()]):
    return True
"""+a)
 a=r"(?:local ?storage|session ?storage|indexeddb|browser storage) as (?:"
 assert s.count(a)==1
 s=s.replace(a,r"(?:local ?storage|session ?storage|indexeddb|browser storage) (?:as|for) (?:")
 a=" # Disambiguate a person as recipient"
 assert s.count(a)==1
 s=s.replace(a,r""" # A role editing an article within a requested app is different from an article-writing request.
 if has(r'(?:make|build|design|create|implement) [^.!?]{0,75}(?:app|workspace|newsroom|desk|editor|site|tool)',text):
  text=re.sub(r'\b((?:editors?|authors?|writers?|users?|people) can )(?:edit|write|draft|update) ((?:the |an? )?article)(?= (?:and|while) (?:chat|message)\b)',r'\1revise \2',text)
"""+a)
 data[k]=s.encode()
data['test_copy.py']+=b"""
 def test_article_prose(self):
  prefix='Build a magazine desk with editor chat and an offline switch. '
  end=' Use localStorage for the backend. Return a standalone HTML file.'
  for obj in ['the article','a feature article','each magazine article','articles']:
   h=route.guidance(prefix+'Editors revise '+obj+' and chat with the author.'+end,True)
   self.assertIn('Also on remote Send.',h)
   self.assertLessEqual(len(h),1450)
  for obj in ['the article title','the article link','the article publication date','comments on articles','the article price','the article metadata']:
   self.assertNotIn('Also on remote Send.',route.guidance(prefix+'Editors revise '+obj+' and chat with the author.'+end,True))
"""
for f in base.glob('*.py'):
 if f.name!='build.py':
  Path(f.name).write_text(f.read_text(encoding='utf8').replace('323','326').replace('318','323'),encoding='utf8')
dest=Path('UX-Instinct-v2.17.76-candidate.zip')
with zipfile.ZipFile(dest,'w') as z:
 for k,v in sorted(data.items()):z.writestr(zipfile.ZipInfo(k),v,zipfile.ZIP_DEFLATED)
with zipfile.ZipFile(dest) as z:
 assert not z.testzip()
 z.extractall('release')
print(hashlib.sha256(dest.read_bytes()).hexdigest())
