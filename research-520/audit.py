import gzip,json,re,collections
from pathlib import Path
titles=['The Design of Everyday Things',"Don't Make Me Think",'Just Enough Research','The Elements of User Experience','Designing with the Mind in Mind','Laws of UX','Rocket Surgery Made Easy','UX for Beginners','Interviewing Users','Continuous Discovery Habits','Lean UX','Sprint','Articulating Design Decisions','UX for AI']
def norm(s):return ' '.join(re.sub(r"['’‘\x60]",'',s.lower()).replace('-',' ').split())
keys=[norm(s) for s in titles];keys[0]=keys[0][4:];keys[3]=keys[3][4:]
regex=re.compile(r'\b('+'|'.join(keys)+r')\b')
root=Path('../collection/raw')
counts=collections.Counter();matches=[]
for k in 'hcititles readingeditions openlibrary olworks publisherpages libraryeditions bookcatalogs bookchapters bookleads booktoc editionbooks handbooks openbook osbooks printedbooks psychbooktexts textbookindex coursereadings studyreading sessionreadings editiontext editionchapters fieldbooks readerpages readerguides readingweb'.split():
 for f in (root/k).rglob('*.gz'):
  for line,raw in enumerate(gzip.open(f,'rb'),1):
   x=json.loads(raw);counts[k]+=1
   for field in ['title','text','abstract','summary']:
    if not isinstance(x.get(field),str):continue
    s=norm(x[field])
    for key in set(regex.findall(s)):
     if key=='sprint' and 'how to solve big problems' not in s and 'knapp' not in s:continue
     matches.append(dict(book=titles[keys.index(key)],category=k,field=field,path=str(f.relative_to(root)),line=line,length=len(s)))
 print(k,counts[k],len(matches),flush=True)
 Path('matches.json').write_text(json.dumps(matches,indent=1))
 Path('counts.json').write_text(json.dumps(counts))
print(sum(counts.values()),collections.Counter((r['book'],r['field']) for r in matches))
