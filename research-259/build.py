from pathlib import Path
import hashlib,zipfile
src=next(Path('../research-256').glob('UX*.zip'))
assert hashlib.sha256(src.read_bytes()).hexdigest()=='d74005de38b56f438ca8b258e7cb5ef8a533c604b150dda00c0ade1733d92b15'
with zipfile.ZipFile(src) as z:data={k:z.read(k) for k in z.namelist()}
for k in ['README.md','INSTALL.md']:data[k]=data[k].replace(b'2.17.58 candidate',b'2.17.59 candidate')
for k in ['package/route.py','ux-instinct/scripts/route.py']:
 s=data[k].decode()
 mark="  if has(names,after) and has(r'positions?|coordinates?|locations?',after):return True"
 assert s.count(mark)==1
 s=s.replace(mark,mark+r"""
  # The noun can precede inventory. Require a spatial field on the same inventory.
  if re.search(rf'\b(?:{names}|scenery|set pieces?|obstacles?|exhibits?) $',before):
   if has(r'camera|suppliers?|warehouse|shel(?:f|ves)|gps|geographic|catalog|without|exclude|omit|no|hide',after):continue
   if re.search(r'\b(?:positions?|coordinates?)\b',after):return True""")
 data[k]=s.encode()
data['test_scenery.py']=Path('test_scenery.py').read_bytes()
dest='UX-Instinct-v2.17.59-candidate.zip'
with zipfile.ZipFile(dest,'w') as z:
 for k,v in sorted(data.items()):z.writestr(zipfile.ZipInfo(k),v,zipfile.ZIP_DEFLATED)
with zipfile.ZipFile(dest) as z:
 assert not z.testzip()
 z.extractall('release')
print(hashlib.sha256(Path(dest).read_bytes()).hexdigest())
