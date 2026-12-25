from pathlib import Path
extra={'Keyboard':dict(zip(['arrow.picked','arrow.once','arrow.held','arrow.undo','arrow.redo'],['Click blue','Right arrow','Repeat ×5 total','Undo','Redo'])),'Angled view':dict(zip(['oblique.orbit','oblique.away','oblique.back','oblique.drop'],['Orbit camera','Drag outward','Return to start','Release'])),'After sending':dict(delivered='Send',emptyUndo='Undo in empty chat',laterRedo='Redo new draft',noteUndo='Undo brief edit')}
opts=''.join(f'<optgroup label="{g}">'+''.join(f'<option value="{k}">{v}</option>' for k,v in items.items())+'</optgroup>' for g,items in extra.items())
keys=[k for items in extra.values() for k in items]
for name in ['compare.py','steps_test.py','live_tab.py','ballot_test.py','audit.py','sandbox.py','visual.html','visual.js','check.py']:
 s=(Path('../research-343')/name).read_text(encoding='utf8').replace('343','347')
 s=s.replace("['turn.top',",repr(keys)[:-1]+", 'turn.top',").replace('<optgroup label="Rotate">',opts+'<optgroup label="Rotate">')
 if name=='check.py':
  s=s.replace("[('turn',['top'", "[('arrow',['picked','once','held','undo','redo']),('oblique',['orbit','away','back','drop']),('turn',['top'").replace(" return out\n", """ h=readv(f,'keys')
 for k in ['delivered','emptyUndo','laterRedo','noteUndo']:
  v=h[k]
  out[k]='Brief '+('original' if v['note']==h['initial'] else 'edited')+'. Draft '+('empty' if not v['draft'] else 'present')+'. Copies in chat '+str(v['count'])+'.'
 return out
""")
 if name=='audit.py':
  s=s.replace("==256","==464").replace(" if r['runs']:", """ for kind in ['keys','browser']:
  history=readv(f,kind)
  for item in ['retired','nextDraft','briefSafe','undoBrief','all']:r[kind+item]=history[item]
 if r['runs']:
  key=readv(f,'arrow')
  r.update(step=key['step'],arrows=key['step']>0 and key['neighbors'],grouped=key['grouped'],typing=key['typing'])
  o=readv(f,'oblique')
  r.update(orbit=o['pass'],outward=o['movement'],back=o['returnError'])""").replace("'runs','sweep'","'arrows','grouped','typing','orbit','keysall','browserall','runs','sweep'")
 if name=='sandbox.py':s=s.replace("    t=loc(z,n,k)", "    if k=='note' and 'edit' in cfg[n] and (not loc(z,n,k).is_visible() or loc(z,n,k).evaluate('e=>e.readOnly')):act(z,n,'edit')\n    t=loc(z,n,k)")
 s=s.replace("   act(z,n,'send')","   if 'send' in cfg[n]:act(z,n,'send')\n   else:"+("q" if name=='live_tab.py' else "p")+".keyboard.press('Enter')")
 Path(name).write_text(s,encoding='utf8')

