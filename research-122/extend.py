from pathlib import Path
def change(p,old,new):
 path=Path(p)
 s=path.read_text(encoding='utf8')
 assert old in s,p
 path.write_text(s.replace(old,new),encoding='utf8')
change("replay.js"," const actions=recipe?", """ const tabs=$('method').value==='tabs';
 const actions=tabs?['Tab 2 · Before editing','Tab 1 · Save method','Tab 2 · Type draft','Fresh tab · Reopen']:recipe?""")
change('replay.js',"$('story').textContent=recipe?", """$('story').textContent=tabs?'Open Ember Loaf in two tabs. Add “Pollen 864” to the method in the first. Type “Signal 419” in chat in the second. Close both tabs and reopen. What survived?':recipe?""")
change('replay.js',"'metric1').textContent=recipe?","'metric1').textContent=tabs?'Method edit':recipe?")
change('replay.js',"'metric2').textContent=recipe?","'metric2').textContent=tabs?'Chat draft':recipe?")
change('samples.py',' return dict(recipe=[',""" t=read(f.with_suffix('.twotabs'))
 assert t['valid'] and not t.get('errors')
 return dict(tabs=[['Pollen 864' if a else 'Absent','Signal 419' if b else 'Empty'] for a,b in t['states']],recipe=[""")
change('check_sequence.py',"['recipe','queue']","['tabs','recipe','queue']")
change('check_sequence.py','==128','==192')
change('compare.py','Reopen restores one panel’s saved data. Restart pair clears both panels. Reopen simulates a new session in the selected panel.','Reopen simulates a fresh tab on one side. Restart pair clears both panels.')
change('report.py','==128','==192')
change('report.py','Select Recipe editing or Offline send.','Select Two open tabs, Recipe editing or Offline send.')
