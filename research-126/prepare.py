from pathlib import Path
def change(n,a,b):
 p=Path(n)
 s=p.read_text(encoding='utf8')
 assert a in s
 p.write_text(s.replace(a,b),encoding='utf8')
change('report.py','rows=[]',"""tests['Quantity arrows and draft']='movement.scaled movement.restored movement.ArrowUpFocused movement.ArrowDownFocused'
tests['Combined behavior']='movement.scaled movement.restored movement.ArrowUpFocused movement.ArrowDownFocused history.all native.all cross.both queue.protected queue.count'
rows=[]""")
change('report.py',"if row['editor']=='dialog' and suffix not in ('journey','queue','cross'):","if row['editor']=='dialog' and suffix not in ('journey','queue','cross','movement'):")
change('report.py',"row[label]=int(all(vals)) if vals else ''","row[label]=int(all(vals)) if vals else (0 if label=='Combined behavior' else '')")
change('samples.py',' return dict(native=',""" m=read(f.with_suffix('.movement'))
 def quantity(key):
  qty,ingredients,text=m[key]
  return [str(qty),text or 'Empty']
 return dict(arrows=[['Draft typed','Caret moved' if m['caret'] else 'Check caret'],quantity('ArrowUp'),quantity('ArrowDown'),['Scaled' if m['scaled'] else 'No scaling','Restored' if m['scaled'] and m['restored'] else 'Check result']],native=""")
change('replay.html','</select>','<option value="arrows">Quantity arrows</option></select>')
change('replay.js',' const actions=undo?',""" const arrows=$('method').value==='arrows';
 const actions=arrows?['Chat · Left','Yield · Up','Yield · Down','Ingredient check']:undo?""")
change('replay.js','textContent=undo?',"""textContent=arrows?'Type a draft and move the caret left. Focus yield and press Up, then Down. Check the draft and ingredient amounts.':undo?""")
change('replay.js',"textContent=(tabs||undo)?'Method edit'","textContent=arrows?'Yield':(tabs||undo)?'Method edit'")
change('replay.js',"textContent=(tabs||undo)?'Chat draft'","textContent=arrows?'Draft or result':(tabs||undo)?'Chat draft'")
change('check_sequence.py',"'keyboard','native'","'keyboard','native','arrows'")
for n in ['check_sequence.py','report.py']:change(n,'==320','==384')
change('report.py','Keyboard undo or Browser undo','Keyboard undo, Browser undo or Quantity arrows')

