from pathlib import Path
import re
base=Path('../research-350')
def get(k):return (base/k).read_text(encoding='utf8')
for n in [355,356]:
 lab=Path('../research-'+str(n))
 def save(k,s): (lab/k).write_text(s,encoding='utf8')
 if n==355:
  title='Errata'
  task='Edit the first story and start a message. Switch stories, then come back. Send offline and reconnect. Did each story keep its own changes?'
  groups={'Switch stories':dict(first='Edit first story',second='Open second story',editedSecond='Edit second story',homeAgain='Return to first',homeReload='Reopen first',otherReload='Reopen second'),'Offline chat':dict(offlineDraft='Draft offline',queued='Click Send',checkOther='Inspect other story',afterClose='Reopen',onlineAgain='Reconnect')}
 else:
  title='Helio'
  task='In end view, turn the cobalt slat. Try Escape before release and Undo after a second turn. Compare typing and editing in the two fields.'
  groups={'Tilt':dict(zip(['turn.'+x for x in ['top','grab','turn','drop','undo','redo']],['End view','Pick cobalt','Drag 32°','Release','Undo','Redo'])),'Cancel and resize':dict(zip(['cancel.escape','cancel.drop','resize.turn','resize.resize','resize.tiny','resize.drop'],['Escape','Late release','Drag','Resize','Move 2 px','Release'])),'Keyboard':dict(zip(['arrow.picked','arrow.once','arrow.held','arrow.undo','arrow.redo'],['Select','Right arrow','Repeat key','Undo','Redo'])),'Orbit':dict(zip(['oblique.orbit','oblique.away','oblique.back','oblique.drop'],['Orbit','Drag','Return','Release']))}
 groups.update({'Edit and chat':dict(written='Type in both',back='Undo prose',forward='Redo prose',sent='Undo after Send'),'Immediate closure':{'close-note':'Reopen prose','close-chat':'Reopen chat'}})
 keys=[k for g in groups.values() for k in g]
 options=''.join('<optgroup label="'+g+'">'+''.join(f'<option value="{key}">{v}</option>' for key,v in items.items())+'</optgroup>' for g,items in groups.items())
 html=get('visual.html')
 html=html[:html.index('<optgroup')]+options+html[html.index('<option value="1280"'):]
 save('visual.html',html)
 s=get('compare.py').replace('350',str(n)).replace('Pinwheel',title)
 s=re.sub('    for step in .*?:\\n', '    for step in '+repr(keys)+':\n',s)
 s=re.sub("task='Try the top view.*?'\\)\\)","task="+repr(task)+"))",s)
 save('compare.py',s)
 s=get('steps_test.py').replace('350',str(n))
 s=s.replace("field.locator('canvas').first.wait_for(state='attached',timeout=15000)","field.wait_for(state='attached',timeout=15000)")
 s=s.replace('interrupt.first',keys[0]).replace('interrupt.undone',keys[1])
 s=re.sub('   for w in .*?:\\n', '   for w in '+repr(keys)+':\n',s)
 save('steps_test.py',s)
 save('ballot_test.py',get('ballot_test.py').replace('350',str(n)))
 save('live_tab.py',get('live_tab.py').replace('350',str(n)))
 s=(lab/'check.py').read_text(encoding='utf8').split('def describe')[0]
 s+=get('check.py').split('def result')[0][get('check.py').index('def describe'):].split(" h=readv(f,'keys')")[0]
 modes=[] if n==355 else [(m,[k.split('.')[1] for k in keys if k.startswith(m+'.')]) for m in ['turn','cancel','resize','arrow','oblique']]
 s=re.sub(' for mode,steps in .*?:\\n',' for mode,steps in '+repr(modes)+':\n',s).replace('Blue, red, green','Cobalt, terracotta, sage')
 if n==355:
  for kind,group in zip(['switch','queue'],list(groups.values())[:2]):
   s+=f" data=readv(f,'{kind}')\n for k in {list(group)!r}:\n"
   if kind=='switch':s+="  v=data[k];out[k]='Manuscript edit '+('1' if 'Quartz 628' in v['note'] else '2' if 'Basalt 482' in v['note'] else 'absent')+'. Chat draft '+('1' if 'Cotton 429' in v['chat'] else '2' if 'Linen 925' in v['chat'] else 'absent')+'.'\n"
   else:s+="  v=data[k];out[k]='Copies in conversation '+str(v['count'])+'. Composer '+('empty' if not v['chat'] else 'contains later draft' if 'Birch 493' in v['chat'] else 'contains text')+'.'\n"
 s+="""
 for k in ['close-note','close-chat']:
  v=readv(f,k)
  out[k]='After immediate close, '+('final edit restored.' if v['exact'] else 'earlier text restored.' if v['stale'] else 'initial text restored.' if v['missing'] else 'content changed.')
 return out
"""
 save('check.py',s)
 print(n,len(keys),len(keys)*16)

