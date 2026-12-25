from pathlib import Path
for name in ['test.py','exercise.py']:
 p=Path(name)
 s=p.read_text(encoding='utf8').replace('pyramid','staircase').replace('ramp','arch').replace('rail','bench')
 p.write_text(s,encoding='utf8')
s=Path('../research-254/shift.py').read_text()
s=s[s.index('from test import'):]
s=s.replace('def exercise(', "lab=root/'shifts'\nlab.mkdir(exist_ok=True)\ndef exercise(")
s=s.replace("pick(p,name,'pyramid')","pick(p,name,'staircase')")
Path("shift.py").write_text(s)
s=Path('../research-254/report.py').read_text().replace("Path('.').glob","Path('shifts').glob")
s=s.replace("rows.append(dict(app=", "rows.append(dict(preserved=int(match and not cancel and math.dist(a['release'][1],b['release'][1])<=.15),app=").replace('results.csv','shifts.csv')
Path('shift_report.py').write_text(s)
for file in ['compare.py','replay.html','replay.js','ballot_test.py','verify.py','live.py']:
 s=Path('../research-253',file).read_text(encoding='utf8').replace('253','257').replace('Switchyard','Footlights').replace('pyramid','staircase').replace('Pyramid','Staircase').replace('Park layout','Set design').replace('Park view','Stage view').replace('park','stage').replace('Ramp','Arch').replace('Rail','Bench')
 s=s.replace("'narrow':drag,'fixed':drag","'shift':drag,'steady':drag,'move':drag,'narrow':drag,'fixed':drag")
 if file=='compare.py':
  s=s.replace("    trace={}","""    trace={}
    def asset(mode,suffix=''):
     directory=lab/'shifts' if mode in ['shift','steady','move'] else out
     return directory/(f.stem+'.'+('narrow' if mode=='move' else mode)+suffix)""")
  s=s.replace("read(out/(f.stem+'.'+key))","read(asset(key))").replace("(out/(f.stem+'.'+mode+k+'.jpg'))","asset(mode,k+'.jpg')").replace('compare dragging at a fixed width with narrowing the window mid-drag.','compare the same drag after a page shift or a resize. Can you tell where the staircase will land?')
 if file=='replay.html':
  s=s.replace('<option value="canvas">','<option value="shift">Page shifts · release</option><option value="steady">Still page · release</option><option value="move">Page shifts · 2px</option><option value="canvas">')
 if file=='replay.js':
  s=s.replace('let step=0;',"""for(const mode of ['shift','steady','move'])cues[mode]=['Start at 1280 pixels wide.','Drag the staircase 45 pixels right and 21 down. Keep holding.',mode==='steady'?'Keep the page still.':'Move the stage down 52 pixels without resizing. Keep the pointer still.',mode==='move'?'Move two more pixels right.':'Keep the pointer still.','Release the button.','Undo with Ctrl+Z.','Redo with Ctrl+Shift+Z.'];
let step=0;""")
 if file=='verify.py':
  s=s.replace("    p.select_option('#method',mode)","""    n='shifts' if mode in ['shift','steady','move'] else 'outputs'
    actual='narrow' if mode=='move' else mode
    p.select_option('#method',mode)""").replace("arm+'.'+mode","arm+'.'+actual").replace('count==352','count==688')
 Path(file).write_text(s,encoding='utf8')
