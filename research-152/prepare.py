from pathlib import Path
src=Path('../research-146')
for name in ['samples.py','replay.js','replay.html','compare.py','live.py','ballot_test.py','check_sequence.py']:
 s=(src/name).read_text(encoding='utf8').replace('146','152')
 if name=='samples.py':
  s=s.replace("dest=Path(f.stem", "dest=Path('../research-146')/Path(f.stem").replace(" return result",""" r=read(Path(f.stem+'.json'))
 assert r['valid'] and not r.get('issue') and not r['errors'] and sha(f.read_bytes())==r['sha']
 result['swap']=[[' / '.join(format(v,'.2f') for v in r[k][i]) for i in [1,0]] for k in ['start','held','released','fresh','undo1','undo2']]
 return result""")
 if name=='compare.py':
  s=s[:s.index("   task=")]+"""   task='Click the kiln in the list. Hold Right and click the workbench while still holding Right. Release, tap Right once, then undo twice. Did each item move only when intended? Review the recorded coordinates below.'
"""+s[s.index('   rows.append'):]
  s=s.replace('The optional interruption buttons','For the separate drag test the optional interruption buttons')
 if name=='check_sequence.py':s=s.replace("['frame','key']","['swap','frame','key']").replace("mode=='frame'","mode=='swap'").replace('==192','==288')
 if name=='replay.html':s=s.replace('<option value="frame">','<option value="swap">Select another object</option><option value="frame">').replace('Coordinates in metres.','Coordinates in metres. X / Z gives both floor coordinates.')
 if name=='replay.js':
  s=s.replace("const actions=[","const actions=mode==='swap'?['Start','Hold Right on kiln','Select bench, repeat and release','New Right tap','Undo tap','Undo hold']:[").replace("textContent=mode==='key'","textContent=mode==='swap'?'Follow both objects as selection changes. The held key should stop until a fresh press.':mode==='key'").replace("='Kiln X'","=mode==='swap'?'Kiln':'Kiln X'").replace("='Kiln Z'","=mode==='swap'?'Bench':'Kiln Z'")
 Path(name).write_text(s,encoding='utf8')
