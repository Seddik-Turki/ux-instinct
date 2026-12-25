from pathlib import Path
import json,hashlib,zipfile
root=Path(__file__).resolve().parent
base=root.parent/'research-57'
sha=lambda b:hashlib.sha256(b).hexdigest()
archive=base/'UX-Instinct-v2.14.0-preview.zip'
assert sha(archive.read_bytes())=='8b82bfd4b058a4d66a2ad711b7fa34019d07cfe0c7a7a3b890664105394d7cff'
with zipfile.ZipFile(archive) as z:files={k:z.read(k) for k in z.namelist()}
s=files['package/route.py'].decode()
get=lambda n:(root/n).read_text(encoding='utf8')
s=s[:s.index(' talk=conversation')]+get('replace.txt')+s[s.index(' authoring='):]
s=s[:s.index(' if scene:',s.index(' authoring='))]+get('progress.txt')+s[s.index(' if scene:',s.index(' authoring=')):s.index("  move=r'move|position",s.index(' authoring='))]+s[s.index(" if requested(r'proposed corrections?",s.index(' authoring=')):]
s=s.replace('if requested(authoring) and within','if not has(r"book reviews?|bookstore|bookshop|reading list",text) and requested(authoring) and within')
s=s.replace('still|static) (?:web |display |banner )?ad','still|static) (?:web |display |banner )?ad').replace('noninteractive|','noninteractive|static (?:promo|promotional|marketing) (?:web ?page|page|site)|')
s=s.replace('(?:marketing|sales|landing|promotional) (?:page|site|website)','(?:marketing|sales|landing|promo|promotional) (?:page|site|website|web ?page)')
s=s.replace(" hits=[]",r""" if has(r'assembly (?:inspection|inspector|explorer|viewport|view)|assembly',text) and has(r'viewport|3d view',text) and has(r'parts?|components?|pieces?',text):
  scene=True
 hits=[]""",1)
for k in ['package/route.py','ux-instinct/scripts/route.py']:files[k]=s.encode()
for k,v in files.items():
 p=root/'release'/k
 p.parent.mkdir(exist_ok=True,parents=True)
 p.write_bytes(v)
print(sha(s.encode()))
