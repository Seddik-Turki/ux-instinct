from pathlib import Path
def change(k,*pairs):
 p=Path(k)
 s=p.read_text(encoding='utf8')
 for a,b in pairs:
  assert a in s
  s=s.replace(a,b,1)
 p.write_text(s,encoding='utf8')
steps={'Tab during drag':dict(zip(['interrupt.'+x for x in ['first','undone','drag','tab','late','redo','reload']],['Commit turn','Undo turn','Drag again','Tab away','Late release','Refocus and redo','Reload'])),'Two tabs':dict(linked='Open second tab',remoteSent='Send if restored',origin='Return to first tab',originUndo='Undo in first tab',returned='Reopen both closed')}
options=''.join(f'<optgroup label="{k}">'+''.join(f'<option value="{x}">{y}</option>' for x,y in v.items())+'</optgroup>' for k,v in steps.items())
keys=[k for v in steps.values() for k in v]
for k in ['compare.py','steps_test.py']:
 change(k,("['arrow.picked',",repr(keys)[:-1]+", 'arrow.picked',"))
change('check.py',("[('arrow',['picked'","[('interrupt',['first','undone','drag','tab','late','redo','reload']),('arrow',['picked'"),(" return out\n",""" pair=readv(f,'remote')
 for k in ['linked','remoteSent','origin','originUndo','returned']:
  v=pair[k]
  out[k]=('Draft present. ' if v['chat'] else 'Draft empty. ')+'Copies in chat '+str(v['copies'])+'.'+(' No shared draft, so Send was skipped.' if k!='linked' and not pair['shared'] else '')
 return out
"""))
change('audit.py',("==464","==656"),(" if r['runs']:", """ remote=readv(f,'remote')
 r.update(uniqueIDs=not any(remote['duplicates']),shared=remote['shared'],remoteSent=remote['sent'],sync=remote['sync'],remoteUndo=remote['safe'],remoteReopen=remote['reopen'])
 if r['runs']:
  focus=readv(f,'interrupt')
  r.update(tabLeft=focus['left'],tabMoved=focus['moved'],tabCancel=focus['cancel'],tabRedo=focus['redoOK'],tabPersist=focus['persist'])"""),("['arrows','grouped'", "['tabCancel','tabRedo','remoteReopen','uniqueIDs','arrows','grouped'"))
change('visual.html',('<optgroup label="Keyboard">',options+'<optgroup label="Keyboard">'),('<button id="pixels"', '<button id="earlier" aria-label="Previous step">↑</button><button id="later" aria-label="Next step">↓</button><button id="pixels"'),('Use ← and → to switch sides.', '← → switch sides. ↑ ↓ step through the replay.'),('</style>', '#lookWidth{max-width:100%;min-width:0}#still{min-height:80px}</style>'))
change('visual.js',(" const img=", """ $('earlier').disabled=$('lookWidth').selectedIndex===0;
 $('later').disabled=$('lookWidth').selectedIndex===$('lookWidth').options.length-1;
 const img="""),("$('look').addEventListener('keydown'", """function moveStep(distance){
 const sel=$('lookWidth'),idx=sel.selectedIndex+distance;
 if(idx<0||idx>=sel.options.length)return;
 sel.selectedIndex=idx;sel.onchange();
 if(document.activeElement===document.body)$('look'+labels[lookSide]).focus({preventScroll:true})
}
$('earlier').onclick=()=>moveStep(-1);
$('later').onclick=()=>moveStep(1);
$('look').addEventListener('keydown'"""),(" if(['ArrowLeft'", """ if(['ArrowUp','ArrowDown'].includes(e.key)&&!e.target.closest('#still')){
  e.stopPropagation();e.preventDefault();moveStep(e.key==='ArrowUp'?-1:1);return
 }
 if(['ArrowLeft'"""))
change('steps_test.py',("   for w in ['interrupt.first'", """   p.select_option('#lookWidth','interrupt.first')
   p.focus('#lookA')
   p.keyboard.press('ArrowDown')
   assert p.locator('#lookWidth').input_value()=='interrupt.undone'
   p.keyboard.press('ArrowUp')
   assert p.locator('#earlier').is_disabled()
   p.click('#later')
   assert p.locator('#lookWidth').input_value()=='interrupt.undone'
   p.click('#earlier')
   assert p.locator('#lookWidth').input_value()=='interrupt.first'
   assert p.locator('#look').evaluate('e=>e.scrollWidth<=e.clientWidth+1')
   for w in ['interrupt.first'"""))

