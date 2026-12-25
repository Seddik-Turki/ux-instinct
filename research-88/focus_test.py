from check import *
prev=root.parent/'research-87'
with sync_playwright() as pw:
 b=pw.chromium.launch(channel='msedge')
 for base in [prev,root]:
  for stem,pts in read(base/'points.json').items():
   f=base/'outputs'/(stem+'.html')
   dest=out/(stem+'.typing')
   if dest.exists():continue
   matches(f)
   with application(b,f,1280) as (tab,errors):
    p=tab()
    p.wait_for_timeout(450)
    x,y=pts[:2]
    a=vals(p,f)
    p.mouse.move(x,y)
    p.mouse.down()
    p.mouse.move(x,y-29,steps=8)
    p.mouse.up()
    v=vals(p,f)
    assert v!=a,(stem,a,v)
    p.evaluate("""()=>{const e=document.createElement('textarea'); e.id='test-typing';e.style='position:fixed;left:0;top:0;z-index:99999';document.body.append(e);e.focus()}""")
    editor=p.locator('#test-typing')
    p.keyboard.type('Blue')
    assert editor.input_value()=='Blue'
    p.keyboard.press('Control+z')
    t=editor.input_value()
    u=vals(p,f)
    p.keyboard.press('Control+Shift+z')
    r=editor.input_value()
    w=vals(p,f)
    data=dict(arm=stem.split('-')[-1],app=stem,afterUndo=t,afterRedo=r,undidObject=u!=v,redidObject=w!=u,typingSafe=(t=='' and r=='Blue' and u==v and w==v))
    print(stem,data['typingSafe'],flush=True)
    dest.write_text(json.dumps(data))
 b.close()
with open('typing.csv','w',newline='') as fp:
 rows=[read(f) for f in sorted(out.glob('*.typing'))]
 writer=csv.DictWriter(fp,fieldnames=rows[0])
 writer.writeheader()
 writer.writerows(rows)

