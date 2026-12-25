from pathlib import Path
s=Path('live.py').read_text()
a=s.index(' label=name_button(panel)')
b=s.index(' return result',a)
s=s[:a]+""" p.click('[data-arm="blur"]')
 c.scroll_into_view_if_needed()
 p.wait_for_timeout(320)
 pt=c.evaluate(find)[0]
 assert pt
 # Coordinates from the child viewport must be translated to the parent.
 rect=fr.bounding_box()
 offset=fr.evaluate('e=>[e.clientLeft,e.clientTop]')
 x,y=rect['x']+offset[0]+pt[0],rect['y']+offset[1]+pt[1]
 before=coordinates(panel)
 move(p,x,y,-15,6)
 held=coordinates(panel)
 p.mouse.move(x-40,y+20,steps=7)
 p.wait_for_timeout(500)
 status=p.locator('#panels>section output').nth(j).text_content()
 p.mouse.move(x-60,y+30,steps=5)
 p.mouse.up()
 last=coordinates(panel)
 result=dict(app=name,width=w,status=status,before=before,held=held,last=last,right=isolated(before,held),undo=before==last)
"""+s[b:]
s=s.replace("Path('live'","Path('focusLive'").replace("for w in [1280,390]:","for w in [1280]:").replace("else:p.click('#both')","else:p.click('#solo'+side)")
exec(s)
