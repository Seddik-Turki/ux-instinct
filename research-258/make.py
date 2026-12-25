from pathlib import Path
s=Path('../research-251/run.py').read_text()
s=s[:s.index(' a=start()')]+""" a=start()
 t=fields(a,name)[1]
 write(a,t,draft)
 a.wait_for_timeout(940)
 r['initial']=draft_value(a,name)
 b=start()
 r['peer']=draft_value(b,name)
 a.bring_to_front()
 t.click()
 t.press('Control+a')
 t.press('Backspace')
 if chat:a.keyboard.insert_text('Signal 580')
 a.wait_for_timeout(850)
 r['writer']=draft_value(a,name)
 b.bring_to_front()
 b.wait_for_timeout(420)
 r['before']=draft_value(b,name)
 note=edit(b,name)
 old=note.input_value()
 write(b,note,marker)
 r['edited']=note.input_value()==marker+old
 if 'save' in cfg[name] and getloc(b,'save',name).is_visible():interact(b,'save',name)
 b.wait_for_timeout(840)
 a.close()
 b.wait_for_timeout(430)
 b.close()
 c=start()
 r['after']=draft_value(c,name)
 log=getloc(c,'log',name).inner_text()
 r['private']=not any(k in log for k in [draft,'Signal 580'])
 r['notes']=edit(c,name).input_value()==marker+old
 target='Signal 580' if chat else ''
 r['setup']=r['initial']==draft and r['writer']==target and r['edited']
 r['shared']=r['peer']==draft
 r['sync']=r['before']==target
 r['stale']=r['after']==draft
 r['exact']=r['after']==target
 r['both']=r['setup'] and r['private'] and r['notes'] and r['exact']
"""+s[s.index("if __name__"):]
Path('run.py').write_text(s.replace("['chat','idle']","['clear','replace']").replace("mode=='chat'","mode=='replace'").replace("r.get('history')","r.get('shared')"))
