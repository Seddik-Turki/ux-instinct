from pathlib import Path
s=Path('heights.py').read_text()
a=s.index(' button.evaluate("e=>{window.received')
b=s.index(" if not r['clicked']",a)
s=s[:a]+""" received=[]
 p.on('console',lambda msg:received.append(msg.text) if msg.text=='verified-event-230759 true' else None)
 button.evaluate("e=>e.addEventListener('click',v=>console.log('verified-event-230759',v.isTrusted),{once:true,capture:true})")
 p.mouse.click(x,y)
 p.wait_for_timeout(560)
 r['clicked']=bool(received)
 r['retainedProbe']=button.evaluate('e=>e.ownerDocument.defaultView.received===true')
"""+s[b:]
s=s.replace(" button.evaluate(\"e=>e.addEventListener", """ button.evaluate("e=>{window.received=false;e.addEventListener('click',v=>window.received=v.isTrusted,{once:true})}")
 button.evaluate("e=>e.addEventListener""")
s=s.replace("'.heights'","'.verified'").replace("'.center'","'.rechecked'")
exec(s)
