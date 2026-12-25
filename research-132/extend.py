from pathlib import Path
def change(n,a,b):
 p=Path(n)
 s=p.read_text(encoding='utf8')
 assert a in s
 p.write_text(s.replace(a,b),encoding='utf8')
change('samples.py',"'queue','arrows'","'queue','arrows','size'")
change('samples.py',' return dict(arrows=',""" heights=read(f.with_suffix('.heights'))
 def at(h):
  row=heights[str(h)]
  assert not row.get('issue') and not row.get('errors')
  return ['Clicked' if row['clicked'] else 'Missed','Clear' if row['clear'] else 'Check text']
 stamps=[at(h) for h in [860,720,600]]
 stamps.append([str(sum(s[0]=='Clicked' for s in stamps))+' of 3',str(sum(s[1]=='Clear' for s in stamps))+' of 3'])
 return dict(size=stamps,arrows=""")
change('replay.html','</select>','<option value="size">Short windows</option></select>')
change('replay.js',' const actions=arrows?',""" const size=$('method').value==='size';
 const actions=size?['1280 × 860','1280 × 720','1280 × 600','Heights passed']:arrows?""")
change('replay.js','textContent=arrows?',"""textContent=size?'With the offline banner and a draft, can you read the total and click the center of Send? Each height starts from a fresh app.':arrows?""")
change('replay.js',"size?'With the offline banner and a draft, can you read the total and click the center of Send? Each height starts from a fresh app.':arrows?'Quantity'","size?'Send center':arrows?'Quantity'")
change('replay.js',"size?'With the offline banner and a draft, can you read the total and click the center of Send? Each height starts from a fresh app.':arrows?'Draft or result'","size?'Price text':arrows?'Draft or result'")
change('check_sequence.py',"'native','arrows'","'native','arrows','size'")
change('check_sequence.py','==768','==896')
change('check_sequence.py',"mode=='recipe'","mode=='size'")
change('compare.py','Try Up and Down on the quantity.','Try Up and Down on the quantity. Choose Short windows to inspect offline layout.')
change('batch.py',"'twotabs','rapid'","'twotabs','rapid','hitDraft','heights'")
change('check_sequence.py','if t==1','if t==1')
change('report.py','==768','==896')
change('live.py','for j,side', 'for j,side')
s=Path('../research-128/ballot_test.py').read_text()
s=s[:s.index('import json')]+"""import json
for page in ['Review','Revision']:
 expected='show1-sol-prior' if page=='Revision' else None
 script=s.replace('89/Review','132/'+page)
 if expected:
  bad=json.loads(Path('outputs/'+expected+'.dom').read_text())['1280']['errors']
  assert bad==['missing ) after argument list']
  script=script.replace("  assert not errors\\n  b.close()", "  assert errors=="+repr(bad)+",errors\\n  b.close()")
 exec(script)
"""
Path('ballot_test.py').write_text(s)

