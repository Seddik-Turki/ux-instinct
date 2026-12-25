from viewer import *
def run(tab,r):
 p=tab()
 try:fullscreen(p,r)
 except Exception as e:r['fullscreen_note']=str(e)[:115]
 p.close()
 p=tab()
 c=p.locator('canvas').first
 slider=p.locator('input[type=range]').first
 def select(name,eye=False):
  return p.locator('#rows button').filter(has_text=re.compile(name,re.I)).first if not eye else p.get_by_role('button',name=re.compile('(Hide|Show|Reveal) .*'+name,re.I)).first
 def current(name):
  return name.lower() in p.locator('#name').inner_text().lower()
 def view():
  p.wait_for_timeout(220)
  return c.evaluate('e=>e.toDataURL()')
 def goto(key):
  slider.press(key)
  p.wait_for_timeout(570)
 def target(kind='red'):
  c.scroll_into_view_if_needed()
  p.wait_for_timeout(130)
  return sample(c,kind)
 start=view()
 goto('End')
 r['exploded']=start!=view() and slider.input_value()==slider.get_attribute('max')
 select('dial').click()
 select('hammer',True).click()
 p.wait_for_timeout(320)
 c.evaluate("e=>{e.__hiddenMask=e.getContext('2d').getImageData(0,0,e.width,e.height).data}")
 select('hammer',True).click()
 p.wait_for_timeout(320)
 pt=target()
 if pt:
  r['area']=pt['area']
  r['mask']=pt['mask']
  hits=[]
  for dx,dy in [(0,0),(-6,0),(6,0),(0,-6),(0,6),(-10,0),(10,0),(0,-10),(0,10)]:
   select('dial').click()
   c.scroll_into_view_if_needed()
   p.touchscreen.tap(pt['x']+dx,pt['y']+dy)
   p.wait_for_timeout(130)
   hits.append(current('hammer'))
  r['hits']=hits
  r['picked_hammer']=hits[0]
  r['on_red']=all(hit for hit,mask in zip(hits,pt['mask']) if mask)
 select('hammer').press('Enter')
 p.wait_for_timeout(240)
 r['tree_hammer']=current('hammer')
 r['tree_focus']=select('hammer').evaluate('e=>e===document.activeElement')
 c.scroll_into_view_if_needed()
 box=c.bounding_box()
 x,y=box['x']+.54*box['width'],box['y']+.52*box['height']
 before=view()
 p.mouse.move(x,y)
 p.mouse.down()
 p.mouse.move(x+42,y+9,steps=6)
 p.mouse.up()
 p.wait_for_timeout(500)
 rotated=view()
 r['orbit']=before!=rotated
 r['selection_after_orbit']=current('hammer')
 c.evaluate('e=>delete e.__hiddenMask')
 red=target()
 select('hammer',True).click()
 remaining=target()
 r['red_before_hide']=red['area'] if red else 0
 r['red_after_hide']=remaining['area'] if remaining else 0
 def label():return select('hammer',True).get_attribute('aria-label').lower().startswith(('show','reveal'))
 r['hidden']=label() and r['red_after_hide']<r['red_before_hide']*.5 if red else None
 goto('Home')
 r['stays_hidden']=label()
 r['assembled']=slider.input_value() in [slider.get_attribute('min'),'0']
 select('hammer',True).click()
 select('dial').click()
 p.set_viewport_size(dict(width=920 if p.viewport_size['width']<600 else 520,height=840))
 goto('End')
 pt=target('teal')
 if pt:
  p.touchscreen.tap(pt['x'],pt['y'])
  p.wait_for_timeout(250)
  r['spring_after_resize']=current('spring')
if __name__=='__main__':run_suite('escapement',run)
