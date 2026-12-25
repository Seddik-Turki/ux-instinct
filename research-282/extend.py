from pathlib import Path
def edit(file,*pairs):
 f=Path(file)
 s=f.read_text(encoding='utf8')
 for a,b in pairs:
  assert a in s
  s=s.replace(a,b)
 f.write_text(s,encoding='utf8')
steps=['start','move3','away','return','reopen']
edit('compare.py',('   results.append(dict(version=',"""   recovered=read(lab/str(n)/(name+'.reopen'))
   assert recovered['source']==d['source'] and recovered['setup'] and not recovered['errors']
   results.append(dict(reopened=recovered['ok'],version="""),('probes.append(dict(hold=',f'probes.append(dict(reopen=[recovered[k] for k in {steps}],hold='))
edit('replay.html',('</select>', '<option value="reopen">Lose focus and reload</option></select>'))
edit('replay.js',('let step=0;',"""cues.reopen=['Select the planet.','Hold Right for four moves.','Leave the scene and release Right in another frame.','Return to the scene.','Reload. Did the last movement survive?'];
let step=0;"""))
edit('verify.py',("fields={'interrupt':","fields={'reopen':"+repr(steps)+",'interrupt':"),("mode=='interrupt' else","mode in ['interrupt','reopen'] else"),("('.json' if mode", "('.reopen' if mode=='reopen' else '.json' if mode"),('count==352','count==432'))

