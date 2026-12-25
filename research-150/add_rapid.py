from pathlib import Path
def update(name,*pairs):
 p=Path(name)
 s=p.read_text(encoding='utf8')
 for a,b in pairs:
  assert a in s
  s=s.replace(a,b)
 p.write_text(s,encoding='utf8')
update('replay.html',('</select>','<option value="rapid">Type now or switch fields</option></select>'))
update('replay.js',("const actions=mode", "const actions=mode==='rapid'?['Type Dahlia 386','Focus after typing','Chat draft','First message']:mode"),("textContent=mode==='continuity'?'Click","textContent=mode==='rapid'?'Click Send, then start typing immediately in chat or click the care editor first and type there. Both tests use the same words. Check the destination and the number of messages.':mode==='continuity'?'Click"),("textContent=mode==='continuity'?'Online'", "textContent=mode==='rapid'?'Chat':mode==='continuity'?'Online'"),("textContent=mode==='continuity'?'Offline'", "textContent=mode==='rapid'?'Care':mode==='continuity'?'Offline'"))
update('samples.py',(" return dict(continuity=", """ rapid=read(f.with_suffix('.rapid'))
 def now(k):
  rr=rapid[k]
  assert not rr.get('issue') and not rr['errors']
  return [rr['value'] or 'Empty','In field' if rr['focused'] else 'Elsewhere',rr['chat'] or 'Empty',str(rr['first'])+' sent'+(' and leaked' if rr['leak'] else '')]
 return dict(rapid=list(map(list,zip(now('rapid'),now('care')))),continuity="""))
update('check_sequence.py',("'stale','continuity']","'stale','continuity','rapid']"),('==2304','==2432'))
update('report.py',('==2304','==2432'))

