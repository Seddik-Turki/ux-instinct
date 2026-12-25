"""Local triage of research indexes and manuals. Only selected evidence enters the release."""
from pathlib import Path
from collections import Counter
import re,gzip,json,sys
ROOT=Path(__file__).resolve().parent
RAW=ROOT.parent/'collection/raw'
topics={
'chat':r'\b(?:instant messag\w*|chatrooms?|text messaging|group chat|message threads?|messaging apps?|chat conversations?|messaging interfaces?|chat history|multi.party chat|read receipts?|messag\w* delet\w*|delet\w* messag\w*|chat messag\w*|messaging systems?|team messaging|chat tools?|mis.sent messages?|chat overload|chat platforms?|chat communication|chat logs?|mobile messaging|messaging applications?)\b',
'edit':r'\b(?:collaborative (?:writing|authoring|editing)|co.authoring|shared document\w*|editing history|revision histor\w*|text editing|text selection|word process\w*|document edit\w*|document version\w*|document collaboration|document revision\w*|track changes|version control|text entry corrections?|undoing|undo|document review|writing tools?|rich.text edit\w*|copy and paste|copy.paste|document annotat\w*|document comments?)\b',
'recovery':r'\b(?:interrupted tasks?|task (?:switching|resumption|interruptions?|recovery)|interruptions?|resumption (?:lag|cues?|time)|recover\w* from (?:an? )?interruptions?|resuming (?:a |interrupted )?work|resuming (?:a |interrupted )?tasks?|interruption recovery|reinstating context|context restoration|auto.sav\w*|data loss|recovering context|prospective memory cues?)\b',
'scene':r'(?:(?:3.?d|three.dimensional|virtual environments?|camera).*(?:object selection|manipulation|orientation|navigation|rotation|viewpoint|camera control|orbit|picking|target selection|interaction techniques?|occlusion|object placement|object positioning|pointing)|(?:selection|navigation|orientation|manipulation|rotation|occluded objects?).*(?:3.?d |virtual environment|three.dimensional)|arcball|virtual trackball|focus.plus.context|viewpoint transition|selecting occluded|camera navigation|ray casting)'
}
terms={k:re.compile(x,re.I) for k,x in topics.items()}
manuals={
'chat':r'(?:draft|send-later|scheduled-message|edit.*message|move.*message|delete.*message|reply|quote|narrow|follow.*topic|link-to-a-message|resolve-a-topic|compose|message-formatting)',
'edit':r'(?:accept.*change|track.change|version.control|version.history|compare.document|accept.*reject|text-edit|find.*replace|merge.conflict|review.change|document.history|collaboration|local.history)',
'recovery':r'(?:auto.?save|data.recovery|recover|session.restore|hot.exit|back.?up|saving.files|restore.session|restore.previous|restore.tabs)',
'scene':r'(?:3d.*navigation|mouse.navigation|selection.view|navigation.cube|fit.all|view.fit|view.zoom|perspective.view|camera.view|camera.navigation|3d.editor|using.the.3d|3d.viewport|view.selection|select.occluded|selection.methods|view.rotate|box.selection|boxselection|gizmo|transforming.objects|orbit.camera)'
}
def abstract(r):
    md=r.get('metadata') or {}
    if not isinstance(md,dict):md={}
    a=r.get('abstract') or md.get('abstract') or ''
    if isinstance(a,str) and a:return a
    inv=md.get('abstract_inverted_index') or {}
    return ' '.join(v for _,v in sorted((n,w) for w,ns in inv.items() for n in ns))
def scan(families,out):
    hits=[]; counts=Counter();seen=set()
    for family in families:
        for f in sorted((RAW/family).glob('*.gz')):
            for i,line in enumerate(gzip.open(f)):
                counts[family]+=1
                r=json.loads(line)
                if family in ('manualtext','interactionhelp','productguides','appguides'):
                    if len(r.get('text',''))<250:continue
                    title=r.get('path') or r.get('source_path') or r.get('member','')
                    if 'translations/' in title or '/po/' in title:continue
                    match=next((k for k,pat in manuals.items() if re.search(pat,title,re.I)),None)
                    if not match:continue
                    title=(r.get('repo') or r.get('repository') or r.get('application',''))+' '+title
                    score=0
                else:
                    title=' '.join((r.get('title') or '').split())
                    match=next((k for k,pat in terms.items() if pat.search(title)),None)
                    if not match:continue
                    a=abstract(r)
                    if len(a)<120:continue
                    score=sum(w for w,regex in [
                      (4,r'participants?|controlled stud|experiment|field stud|user stud|interviews?'),
                      (3,r'\d+ (?:participants|people|users|subjects)|n\s*=\s*\d+'),
                      (2,r'performanc|efficien|time|accuracy|errors?|workload|trust|privacy'),
                      (3,r'screen|computer|desktop|mobile|software|messag|mouse|keyboard|typing|documents?|text editor'),
                      (1,r'found|results|findings'),
                      (-6,r'patient|neuroimaging|brain activity|clinical|head.mounted|driving simulator|surgic|rodents?|antiretroviral|adherence|chemotherapy')
                    ] if re.search(regex,title+' '+a,re.I))
                key=re.sub(r'\W+','',title.lower())
                if not key or key in seen:continue
                seen.add(key)
                hits.append(dict(topic=match,score=score,title=title,file=f.name,family=family,row=i))
        print(family,counts[family],len(hits),flush=True)
    hits.sort(key=lambda x:(x['topic'],-x['score'],x['title']))
    (ROOT/(out+'.local.json')).write_text(json.dumps(dict(counts=counts,hits=hits)),encoding='utf8')
    print(Counter(x['topic'] for x in hits))
if __name__=='__main__':
    jobs={'studies':['vispapers','chiextra','chiprogram','ahfepapers','reviewpapers','labpapers','hcirxiv','studyabstracts','openalex'],'extra':['cognitiveabstracts'],'manuals':['manualtext','interactionhelp','productguides','appguides']}
    for k in (sys.argv[1:] or jobs):scan(jobs[k],k)
