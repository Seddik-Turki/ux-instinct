from pathlib import Path
for n in [278,280]:
 folder=Path('../research-'+str(n))
 def change(file,*pairs):
  f=folder/file
  s=f.read_text(encoding='utf8')
  for a,b in pairs:
   assert a in s,a
   s=s.replace(a,b,1)
  f.write_text(s,encoding='utf8')
 change('results.py',('def trial(', "scenes['focus']=['before','click','typed','selected','opened']\ndef trial("),("if k=='repeat':","if k in ['repeat','focus']:"),("/'research-281'/v/","/'research-281'/(('focus-' if k=='focus' else '')+v)/"),("note='—' if k=='repeat'", "note=('Focused' if x['focused'] else 'Away') if k=='focus' else '—' if k=='repeat'"))
 change('replay.html',('</select>','<option value="focus">Keep typing after Send</option></select>'),('<th>Briefing</th>','<th id="fieldLabel">Briefing</th>'))
 change('replay.js',("const names=mode===", """$('fieldLabel').textContent=mode==='focus'?'Chat focus':'Briefing';
 const names=mode==='focus'?['Type Signal 419','Click Send','Type Pine 826 immediately','Press ← then Shift + ←','Close and reopen']:mode==="""),("$('story').textContent=mode===", """$('story').textContent=mode==='focus'?'Click Send online and start typing again after 100 ms without clicking the field. Check where the new draft lands and whether it survives reopening.':mode==="""))
 change('verify.py',('==304','==384'))

