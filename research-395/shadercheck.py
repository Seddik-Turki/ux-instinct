"""Compile static shader literals in an offline blank browser. Do not execute app scripts."""
from preflight import *
from playwright.sync_api import sync_playwright
def literals(f):
 parser=Collector()
 parser.feed(f.read_text(encoding='utf-8-sig'));parser.close()
 for code in parser.code:
  for m in re.finditer(r'\x60([^\x60]*)\x60',code['source']):
   v=m.group(1)
   if not re.search(r'\bvoid\s+main\s*\(',v):continue
   if any(z in v for z in ['\x24{','\\','<script','<html']):continue
   if 'gl_Position' in v:kind='VERTEX_SHADER'
   elif 'gl_FragColor' in v or re.search(r'\bout\s+(?:\w+\s+)?vec4\s+\w+',v):kind='FRAGMENT_SHADER'
   else:continue
   yield dict(kind=kind,source=v,line=code['line']+code['source'].count('\n',0,m.start()))
def compile_app(p,f):
 results=[]
 for item in literals(f):
  result=p.evaluate("""({kind,source})=>{
   const gl=source.includes('#version 300 es')?window.gl2:window.gl1
   if(!gl||gl.isContextLost())return {status:'unavailable'}
   const s=gl.createShader(gl[kind]);gl.shaderSource(s,source);gl.compileShader(s)
   const ok=gl.getShaderParameter(s,gl.COMPILE_STATUS), log=gl.getShaderInfoLog(s)
   gl.deleteShader(s)
   return {status:ok?'compiled':'error',log}
  }""",item)
  results.append(dict(kind=item['kind'],line=item['line'],**result))
 return results
if __name__=='__main__':
 with sync_playwright() as pw:
  b=pw.chromium.launch(channel='msedge')
  p=b.new_page(offline=True,service_workers='block')
  p.evaluate("""()=>{window.gl1=document.createElement('canvas').getContext('webgl');window.gl2=document.createElement('canvas').getContext('webgl2')}""")
  for name in sys.argv[1:]:
   print(json.dumps(dict(file=Path(name).name,checks=compile_app(p,Path(name)))))
  b.close()
