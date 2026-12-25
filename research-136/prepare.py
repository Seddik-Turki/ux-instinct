from pathlib import Path
for n in ['compare.py','live.py','check_sequence.py','ballot_test.py','replay.html','replay.js','samples.py','mixed.py']:
 s=(Path('../research-133')/n).read_text(encoding='utf8').replace('/133/','/136/').replace("'133/","'136/").replace("133-'+","136-'+").replace("Round 133","Round 136")
 modes="['plain','right','undo','escape']"
 s=s.replace("['End','Cancel','touchEnd','touchCancel']",modes).replace("mode=='End'","mode=='plain'")
 if n=='mixed.py':
  s=s[:s.index(' c=p.context')]+""" if mode!='plain':key(p,dict(right='ArrowRight',undo='Control+z',escape='Escape')[mode])
 else:p.wait_for_timeout(260)
 r['otherMove']=coordinates(p)
 """+s[s.index('p.mouse.move(x-63'):]
  s=s[:s.index(" r['valid']")]+""" r['valid']=isolated(a,b) and any(v[0]=='pointerdown' and v[3] and v[4]=='CANVAS' for v in ev)
 r['ignored']=b==r['otherMove']
 r['cancelled']=a==r['otherMove']==d==e==r['undo']==r['redo']
 r['owner']=r['ignored'] and d!=b and isolated(a,d) and d==e
 r['history']=r['owner'] and r['undo']==a and r['redo']==e
 p.close()
"""+s[s.index('with sync_playwright()'):]
  s=s.replace("['End','Cancel']",modes)
 if n=='compare.py':
  s=s[:s.index('   task=')]+"""   task='Drag the blue kiln. While holding the mouse, press Right, then continue dragging. Release and try Undo and Redo. Repeat with Ctrl+Z or Escape during a fresh drag.'
"""+s[s.index('   rows.append'):]
 if n=='replay.html':
  s=s[:s.index('<option')]+"""<option value="plain">Drag alone</option><option value="right">Right during drag</option><option value="undo">Undo during drag</option><option value="escape">Escape during drag</option>"""+s[s.index('</select>'):]
 if n=='replay.js':
  s=s[:s.index(' const actions')]+""" const actions=['Start','Drag',{plain:'Wait',right:'Right',undo:'Undo',escape:'Escape'}[mode],'Continue moving','Release','Undo','Redo']
 $('story').textContent='Watch for jumps. A completed drag should take one Undo. Escape should cancel it and leave no new history.';
 """+s[s.index(" $('metric1')"):]
 Path(n).write_text(s,encoding='utf8')

