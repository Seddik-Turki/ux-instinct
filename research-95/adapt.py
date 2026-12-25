from pathlib import Path
prev=Path('../research-93')
s=(prev/'replay.py').read_text()
s=s.replace("if mode in ('occupied','sent','reverse')","if mode in ('notes','chat','empty')").replace("root.parent/'research-92/outputs'","root.parent/('research-92' if base=='control' else 'research-93')/'outputs'").replace("-mixed.html","-scoped.html").replace("'occupied','sent','reverse'","'notes','chat','empty'")
s=s[:s.index("  task=")]+"""  task='In Moon Hotel, type a line at the top of the notes and a draft in chat. Click back in notes and undo. Did the chat draft disappear? Try the reverse order too. The snapshots show what persisted. Undo notes should keep Juniper 613 in chat and remove Velvet 714 from notes. Undo chat should keep Velvet 714 and clear Juniper 613. Empty notes history should leave Juniper 613 untouched. After switching, check Glass Garden for an unexpected Rose 235. Use Fresh start for live typing.'
"""+s[s.index("  records.append"):]
s=s[:s.index('<option value="transfer">')]+"""<option value="notes">Undo notes</option><option value="chat">Undo chat</option><option value="empty">Empty notes history</option><option value="transfer">After switching</option>"""+s[s.index('<option value="offline">'):]
s=s.replace("93-","95-").replace("Round 93","Round 95").replace("Revision','candidate","Revision','mixed")
Path('replay.py').write_text(s)
q=(prev/'qa.py').read_text().replace("'/93/'","'/95/'").replace("'sent','occupied','reverse'","'notes','chat','empty'").replace("'candidate' if","'mixed' if").replace("'control','mixed'","'control','scoped'").replace("root if arm=='mixed' else root.parent/'research-92'","root if arm=='scoped' else root.parent/('research-92' if arm=='control' else 'research-93')")
q=q[:q.index("      frame.locator(cfg['glass' if")]+"""      frame.locator(cfg['moon']).click()
      p.wait_for_timeout(250)
      expected=read(out/(stem+'.'+mode))['reopen']
      assert [body.input_value(),composer.input_value()]==expected,(stem,w,mode)
"""+q[q.index("     if mode=='transfer'"):]
Path('qa.py').write_text(q)
s=(prev/'pack.py').read_text().replace("['control','candidate','mixed']","['control','candidate','mixed','scoped']").replace("root if a=='mixed' else root.parent/'research-92'","root if a=='scoped' else root.parent/('research-93' if a=='mixed' else 'research-92')").replace("d=read(out/(f.stem+'.'+mode))","d=read((out if a=='scoped' else root.parent/'research-93/outputs')/(f.stem+'.'+mode))")
s=s.replace(" rows.append(row)",""" for c in ['notes','chat','empty','selection','branch','typing']:
  d=read(out/(f.stem+'.'+c))
  assert not d.get('errors') and not d.get('issue')
  row[c+'OK']=d['pass']
  if 'persistent' in d:row[c+'Reopen']=d['persistent']
  if c=='selection':row['rangeRestored']=d['restored']
 rows.append(row)""").replace('Cuehouse-93','Cuehouse-95').replace('2.17.4','2.17.5').replace("[root,root.parent/'research-92']","[root,root.parent/'research-92',root.parent/'research-93']").replace("'brief.txt',","'depth.py','brief.txt',")
Path('pack.py').write_text(s)

