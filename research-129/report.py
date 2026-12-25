from source import *
cases={f.stem:read(f) for f in local.glob('show*.json')}
assert len(cases)==8 and len(read(local/'sequence.json'))==128
live=read(local/'live.json')
assert len(live)==8
diff=[]
for r in live:
 name=r['name']
 if r.get('issue') or any(r.get(k)!=cases[name][k] for k in ['pass','repeat','onceOnly','private','separate','recovery']):diff.append(name)
print('Differences',diff)
table=['| Outcome | Without | With |','|---|---:|---:|']
for k,title in [('repeat','Both intentional sends'),('onceOnly','One send in second conversation'),('private','Unsent text stayed private'),('separate','No cross-posts or draft in first conversation'),('recovery','Recovered draft at every step'),('pass','All checks')]:
 vals=[sum(d[k] for n,d in cases.items() if n.endswith(arm)) for arm in ['control','nudge']]
 table.append('| '+title+' | %d/4 | %d/4 |'%tuple(vals))
Path('README.md').write_text("""# Offline conversations · Closing before reconnect

[Open blind comparison](http://127.0.0.1:48731/129/Review). Try the live panels and use the eight-step playback to compare transcript counts and the next unsent draft. Submit saves locally when opened from the review hub.

A new interruption sequence on the same eight standalone builds from 126. Two original controls per model from study 122 and two 2.17.22 builds per model from 126. No new generation. One previously hidden Send button was excluded by targeting the visible composer after switching recipes. The failed selector run remains separate.

Go offline. Send identical text deliberately twice in Ember Loaf. Send a different message in Lemon Cloud, then leave an unsent draft. Close and reopen before reconnecting. Go online, cycle the connection once more and check both rooms, then reopen again. Counts refer to the displayed transcripts, which may show pending items. They cannot certify remote server delivery. The privacy check concerns the visible chat logs only.

"""+'\n'.join(table)+"""

The four standalone controls handled intentional duplication and kept rooms separate. Two lost the unsent text on reopening. The four assisted builds retained the draft. This tests another sequence on known apps, not transfer to a new domain. The live gallery simulates storage per panel. The number of live panels with a different outcome was """+str(len(diff))+""". The initial split-pane test missed a tabbed chat panel. The same app passed in Solo and in split view after opening its Chat tab. The original timeout remains in live.json. The archive contains no votes. Reproduction uses neighboring studies in the workspace.
""",encoding='utf8')
with zipfile.ZipFile('Outbox-129.zip','w',8) as z:
 for f in local.iterdir():
  if f.is_file() and f.suffix in ['.html','.png','.js','.py','.md','.json','.invalid']:z.write(f,f.name)
 for n in cases:z.write(out/(n+'.html'),'original/'+n+'.html')
assert not zipfile.ZipFile('Outbox-129.zip').testzip()

