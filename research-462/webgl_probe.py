from check import *
n='show2-sol-control';f=out/(n+'.html')
with browser() as b:
 with application(b,f,1280) as (tab,errors):
  p=tab();p.on('console',lambda m:print(m.type,m.text[:210]))
  p.on('pageerror',lambda e:print(str(e)[:100]))
  p.on('websocket',lambda e:print('unavailable'))
  p.add_init_script("""(()=>{for(const proto of [WebGLRenderingContext.prototype,WebGL2RenderingContext.prototype]){
  const fn=proto.compileShader;proto.compileShader=function(shader){fn.call(this,shader);if(!this.getShaderParameter(shader,this.COMPILE_STATUS))console.warn(this.getShaderInfoLog(shader))};
  const link=proto.linkProgram;proto.linkProgram=function(program){link.call(this,program);if(!this.getProgramParameter(program,this.LINK_STATUS))console.warn(this.getProgramInfoLog(program))}}})();""")
  p.reload();p.wait_for_timeout(1500)
  print('Error label',p.locator('#view-error').is_visible(),errors,p.evaluate('!!document.createElement("canvas").getContext("webgl")'))
  p.screenshot(path='gl.jpg')
  p.wait_for_timeout(110)
