from pathlib import Path
for f in ['compare.py','inspect_runs.py','replay.html','replay.js','check_sequence.py','ballot_test.py','live.py']:
 s=Path('../research-258',f).read_text(encoding='utf8').replace('258','265')
 if f=='compare.py':
  s=s[:s.index('   task=')]+"""   task='Send Signal 419, then type Pine 826 without sending. Use Reopen to check what survived. The replay adds a separate tab that saves notes after the send.'
"""+s[s.index('   rows.append'):]
  s=s.replace('erase{n}','outbox{n}').replace('Cleared drafts','Send then save')
 if f=='inspect_runs.py':
  s=s.replace("['clear','replace']","['offline','online']").replace("['initial','peer','writer','before','after']","['typed','peer','sent','next','before','reopen','final','other']")
  s=s[:s.index(' rows=')]+""" def line(k):
  row=d[k]
  state='Absent' if not row['count'] else 'Repeated' if row['count']>1 else 'Queued' if row['queued'] else 'In chat'
  if row['leak']:state+=' + leak'
  return [row['draft'] or 'Empty',state,('Saved' if d['notes'] else 'Lost edit') if k=='final' else 'Other' if k=='other' else 'Unchecked' if k=='reopen' else 'Original']
 return [line(k) for k in steps]
"""+s[s.index('def trial'):]
  s=s.replace("['shared','sync','exact','stale','private','notes','both']","['shared','sentOnce','nextReady','restored','revived','queueSafe','delivered','private','notes','pass']")
 if f=='replay.html':
  s=s[:s.index('<option')]+"""<option value="offline">Send offline</option><option value="online">Send online</option>"""+s[s.index('</select>'):]
  s=s.replace('Tab</th><th>Draft','Draft</th><th>Signal 419')
 if f=='replay.js':
  s=s[:s.index(' const mode=')]+""" const mode=$('method').value,count=8;
 $('story').textContent='Type Signal 419 and open a second tab. Send '+mode+' in the first tab and start Pine 826. Edit notes in the second tab and close the writer first.';
 $('move').textContent=(step+1)+' / 8 · '+['Start a draft','Second tab opens','Writer sends','Writer types again','Second tab before saving','Close both and reopen',mode==='offline'?'Reconnect and check notes':'Check message and notes','Switch project'][step];
 $('explain').textContent='Gold marks changes, including tab switches. In chat means one visible copy without a queue label. Use ← and → on replay buttons.';
"""+s[s.index(" $('backStep').disabled"):]
 if f=='check_sequence.py':s=s.replace('range(5)','range(8)').replace('320','512').replace("mode=='clear'","mode=='offline'")
 Path(f).write_text(s,encoding='utf8')
