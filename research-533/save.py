from motion import *
slots=[[7,13,26],[12,18,29],[12,20,30],[14,22,27],[7,12,22],[10,16,23],[11,14,18],[7,13,22]]
def test(b,i,f):
 with application(b,f,1280) as (tab,errors):
  p=tab();p.wait_for_timeout(800);p.set_default_timeout(3200)
  d={'sha':sha(f.read_bytes()),'errors':errors,'initial':pose(p)}
  def snap(tag):
   p.wait_for_timeout(420)
   return Image.open(BytesIO(p.screenshot(path=f'{i}-{tag}.png'))).convert('RGB').crop((250,330,650,580))
  def changed(a,b):return sum(1 for rgb in ImageChops.difference(a,b).getdata() if max(rgb)>20)
  ids=p.evaluate_handle("()=>[...document.querySelectorAll('button,select,input,[role=button],canvas')].filter(e=>e.offsetWidth)")
  original=snap('initial')
  for j,name in enumerate(['pattern','wood','save']):
   e=ids.get_property(str(slots[i][j])).as_element()
   if i==6 and j<2:e.evaluate("e=>e.labels[0].click()")
   else:e.click()
   if j<2:
    im=snap(name)
    d[name]=changed(original,im);original=im
    d[name+'Text']=e.evaluate("e=>e.innerText||e.value||e.title")
  p.wait_for_timeout(450)
  d['after']=[(a[0],a[1]) for a in controls(p) if a[1] and re.search('save|collection|load|edit|open|delete|restore|apply|name',a[1],re.I)]
  d['storage']=p.evaluate("Object.keys(localStorage).map(k=>[k,localStorage.getItem(k).length])")
  snap('saved')
  Path(f'{i}-save.json').write_text(json.dumps(d));print(i,d['pattern'],d['wood'],d['after'][:4],flush=True)
if __name__=='__main__':
 with browser() as b:
  for i,f in enumerate(files):
   if Path(f'{i}-save.json').exists():continue
   try:test(b,i,f)
   except Exception as e:print(i,type(e).__name__,str(e)[:120],flush=True)

