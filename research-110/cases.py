prefix="Build a standalone HTML workspace for a community radio station. "
suffix=" Include a chat for each show. Messages wait in a queue while offline. Use localStorage and two textareas."
positive=[
"Producers write show notes and can revisit earlier versions.",
"Let hosts edit the running order and browse saved versions.",
"Each show has a script the host can revise, with version history.",
"Give each producer a place to draft episode summaries and restore previous drafts.",
"Hosts can write and revise a script and open earlier versions.",
"Include editable production notes with revision history.",
"Let hosts take notes for each episode and return to previous versions.",
"Producers maintain an editable rundown with saved versions.",
"Write and edit scripts with saved versions for each show.",
"Include a script editor with version history.",
"Provide a notes editor with version history.",
"Each show has a space for writing rehearsal notes with saved versions.",
"Each show has a document editor with saved versions."]
negative=[
"Show previous versions of our audio driver.",
"Play earlier versions of each audio mix.",
"Let producers edit the playback queue and view earlier versions of recordings.",
"Show off the features of a document editor with version history.",
"Display read-only scripts and saved versions.",
"Show the version history of the station software.",
"Give hosts a script editor without saved versions.",
"Display a screenshot of a notes editor with version history.",
"Hosts can view notes and earlier versions, but cannot edit them.",
"Let hosts edit notes. List earlier versions of the podcast player.",
"Use a read-only script viewer with earlier versions.",
"Let hosts write a script, but no version history.",
"Let hosts edit the running order. No saved versions.",
"Let hosts edit their profiles and browse saved versions of their avatars.",
"Include a notes editor with saved versions for reference only.",
"Provide an editable script with earlier versions. Never allow restoration.",
"Let hosts edit a script with preview-only version history."]
cases=[(prefix+s+suffix,w) for w,items in [(True,positive),(False,negative)] for s in items]
if __name__=='__main__':
 import json,sys
 sys.path.insert(0,sys.argv[1] if len(sys.argv)>1 else '../research-108/release')
 from package import route
 rows=[]
 for i,(q,w) in enumerate(cases):
  ids,_,scene,detail=route.plan(q)
  text=route.guidance(q,True)
  actual='Archive current notes' in text
  rows.append(dict(brief=q,expected=w,actual=actual,topics=ids,chars=len(text)))
  if actual!=w:print(i,w,ids,scene,detail)
 print(len(rows),sum(r['actual']==r['expected'] for r in rows))
 open('after.json' if len(sys.argv)>1 else 'before.json','w').write(json.dumps(rows,indent=2))
