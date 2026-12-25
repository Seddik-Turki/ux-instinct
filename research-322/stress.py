from repair import *
rows=[]
with sync_playwright() as pw:
 b=pw.chromium.launch(channel='msedge')
 for w in [390,1280]:
  for mode in ['keys','browser']:
   with application(b,updated,w) as (tab,errors):
    a=start(tab,name)
    write(a,field(a,name,'chat'),'Lime 618 ')
    a.wait_for_timeout(600)
    p=start(tab,name)
    assert value(field(p,name,'chat'))=='Lime 618 '
    act(p,name,'send')
    a.wait_for_timeout(950)
    a.bring_to_front()
    t=field(a,name,'chat')
    assert t.evaluate('e=>document.activeElement===e')
    values=[value(t)]
    a.keyboard.insert_text('Cotton 891')
    a.wait_for_timeout(830)
    values.append(value(t))
    c=a.context.new_cdp_session(a)
    for op in ['Undo','Undo','Redo','Redo']:
     if mode=='keys':a.keyboard.press('Control+z' if op=='Undo' else 'Control+Shift+z')
     else:
      c.send('Input.dispatchKeyEvent',dict(type='rawKeyDown',commands=[op]))
      c.send('Input.dispatchKeyEvent',dict(type='keyUp'))
     a.wait_for_timeout(630)
     values.append(value(field(a,name,'chat')))
    a.close()
    p.close()
    z=start(tab,name)
    values.append(value(field(z,name,'chat')))
    count=loc(z,name,'log').inner_text().count('Lime 618')
    ok=values==['','Cotton 891','','','Cotton 891','Cotton 891','Cotton 891'] and count==1 and not errors
    rows.append(dict(w=w,mode=mode,values=values,count=count,ok=ok,errors=errors))
    print(rows[-1],flush=True)
    Path('stress.json').write_text(json.dumps(rows))
 b.close()
