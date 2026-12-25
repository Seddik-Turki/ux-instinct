from pathlib import Path
p=Path('check.py')
s=p.read_text()
s=s[:s.index("  r['undo']")]+"""  r['afterUndo']=key('Control+z')
  r['undo']=r['afterUndo']==a
  if r['undo']:r['redo']=key('Control+Shift+z')==b
  p.close()
  p=tab()
  p.wait_for_timeout(510)
  grab(-29)
  p.mouse.up()
  assert h()==b
  def action(label):
   btn=p.get_by_role('button',name=re.compile(label,re.I)).first
   if btn.count() and btn.is_visible() and btn.is_enabled():
    btn.click()
    return h()
  u=action('undo')
  if u is not None:
   r['buttonUndo']=u==a
   if u==a:r['buttonRedo']=action('redo')==b
  p.close()
  p=tab()
  p.wait_for_timeout(510)
  if r['undo'] or r.get('buttonUndo'):
   grab(-29)
   p.mouse.up()
   if r['undo']:key('Control+z')
   else:action('undo')
  assert h()==a
  grab(32)
  r['preview']=h()
  key('Escape')
  p.mouse.move(x,y+48)
  p.mouse.up()
  r['escaped']=h()
  r['escape']=isolated(r['preview']) and r['escaped']==a
  if r['escape'] and (r.get('redo') or r.get('buttonRedo')):
   r['branch']=(key('Control+Shift+z') if r.get('redo') else action('redo'))==b
"""+s[s.index("  p.close()"):]
s=s.replace(" touch('Cancel')",""" p.mouse.move(xx,yy)
 p.mouse.down()
 p.mouse.move(xx,yy+25,steps=4)
 p.mouse.up()
 r['foreignRelease']=h()
 if r['touch']:r['releaseSafe']=r['foreignRelease'] in [first,a]
 touch('Cancel')""")
s=s.replace("'.test'","'.result'")
p.write_text(s)
