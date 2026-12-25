from pathlib import Path
import re
def prev(n,f):return Path(f'../research-{n}',f).read_text(encoding='utf8')
def put(f,s):Path(f).write_text(s,encoding='utf8')
for kind in 'ballot_test baseline boundary bridge check_sequence common compare costs departure exercise handoff intentional interleave layout longline panel panelcheck pending preview repeat report retain revisit samples schedule_checks scout sent sweep transfer twotabs unfinished visual watch workflow'.split()+['replay.js','replay.html','child-storage.js']:
 f=kind if '.' in kind else kind+'.py'
 s=prev(234,f)
 s=s.replace('234/','244/').replace('234-','244-').replace('Round 234','Round 244').replace('round234','round244').replace('2.17.51','2.17.55')
 s=s.replace('Floret','Nightjar').replace('Event floristry','Podcast desk').replace('Citrus','Tidelands').replace('Afterglow','Glasshouse').replace('floral brief','episode notes').replace('Floral brief','Episode notes')
 if kind=='samples':
  s=s.replace(' return result',""" for mode in ['plain','same','changed','pending']:
  r=read(here/(f.stem+'.'+mode))
  assert r['source']==matches(f)['output'] and not r.get('issue') and not r['errors'],(f,mode,r.get('issue'))
  result['draft'+mode]=[r[k] for k in ['typed','before','after','one','two','final','reopen']]
 return result""")
 if kind=='replay.js':
  s=s.replace('count=(mode===',"count=mode.startsWith('draft')?7:(mode===")
  insert=prev(241,'replay.js').split(' const middle=',1)[1].split(" $('backStep').disabled",1)[0]
  insert=insert.replace('}[mode]', '}[mode.slice(5)]').replace("mode==='plain'","mode==='draftplain'").replace('the brief','the episode notes')
  s=s.replace(" $('backStep').disabled=step===0;", """ if(mode.startsWith('draft')){
  const pending=mode==='draftpending';
  $('replay').querySelectorAll('th').forEach((c,i)=>c.textContent=['Side','Draft','Chat focus','In log?'][i]);
  const middle="""+insert+" }\n $('backStep').disabled=step===0;")
 if kind=='replay.html':
  s=s.replace('<option value="handoff">','<option value="draftpending">Redo after notes</option><option value="draftchanged">Undo after notes</option><option value="draftsame">No changes to notes</option><option value="draftplain">Chat alone</option><option value="handoff">')
 if kind=='check_sequence':
  s=s.replace("['handoff','handoff2'", "['draftplain','draftsame','draftchanged','draftpending','handoff','handoff2'").replace('range(4 if mode==',"range(7 if mode.startswith('draft') else 4 if mode==").replace('2768','3216')
 if kind=='report':
  s=s.replace('2768','3216').replace("   row['started']=1","""   row['started']=1
   for key in ['plain','same','changed','pending']:
    test=read(here/(name+'.'+key))
    for measure in ['pass','history','kept','draft','saved','private']:row[key+' '+measure]=int(test[measure])""")
  s=s.replace("metric('Starts", """for key in ['plain','same','changed','pending']:
 metric('Draft history '+key,[key+' history'])
 metric('Draft history and restart '+key,[key+' pass'])
metric('Starts""")
 if kind=='compare':
  s=s.replace("task='Go offline", "task='Type Signal 419 into the chat, undo it, edit the notes and save where offered. Return to chat and redo. Go offline")
 if kind=='schedule_checks':
  s=s.replace("'handoff sent baseline transfer revisit repeat boundary departure twotabs interleave unfinished visual pending'", "'trial handoff language intentional sent baseline transfer revisit repeat boundary departure twotabs interleave unfinished visual pending longline'")
 if kind=='longline':s=s.replace(" for name in cfg:\n  f="," for name in cfg:\n  if len(sys.argv)>1 and sys.argv[1] not in name:continue\n  f=")
 put(f,s)
s=prev(241,'trial.py').replace("sys.path.insert(0,str(lab.parent/'research-234'))",'')
put('trial.py',s)
s=prev(241,'live.py').replace('from observed import *',"""from trial import *
steps=['typed','before','after','one','two','final','reopen']""").replace('241/Review','244/Review')
put('live.py',s)
s=prev(237,'language.py').replace('n=int(sys.argv[1])','n=244').replace('folder=lab/str(n)',"folder=lab/'language'").replace('len(sys.argv)>2 and sys.argv[2]', 'len(sys.argv)>1 and sys.argv[1]')
s=s.replace(" r['draftStyle']=inspect(t)",""" r['draftStyle']=inspect(t)
 if not r['multiline']:
  r['pass']=False
  r['unsupported']='Shift+Enter did not produce the requested two-line draft'
  t.screenshot(path=folder/(name+'.draft.png'))
  return""")
put('language.py',s)
put('frames.py',"""import extra,buildreview
old=extra.wrap
def checked(s):
 allowed=[]
 for i,tag in enumerate(allowed):
  assert s.count(tag)<=1 and f'__EMPTY_FIELD_{i}__' not in s
  s=s.replace(tag,f'__EMPTY_FIELD_{i}__')
 result=old(s)
 for i,tag in enumerate(allowed):result=result.replace(f'__EMPTY_FIELD_{i}__',tag)
 return result
extra.wrap=buildreview.wrap=checked
""")
