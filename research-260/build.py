from pathlib import Path
import hashlib,zipfile
src=next(Path('../research-259').glob('UX*.zip'))
assert hashlib.sha256(src.read_bytes()).hexdigest()=='7c1a5282d5319346ecbcdd3c42fab571fb23a0aa6bfca1a6254920a321885fe2'
with zipfile.ZipFile(src) as z:data={k:z.read(k) for k in z.namelist()}
for k in ['README.md','INSTALL.md']:data[k]=data[k].replace(b'2.17.59 candidate',b'2.17.60 candidate')
for k in ['package/route.py','ux-instinct/scripts/route.py']:
 s=data[k].decode()
 start=s.index("  if has(r'static|read.only|non.interactive|sales?",s.index('def object_rows'))
 end=s.index(" for m in re.finditer(r'\\b(?:list|table",start)
 s=s[:start]+r"""  # Require a spatial field attached to the inventory, in either word order.
  if re.search(r'\b(?:locked|printable|printed|export.only|catalog|sales?|stock|material|price) (?:[\w-]+ ){0,3}$',before):continue
  after=re.split(r',? (?:then |and (?:also )?(?:let|give|put|add|place|keep|show a |show the camera ))',after)[0]
  if has(r'static|read.only|non.interactive|locked|printable|sales?|prices?|stock|textures?|materials?|orders?|camera|suppliers?|warehouses?|shel(?:f|ves)|gps|geographic|catalog|shop|store locations?|pickup|without|exclude|omit|no|hide|canvas only',after):continue
  things=rf'(?:{names}|scenery|scenic|set (?:pieces?|elements?)|obstacles?|exhibits?|fixtures?|decor)'
  spatial=r'positions?|coordinates?|locations?|x\s*(?:/|and|,)\s*z|xyz'
  if has(things,after) and (has(spatial,after) or re.search(r'\bwhere .{0,30}\b(?:sits?|stands?)\b',after)):return True
  if re.search(rf'\b{things} $',before) and has(spatial,after):return True
  prefix=re.search(rf'\b(?:{spatial}) (?:in|on|inside|within) (?:an? |the )?(?:{things} )?$',before)
  if prefix and has(things,before) and not has(r'camera|warehouse|shop|stock|gps|geographic',before):return True
"""+s[end:]
 data[k]=s.encode()
data['test_scenery.py']=Path('test_scenery.py').read_bytes()
dest='UX-Instinct-v2.17.60-candidate.zip'
with zipfile.ZipFile(dest,'w') as z:
 for k,v in sorted(data.items()):z.writestr(zipfile.ZipInfo(k),v,zipfile.ZIP_DEFLATED)
with zipfile.ZipFile(dest) as z:
 assert not z.testzip()
 z.extractall('release')
print(hashlib.sha256(Path(dest).read_bytes()).hexdigest())
