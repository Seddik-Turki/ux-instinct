from pathlib import Path
src=Path('../research-414')
for name in 'adapter arrows allFull audit ballot_test calibrate common compare frames gallery_build identify inventory live_tab motion natural overlap preview probe responsive restart score smoke special steps survey adjust live_edit extra_audit'.split():
 p=Path(name+'.py')
 s=((Path('../research-416') if name in ['probe','arrows','extra_audit'] else src)/p).read_text(encoding='utf8').replace('414','419')
 if name in ['gallery_build','compare']:
  for a,b in [('Triptych','Lantern'),('Folding case','Stained glass'),('fold419','lamp419'),('Ember','Tidepool'),('Cove again','Afterglow again'),("'Cove'","'Afterglow'"),('Cover ','Label '),('Packing ','Script '),('cover copy','wall label'),('covers','screens'),('cover','screen'),('rescreen','recover'),('Switch products','Switch installations'),('orbit the case','orbit the stage'),('Left screen','First screen'),('Right screen','Second screen'),('Move left screen','Move first screen')]:s=s.replace(a,b)
 if name=='gallery_build':
  s=s.replace("allm['arrows']=strokes","""allm['essay']=modes['undo']
sections.append(('Undo from guide script',['Changed pose and texts','Restored writing','Undo in script','Redo']))
allm['boundary']=['restored','typed','undoTyping','undoEdition','redoEdition','redoTyping']
sections.append(('Type after restoring',['Restored writing','New edit','Undo typing','Undo restore','Redo restore','Redo typing']))
allm['arrows']=strokes""").replace("return ' + '.join", "return ('New edit + ' if 'Glass 37.' in t else '')+(' + '.join").replace("t)) or 'original'","t)) or 'original')")
 if name=='probe':
  s=s.replace("    if m=='button':","""    if m=='boundary':
     insert(p,n,'label','Glass 37. ');snap('typed')
     for stage in ('undoTyping','undoEdition','redoEdition','redoTyping'):
      p.keyboard.press('Control+z' if stage.startswith('undo') else 'Control+Shift+z');snap(stage)
    elif m=='button':""")
 if name=='audit':
  s=s.replace("*modes,*groups,'restart','arrows'","*modes,*groups,'restart','arrows','essay','boundary'")
 p.write_text(s,encoding='utf8')
for p in [*src.glob('*.js'),src/'allowed.json',src/'failures.json']:
 Path(p.name).write_bytes(p.read_bytes())
for name in ('grips','selectors'):
 p=Path(name+'.json')
 if not p.exists():p.write_text('{}')

