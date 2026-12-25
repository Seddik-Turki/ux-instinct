from repair import *
s=get(root/'probe.py')
exec(s[s.index("one='Birch"):s.index("with sync_playwright()")].replace("z.screenshot(path=folder/(name+'.'+k+'.jpg'),quality=88,full_page=True)",""))
updated=lab/'updated.html'
rows=[]
with sync_playwright() as pw:
 b=pw.chromium.launch(channel='msedge')
 for k in ['chat','note']:
  with application(b,updated,1280) as (tab,errors):
   d={}
   exercise(tab,name,k,d)
   assert d['setup'] and all(d['stored']) and not errors,(k,d['setup'],d['stored'],errors)
  with application(b,updated,1280) as (tab,errors):
   r={}
   test(tab,name,k,d,r)
   print(k,r['ok'],errors,flush=True)
   rows.append(dict(field=k,setup=d['setup'],both=d['stored'],recovery=r['ok'],errors=errors))
   assert r['ok'] and not errors
 with application(b,updated,1280) as (tab,errors):
  a=start(tab,name)
  t=field(a,name,'note')
  initial=value(t)
  t.focus()
  t.evaluate("e=>e.setSelectionRange(8,14,'backward')")
  other=start(tab,name)
  u=field(other,name,'note')
  write(other,u,'Fern ')
  save(other,name)
  a.wait_for_timeout(1000)
  t=field(a,name,'note')
  state=t.evaluate("e=>[e.value,e.selectionStart,e.selectionEnd,e.selectionDirection]")
  row=dict(value=state[0]=='Fern '+initial,selection=state[1:]==[13,19,'backward'],errors=errors)
  print(row,flush=True)
  rows.append(row)
 b.close()
Path('safety.json').write_text(json.dumps(rows))

