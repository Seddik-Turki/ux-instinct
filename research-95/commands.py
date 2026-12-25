from depth import *
def issue(p,key):
 c=p.context.new_cdp_session(p)
 c.send('Input.dispatchKeyEvent',dict(type='rawKeyDown',commands=[key]))
 c.send('Input.dispatchKeyEvent',dict(type='keyUp'))
 c.detach()
 p.wait_for_timeout(360)
def observe(p):
 p.evaluate("""()=>{window.events95=[];for(let k of ['beforeinput','input','keydown'])document.addEventListener(k,e=>events95.push([k,e.inputType,e.key,e.cancelable,e.isTrusted,e.target===document.activeElement]),true)}""")
def test(tab,r):
 p=t.start(tab)
 a=t.text(p)[0]
 t.prepend(p,'note','Cloud 911 ')
 t.prepend(p,'msg','Mist 327')
 t.note(p).focus()
 observe(p)
 issue(p,'Undo')
 r['undo']=t.text(p)
 r['local']=r['undo']==[a,'Mist 327'] and t.note(p).evaluate('e=>e===document.activeElement')
 t.note(p).focus()
 issue(p,'Redo')
 r['restored']=t.text(p)==['Cloud 911 '+a,'Mist 327']
 r['events']=p.evaluate('events95')
if __name__=='__main__':
 with sync_playwright() as pw:
  b=pw.chromium.launch(channel='msedge')
  p=b.new_page(offline=True)
  p.set_content('<textarea>First</textarea><textarea></textarea>')
  p.locator('textarea').first.focus()
  p.keyboard.insert_text('Prefix ')
  p.locator('textarea').last.focus()
  p.keyboard.insert_text('Other')
  p.locator('textarea').first.focus()
  observe(p)
  issue(p,'Undo')
  native=p.evaluate('[...document.querySelectorAll("textarea")].map(e=>e.value)')
  print('Native',native,p.evaluate('events95'),flush=True)
  assert native==['Prefix First','']
  issue(p,'Redo')
  assert p.locator('textarea').last.input_value()=='Other'
  p.close()
  for n in [93,92,95]:
   base=root.parent/f'research-{n}'
   if not (base/'selectors.json').exists():continue
   for stem,t.cfg in read(base/'selectors.json').items():
    f=base/'outputs'/(stem+'.html')
    matches(f)
    dest=out/(stem+'.commands')
    if dest.exists():continue
    with application(b,f,1280) as (tab,errors):
     r=dict(errors=errors)
     test(tab,r)
     dest.write_text(json.dumps(r))
     print(stem,r['local'],r['restored'],flush=True)
  b.close()
