from common import *
import subprocess
pattern=r"""<iframe(?:\s+(?:(?:id|title|class|aria-label)=["'][\w .,·…’:/—-]{1,112}["']|sandbox="allow-scripts"))+\s*></iframe>"""
def allow(s):
 p=root/'allowed.json'
 allowed=read(p)
 for m in re.findall(pattern,s):
  if s.count(m)==1 and m not in allowed:allowed.append(m)
 for v in ['const location = gl.getAttribLocation(program, name);','const location = { pointer: event.pointerId, x: event.clientX, y: event.clientY };']:
  if s.count(v)==1 and v not in allowed:allowed.append(v)
 p.write_text(json.dumps(allowed,indent=2),encoding='utf8')
def inventory(b,f):
 n=f.stem;dest=f.with_suffix('.inventory')
 with application(b,f,1280) as (tab,errors):
  p=tab();p.wait_for_timeout(980)
  details=[]
  for z in p.frames:
   items=z.evaluate("""()=>Array.from(document.querySelectorAll('textarea,input,button,select,[contenteditable],[role=log],[role=button],[role=switch],[role=tab],[tabindex],iframe,canvas,svg[id],form,[aria-live]')).filter(e=>e.getClientRects().length).map(e=>[e.localName,e.id,e.getAttribute('class')||'',e.getAttribute('role')||e.getAttribute('type')||'',e.getAttribute('aria-label')||e.title||e.placeholder||e.innerText?.slice(0,30)||'',Math.round(e.getBoundingClientRect().width)])""")
   if z==p.main_frame:frame='main'
   else:frame=z.frame_element().evaluate('e=>e.outerHTML.split("srcdoc=")[0].slice(0,100)')
   details.append([frame,items])
  dest.write_text(json.dumps(dict(source=matches(f)['output'],frames=details,errors=errors)))
with sync_playwright() as pw:
 b=pw.chromium.launch(channel='msedge')
 for f in sorted(out.glob('*.html')):
  if sys.argv[1:] and f.stem not in sys.argv[1:]:continue
  if not f.with_suffix('.json').exists():continue
  allow(get(f))
  if not f.with_suffix('.inventory').exists():inventory(b,f)
 b.close()

