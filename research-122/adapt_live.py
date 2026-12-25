from pathlib import Path
p=Path('live.py')
s=p.read_text()
s=s[:s.index("  if cfg[name].get('start')")]+"""  n,m=fields(frame,name)
  write(p,m,draft)
  if 'edit' in cfg[name]:getloc(frame,'edit',name).click()
  a=n.input_value(timeout=4200)
  write(p,n,marker)
  r['typed']=values(frame,name)==[marker+a,draft]
  p.keyboard.press('Control+z')
  p.wait_for_timeout(340)
  r['methodFirst']=values(frame,name)==[a,draft]
  p.keyboard.press('Control+Shift+z')
  p.wait_for_timeout(360)
  r['redo']=values(frame,name)==[marker+a,draft]
  if 'save' in cfg[name]:getloc(frame,'save',name).click()
  else:n.press('Tab')
  p.wait_for_timeout(1250)
  r['kept']=m.input_value()==draft
  m.evaluate("e=>e.dataset.testold='yes'")
  p.click('[data-reopen="'+('AB'[j])+'"]')
  p.wait_for_timeout(1040)
  r['fresh']=m.get_attribute('data-testold') is None
  r['draft']=m.input_value()==draft
  if 'edit' in cfg[name]:getloc(frame,'edit',name).click()
  r['method']=marker.strip() in n.input_value(timeout=3000)
"""+s[s.index(' except Exception as e:'):]
p.write_text(s)
p=Path('check_sequence.py')
s=p.read_text().replace("['native','history']","['recipe','queue']").replace('range(5)','range(4)').replace("mode=='native'","mode=='recipe'").replace('==160','==128')
s=s[:s.index("       f=out/")]+"""       from samples import samples
       expected=samples(out/(name+'.html'))[mode][t]
       assert rows[j]==['AB'[j],*[v or 'Empty' for v in expected]],(page,i,mode,t,j,rows[j])
"""+s[s.index("       checks.append"):]
p.write_text(s)

