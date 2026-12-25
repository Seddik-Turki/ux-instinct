from pathlib import Path
for f in ['verify.py','live.py','ballot_test.py','compare.py','replay.html','replay.js']:
 s=Path('../research-257',f).read_text(encoding='utf8').replace('257','264').replace('Footlights','Loft').replace('staircase','armchair').replace('Staircase','Armchair').replace('Arch</th>','Sofa</th>').replace('Bench</th>','Table</th>').replace('scenery inventory','furniture inventory').replace('on the stage','in the room').replace('stage','room').replace('Set design','Furniture').replace("'list':tap","'list':tap,'tab':tap")
 if f=='compare.py':
  s=s[:s.index("    if f.stem==")]+s[s.index("    for key,steps"):]
  s=s.replace('Repeat from the furniture inventory.', 'Repeat from the furniture inventory. Try Tab to reach the armchair without clicking.')
  s=s.replace('    probes.append(trace)',"""    trace['reached']=read(f.with_suffix('.tab'))['reached']
    probes.append(trace)""")
 if f=='live.py':s=s[:s.index("    if name==")]+s[s.index("    field=fr.locator"):]
 if f=='verify.py':
  s=s.replace("     if name+'-'+arm=='show1-astra-control':continue","")
  s=s[:s.index("      if name+")] +s[s.index("      d=json.loads"):]
  s=s[:s.index("       if name+")] +s[s.index("       assert base64.b64decode(image.split(',')[1])==Path(str(n)"):]
  s=s.replace("expected=['AB'[j]]","expected=['AB'[j]+(' · missed' if mode=='tab' and not d['reached'] else '')]").replace('count==688','count==752')
 if f=='replay.html':
  s=s.replace('<option value="shift">','<option value="tab">Tab to chair</option><option value="shift">').replace('Click on room','Click in room')
 if f=='replay.js':
  s=s.replace("['canvas','list']","['canvas','list','tab']").replace("mode==='list'?","mode==='tab'?'Try to reach the armchair with Tab. Missed means no matching focus target in 32 steps.':mode==='list'?")
  s=s.replace('tr.insertCell().textContent=labels[i];',"tr.insertCell().textContent=labels[i]+(mode==='tab'&&!rec.trace[Number(i===sides[index])].reached?' · missed':'');")
 Path(f).write_text(s,encoding='utf8')
