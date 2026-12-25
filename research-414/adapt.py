from pathlib import Path
s=Path('../research-412/probe.py').read_text(encoding='utf8')
s=s.replace("def runone(b,n,m):", """grips=read(root/'grips.json')
def angles(p,n):
 return [float(locate(p,n,k).evaluate("e=>('value' in e ? e.value : (e.getAttribute('aria-valuenow')||e.innerText)).replace('−','-').match(/-?[0-9]+(?:[.][0-9]+)?/)[0]")) for k in ('left','right')]
def gesture(p,spec,release=True):
 x,y,dx,dy=spec
 p.mouse.move(x,y);p.mouse.down();p.mouse.move(x+dx,y+dy,steps=12)
 if release:p.mouse.up()
def ready(p):
 p.evaluate('window.scrollTo(0,0)');p.wait_for_timeout(350)
def runone(b,n,m):""").replace('a.update(values=readall(p,n),','a.update(angles=angles(p,n),values=readall(p,n),')
s=s.replace("    edit(83);", """    ready(p);gesture(p,grips[n]['left']);p.wait_for_timeout(450)
    edit(83);""")
s=s.replace("   if m=='cross':","""   if m=='cross':""")
Path('probe.py').write_text(s,encoding='utf8')
