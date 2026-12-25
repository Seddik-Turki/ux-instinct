from pathlib import Path
def sub(n,a,b):
 p=Path(n)
 s=p.read_text(encoding='utf8')
 assert a in s
 p.write_text(s.replace(a,b),encoding='utf8')
for f in ['samples.py','check_sequence.py']:sub(f,"'arrows','size'","'arrows','size','ime','phone','sentKey','sentNative'")
for f in ['report.py','check_sequence.py']:sub(f,'==896','==1408')
sub('samples.py',' return dict(size=stamps',""" trace=read(f.with_suffix('.trace'))
 ime=[[yes if v[k] else no for v in trace] for k,yes,no in [('private','Private','Stored early'),('confirmed','Visible','Missing'),('saved','Saved','Missing'),('recovered','Restored','Missing')]]
 widths=[r for r in read(root/'narrow.json') if r['name']==f.stem]
 assert len(widths)==3
 phone=[[str(r['extra'])+' px','Fits' if r['extra']<=1 else 'Overflow'] for r in widths]
 phone.append(['Widths passed',str(sum(r['extra']<=1 for r in widths))+' of 3'])
 def sent(mode):
  r=read(f.with_suffix('.sent'+mode))
  assert not r.get('issue') and not r['errors']
  return [['Edited' if a.startswith('Pollen 864') else 'Original',b or 'Empty'] for a,b in [r[k] for k in ['undo1','undo2','redo','undoNote']]]
 return dict(ime=ime,phone=phone,sentKey=sent('shortcut'),sentNative=sent('browser'),size=stamps""")
sub('replay.html','</select>','<option value="ime">Japanese input</option><option value="phone">Narrow phones</option><option value="sentKey">Undo after Send · keys</option><option value="sentNative">Undo after Send · browser</option></select>')
sub('replay.js',' const actions=size?',""" const mode=$('method').value,ime=mode==='ime',phone=mode==='phone',sent=mode.startsWith('sent');
 const actions=ime?['Preedit privacy','Commit 港','Local storage','Reload']:phone?['390 px wide','360 px wide','320 px wide','Summary']:sent?['Undo new draft','Undo again','Redo new draft','Undo notes']:size?""")
sub('replay.js',"""$('story').textContent=size?""","""$('story').textContent=ime?'Compose みなと, confirm 港 and reload. Only the confirmed character should be saved. Notes and chat are tested separately.':phone?'Measure the horizontal page overflow at each phone width. A one-pixel tolerance covers rounding.':sent?'Edit notes. Send “Signal 419” and type “Iris 174”. Undo chat twice, redo once and undo notes. The sent message should stay out of the composer.':size?""")
sub('replay.js',"""$('metric1').textContent=size?""","""$('metric1').textContent=phone?'Extra width':(sent||ime)?'Notes':size?""")
sub('replay.js',"""$('metric2').textContent=size?""","""$('metric2').textContent=phone?'Result':(sent||ime)?'Draft':size?""")
sub('report.py','arms=[',"""tests['IME privacy and reload']=''
tests['Narrow screens']=''
tests['Combined with IME and narrow screens']=''
tests['After Send via keyboard']='sentshortcut.pass'
tests['After Send via browser']='sentbrowser.pass'
arms=[""")
sub('report.py',' rows.append(row)\nwith open',""" tr=read(f.with_suffix('.trace'))
 widths=[x for x in read(root/'narrow.json') if x['name']==f.stem]
 assert len(tr)==2 and len(widths)==3
 row['IME privacy and reload']=int(all(x['preedit'] and x['private'] and x['confirmed'] and x['recovered'] for x in tr))
 row['Narrow screens']=int(all(x['extra']<=1 for x in widths))
 row['Combined with IME and narrow screens']=row['Combined with all heights']*row['IME privacy and reload']*row['Narrow screens']
 rows.append(row)
with open""")
sub('report.py','The startup failure counts','Any startup failure counts')
sub('report.py','or Short windows','Short windows, Japanese input, Narrow phones or Undo after Send')
sub('check_sequence.py',"mode=='size'","mode=='ime'")
sub('compare.py','Choose Short windows to inspect offline layout.','Check the Japanese input and Undo after Send recordings.')

