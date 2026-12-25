from scan import *
many='\n'.join('Line %02d'%i for i in range(1,21))
def probe(b,i,f):
 with start(b,f) as (tab,errors):
  p=tab();p.set_default_timeout(5000);p.wait_for_timeout(600)
  typein(p,many)
  def snap():
   p.wait_for_timeout(500)
   return field(p).evaluate("""(e,v)=>({same:e.value===v,focus:e===document.activeElement,sel:[e.selectionStart,e.selectionEnd],top:e.scrollTop,max:e.scrollHeight-e.clientHeight})""",many)
  d={'source':sha(f.read_bytes()),'initial':snap(),'errors':errors}
  t=field(p)
  t.evaluate("e=>e.scrollTop=0")
  d['manual']=snap()
  p.set_viewport_size(dict(width=680,height=360));d['landscape']=snap()
  p.set_viewport_size(dict(width=390,height=844));d['portrait']=snap()
  p.keyboard.press('Control+Home')
  p.keyboard.press('ArrowDown')
  p.keyboard.press('Home')
  for _ in range(4):p.keyboard.press('Shift+ArrowRight')
  d['selection']=snap()
  p.set_viewport_size(dict(width=680,height=360));d['again']=snap()
  p.keyboard.insert_text('Edit')
  p.wait_for_timeout(450)
  d['edited']=value(p)==many.replace('Line 02','Edit 02')
  Path(f'edit-{i}.json').write_text(json.dumps(d))
  print(i,d['manual']['top'],d['landscape']['top'],d['portrait']['top'],d['selection']['sel'],d['again']['sel'],d['edited'],flush=True)
with browser() as b:
 for i,f in enumerate(files):
  try:probe(b,i,f)
  except Exception as e:print(i,str(e)[:100],flush=True)
