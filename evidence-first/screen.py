"""Screen local abstract indexes. Never export text or author metadata into the skill."""
import gzip,json,re
from pathlib import Path
from collections import Counter
ROOT=Path(__file__).resolve().parent
RAW=ROOT.parent/'collection/raw'
areas={
'chat':r'messaging|instant messag|chat history|group chat|chat interfaces|chat messag|chat threads|chat conversations|unread',
'distraction':r'notification|interruptibility|resum(?:ption|ing) (?:a )?task|task resumption',
'buy':r'online shopping|checkout|shopping cart|e-commerce|product compar|product search|online purchas',
'viewer':r'3d (?:object manipulation|selection|navigation|manipulation|rotation|view|interaction)|orbit control|viewpoint manipulation|object rotation|arcball',
'forms':r'web forms|input validation|password entr|gendered web|form filling|error recovery|form completion',
'edit':r'undo|collaborative text editing|collaborative editing|version history|autosav|shared editing|document editing',
'search':r'faceted|query reformulation|search suggestions|search history|search result presentation|autocomplete|query auto.completion',
'reading':r'pagination|scrolling when reading|reading position|revisit(?:ing)? web|back button'}
def scan():
    counts=Counter()
    seen=set()
    candidates=[]
    for family in ['hcirxiv','studyabstracts']:
        for p in sorted((RAW/family).glob('*.gz')):
            with gzip.open(p) as lines:
                for i,line in enumerate(lines):
                    a=json.loads(line)
                    counts[family]+=1
                    title=' '.join((a.get('title') or '').split())
                    abstract=a.get('abstract') or ''
                    key=re.sub(r'\W','',title.lower())
                    if not key or len(abstract)<120 or key in seen:continue
                    seen.add(key)
                    for area,pat in areas.items():
                        if not re.search(pat,title,re.I):continue
                        score=sum(points for points,pattern in [
                            (4,r'participants?|user stud|controlled experiment|field stud|usability test|between.subject|within.subject'),
                            (2,r'\b\d+\s+(?:people|participants|users|subjects)|n\s*=\s*\d+'),
                            (2,r'errors?|completion time|performance|accuracy|faster|preference|recall|workload'),
                            (2,r'we (?:found|show)|results (?:show|suggest|indicate)|findings'),
                            (-3,r'medical|clinical|brain.computer|robot control|virtual reality|head.mounted|augmented reality')
                            ] if re.search(pattern,abstract,re.I))
                        candidates.append(dict(area=area,score=score,title=title,url=a['url'],family=family,file=p.name,row=i))
    candidates.sort(key=lambda a:(a['area'],-a['score'],a['title']))
    (ROOT/'shortlist.local.json').write_text(json.dumps(candidates,ensure_ascii=False),encoding='utf8')
    print(counts,len(seen),Counter(a['area'] for a in candidates))
    for area in areas:
        for i,a in [(i,a) for i,a in enumerate(candidates) if a['area']==area][:5]:
            print(i,a['title'][:95].encode('ascii','replace').decode())
if __name__=='__main__':scan()
