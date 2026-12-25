from trial import *
import csv
verify()
for n,ct in [('runs',96),('observed',96),('reviews',96),('quote',36),('camera',36),('picker',36)]:
 assert len(list(P(n).glob('*.json')))==ct,n
for n,ct in [('activation',16),('checks',384),('builds',96),('diagnostics',11)]:
 assert len(list(csv.DictReader(open(n+'.csv',encoding='utf-8-sig'))))==ct,n
for m in ['offline','live']:
 a=read(m+'.log').splitlines()
 assert a[0]=='48' and a[-1]=='PASS' and len(a)==3,a[:5]
for f in ['UX-Instinct-v2.4.zip','Local-review.zip','Evidence.zip']:
 with zipfile.ZipFile(f) as z:
  assert z.testzip() is None
  if f.startswith('Local'):
   assert len([p for p in z.namelist() if p.startswith('apps/')])==96
   assert z.read('Compare.html')==P('Compare.html').read_bytes()
  if f.startswith('Evidence'):
   for fn in ('Results.md','Review.html','diagnostics.csv','holdout.md','author.json','UX-Instinct-v2.4.zip','checks.csv','Compare.html'):assert z.read(fn)==P(fn).read_bytes()
  print(f,len(z.namelist()),P(f).stat().st_size)
print('Verified 96 builds, 384 reviewer items, 48 matched pairs, both decks, 11 diagnostics and 3 archives.')
