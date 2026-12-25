"""Rank papers for a task-focused review. Source rows stay local."""
from pathlib import Path
from collections import Counter
import gzip,re,json
root=Path(__file__).resolve().parent
patterns={
 'access':r'(?:blind|low.vision|visually impaired|accessible|screen.reader).*(?:charts?|visuali[zs]ations?|graphs?|tables?)|(?:chart|visuali[zs]ation|table).*(?:blind|accessib|screen.reader|low.vision)',
 'comparison':r'compar(?:ing|ison|ative).*(?:chart|time.series|visualization|line graph|bar graph)|(?:chart|graph|visualization|series).*(?:comparisons?|comparing|baseline)|small multiples',
 'dashboard':r'dashboards?|linked views|cross.filter|brushing and linking|coordinated views|visualization histor|interaction histor',
 'uncertainty':r'missing data|missing values|uncertainty visuali[zs]ation|visuali[zs]ing uncertainty|uncertain data|error bars|confidence intervals|forecast visuali[zs]ation',
 'table':r'interactive tables?|tabular data|spreadsheets?|table navigation|table sorting|large tables|data tables',
 'interaction':r'chart interaction|interacting with (?:a |the )?(?:chart|visualization)|brushing techniques|data point selection|touch.*visuali[zs]ation|visuali[zs]ation.*touch|graphical perception.*mobile|visualisation on mobile'
}
families=['vispapers','chiextra','chiprogram','ahfepapers','reviewpapers','labpapers','hcirxiv','studyabstracts']
def screen():
    counts=Counter()
    seen=set()
    pool=[]
    for family in families:
        for f in sorted((root.parent/'collection/raw'/family).glob('*.gz')):
            for n,line in enumerate(gzip.open(f)):
                counts[family]+=1
                r=json.loads(line)
                t=' '.join((r.get('title') or '').split())
                a=r.get('abstract') or ''
                key=re.sub(r'[\W_]','',t.casefold())
                if not key or len(a)<150 or key in seen:continue
                seen.add(key)
                for topic,rx in patterns.items():
                    if not re.search(rx,t,re.I):continue
                    score=sum(w for w,expr in [
                        (4,r'participants|controlled stud|experiment|user stud|evaluated|usability testing'),
                        (2,r'\d+ (?:participants|users|subjects)|n\s*=\s*\d+'),
                        (2,r'preference|completion time|errors?|accuracy|efficien|performance|task time'),
                        (2,r'we (?:find|found)|results|findings'),
                        (2,r'bar chart|line chart|screen reader|data table|dashboard|interaction history'),
                        (-4,r'medical|surgical|clinical|immersive|virtual reality|genomic|neural network')
                    ] if re.search(expr,t+' '+a,re.I))
                    pool.append(dict(topic=topic,title=t,score=score,family=family,file=f.name,row=n))
                    break
    pool.sort(key=lambda x:(x['topic'],-x['score'],x['title']))
    (root/'shortlist.local.json').write_text(json.dumps(pool),encoding='utf8')
    print(dict(counts),sum(counts.values()),len(seen),len(pool),Counter(x['topic'] for x in pool))
    for topic in patterns:
        for i,x in [(i,x) for i,x in enumerate(pool) if x['topic']==topic][:7]:
            print(i,x['title'][:98].encode('ascii','replace').decode())
if __name__=='__main__':screen()
