from pathlib import Path
for file in ['ballot_test.py','verify.py','compare.py','replay.html','replay.js']:
 s=Path('../research-245',file).read_text(encoding='utf8').replace('245','250').replace('Mid-drag resize','Quick arrow turns').replace('Narrow mid-drag','Overlapping keys').replace('Constant width','Separate taps').replace('Enlarged drag trial','Enlarged keyboard trial')
 s=s.replace("'start', 'preview'", "'selected', 'preview'").replace("'undo', 'redo'","'undo', 'base', 'redo'").replace('count==448','count==512')
 if file=='compare.py':
  s=s[:s.index('Try dragging')]+'Select the blue {word} and try Right, Up, Right. Repeat with the next key pressed before releasing the previous one. Does each press move it? Try Undo.'+s[s.index("'\n   rows.append"):]
  s=s.replace('held{n}','turn{n}')
 if file=='replay.js':
  s="""const cues={};
for(const mode of ['narrow','fixed']){
 const overlap=mode==='narrow';
 cues[mode]=['Click the blue piece on the canvas.','Press Right.',overlap?'Hold Right and press Up.':'Release Right and press Up.',overlap?'Release Right, keep Up down and press Right again.':'Release Up and press Right again.','Release all keys.','Undo once.','Undo back to the start, up to three times total.','Redo the same number of times.'];
}
"""+s[s.index('let step='):]
 Path(file).write_text(s,encoding='utf8')
