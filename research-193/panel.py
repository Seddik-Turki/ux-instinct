def nested(raw):
 if 'parent.recordDraft(window,scope,rev,value)' not in raw:return raw
 # Keep both editors in isolated shadow roots in the sandbox. No outer-window access.
 start=raw.index('<template id="editor">')
 a=raw.index('<script>',start)
 b=raw.index('</script>',a)
 body=raw[a+8:b].split("addEventListener('pagehide',save)")[0]
 body=body.replace('document.body.dataset.scope','s').replace('document.body.className','editorBody.className').replace("document.querySelector(","shadow.querySelector(").replace('document.activeElement','shadow.activeElement')
 intro=raw[start:a].replace('html,body{','.editor-body{').replace('body.chat','.editor-body.chat').replace('</style>','</style><div class="editor-body">')
 raw=raw[:start]+intro+'</div>'+raw[b+9:]
 raw=raw.replace("const f=document.createElement('iframe')","const f=document.createElement('div');f.className='isolated-editor'").replace('#chat iframe','#chat .isolated-editor').replace('#essay iframe','#essay .isolated-editor')
 raw=raw.replace("  f.srcdoc="+raw.split("  f.srcdoc=",1)[1].split('\n')[0],"  f.contentWindow={}")
 mount="""  const shadow=f.attachShadow({mode:'open'})
  shadow.append($('editor').content.cloneNode(true))
  const editorBody=shadow.querySelector('.editor-body')
  editorBody.dataset.scope=s
  editorBody.style.boxSizing='border-box'
  f.style.width='100%'
  f.style.height=type==='chat'?'62px':'330px'
  ;(function(window,parent){
"""+body+"""
  window.postMessage=()=>queueMicrotask(()=>{if(f.isConnected)refresh()})
  bind()
  refresh()
  })(f.contentWindow,window)
"""
 return raw.replace('  menu.onchange=()=>f.contentWindow.pick(menu.value)',mount+'  menu.onchange=()=>f.contentWindow.pick(menu.value)')
