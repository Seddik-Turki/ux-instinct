"""Index subject-specific snippets by URL hash only. Public product manuals from the local archive."""
from pathlib import Path
import json,sys,re
here=Path(__file__).resolve().parent
sys.path.insert(0,str(here.parent/'research-39'))
from discover import records
patterns={
 'drafts':r'\b(?:drafts?|unsent messages?)\b.{0,105}\b(?:other devices?|another device|sync\w*|linked devices?|channels?|threads?|conversation|replies|reply|another tab|on this device|local storage)\b',
 'pointer':r'\b(?:pointercancel|touchcancel|lostpointercapture|pointer capture|cancel(?:led|ing|ling)? (?:the )?drag|cancel(?:led|ing|ling)? (?:the )?gesture)\b',
 'review':r'\b(?:accept\w*|reject\w*|undo|revert\w*)\b.{0,73}\b(?:revisions?|proposed changes?|suggested (?:edits?|changes?)|edits?|tracked changes?|suggestions?)\b',
 'restore':r'\b(?:restore|recover|compare|view)\b.{0,58}\b(?:snapshots?|previous versions?|conflict(?:ing)? (?:copies|version)|unsaved (?:text|changes?|drafts?))\b'}
matched={}
for meta,t in records():
 if meta['url'] in matched:continue
 hits={k:len(re.findall(p,t,re.I)) for k,p in patterns.items()}
 if any(hits.values()):matched[meta['url']]=dict(**meta,hits=hits)
result=sorted(matched.values(),key=lambda x:x['url'])
(here/'pages.local.json').write_text(json.dumps(result,indent=2))
for k in patterns:
 ids=sorted((i for i,r in enumerate(result) if r['hits'][k]),key=lambda i:-result[i]['hits'][k])
 print(k,len(ids),[(i,result[i]['path'].split('/')[-1][:34]) for i in ids[:10]])
