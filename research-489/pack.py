from pathlib import Path
import hashlib,zipfile
sha=lambda b:hashlib.sha256(b).hexdigest()
src=Path('../research-487/UX-Instinct-v2.18.27-candidate.zip')
assert sha(src.read_bytes())=='c18c5867391cb53d6ee5bacb6b1f2d30cb1c3a543d9b304b77b1eafe6144167b'
with zipfile.ZipFile(src) as z:data={k:z.read(k) for k in z.namelist()}
anchor='   if not re.search(direct,clause):continue'
rule=r"""   if re.search(r'\b(?:drag(?:ging)?|pull(?:ing)?) (?:(?:a|the|each|either|both|left|right|top|bottom|outer|inner|side|hinged) ){0,3}(?:flaps?|panels?|wings?|leaves|leaf) (?:independently )?(?:about|around) (?:(?:its|their|the|a|own|horizontal|vertical|central|diagonal) ){0,3}(?:folds?|fold lines?|creases?)\b',clause):return True"""
for k in ['package/route.py','ux-instinct/scripts/route.py']:
 s=data[k].decode().replace("writing=r'(?:text|copy|manual","writing=r'(?:texts?|copy|manual")
 assert s.count(anchor)==1
 data[k]=s.replace(anchor,anchor+'\n'+rule).encode()
for k in ['README.md','INSTALL.md']:data[k]=data[k].replace(b'2.18.27 candidate',b'2.18.28 candidate')
data['test_fold.py']=Path('test_fold.py').read_bytes()
dest=Path('UX-Instinct-v2.18.28-candidate.zip')
with zipfile.ZipFile(dest,'w') as z:
 for k,v in sorted(data.items()):z.writestr(zipfile.ZipInfo(k),v,zipfile.ZIP_DEFLATED)
with zipfile.ZipFile(dest) as z:
 assert not z.testzip()
 z.extractall('release')
print(sha(dest.read_bytes()))

