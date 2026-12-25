from common import *
def preview(f):
 raw=get(f)
 if 'frame.contentDocument' not in raw:return render(raw)
 # Opaque sandbox cannot expose a child document. Keep native controls and scoped CSS.
 assert 'createElement("iframe")' in raw
 code=raw.replace('iframe','preview-field')
 shim="""<script>
 customElements.define('preview-field',class extends HTMLElement{
 constructor(){
 super()
 const root=this.attachShadow({mode:'open'})
 const body=document.createElement('div')
 body.style.cssText='width:100%;height:100%;margin:0'
 root.append(body)
 this.contentDocument={
 body,documentElement:body,head:root,
 get activeElement(){return root.activeElement},
 createElement:t=>document.createElement(t),
 querySelector:s=>root.querySelector(s),
 execCommand:(...args)=>document.execCommand(...args),
 open(){},close(){},write(s){
 const d=new DOMParser().parseFromString(s,'text/html')
 for(const style of d.querySelectorAll('style'))root.append(style)
 body.replaceChildren(...d.body.childNodes)
 }}
 }
 })
 </script>"""
 return render(code).replace('</head>',shim+'</head>',1)
