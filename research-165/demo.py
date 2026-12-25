from pathlib import Path
import html,json,re
def demo(layout,reset,title):
 css="""<style>*{box-sizing:border-box}body{margin:0;font:15px system-ui;color:#182d34;background:#f8f6ef}main{max-width:580px;margin:auto;padding:24px 16px}h2{font:32px Georgia;margin:8px 0 22px}small{font-weight:700;letter-spacing:.13em;color:#206457}label{display:block;font-weight:600;margin:12px 0 7px}input,textarea{display:block;width:100%;padding:10px 12px;font:inherit;color:inherit;border:1px solid #849a96;border-radius:8px;background:white}textarea{height:82px;resize:none}iframe{display:block;border:0;width:100%}button{float:right;background:#155948;color:white;font:inherit;padding:8px 18px;border-radius:22px;border:0}output{display:block;overflow-wrap:anywhere;padding:7px 0;color:#195547}.action{margin-top:12px}:focus-visible{outline:2px solid #be661b;outline-offset:-3px}</style>"""
 def part(k):
  chat=k=='chat'
  text='<label for="'+k+'">'+('Team chat' if chat else 'Wall label')+'</label><textarea id="'+k+'" placeholder="'+('Type a message' if chat else 'Write a short description')+'"></textarea>'
  if chat:
   change="t.value=''" if reset=='clear' else "const n=t.cloneNode(false);n.value='';t.replaceWith(n);t=n"
   text+='''<div class="action"><button id="send">Send</button><output></output></div><script>
    let t=document.querySelector('#chat');
    document.querySelector('button').onclick=()=>{
     if(!t.value.trim())return;
     document.querySelector('output').textContent='Sent · '+t.value;
     ACTION;
     t.focus()
    }
   </script>'''.replace('ACTION',change)
  if layout=='both' or (layout=='chat' and chat):
   return '<iframe title="'+k+'" height="'+('240' if chat else '130')+'" srcdoc="'+html.escape(css+text,quote=True)+'"></iframe>'
  return '<div style="height:'+('240' if chat else '130')+'px;display:flow-root">'+text+'</div>'
 return '<!doctype html>'+css+'<main><small>EXHIBIT 01</small><h2>Paper Orbit</h2>'+('<label for="title">Title</label><input id="title" placeholder="Add a title">' if title else '')+part('label')+part('chat')+'</main>'
rows=[]
for i,(label,a,b,title,task,method) in enumerate([
 ('Send and redo',('both','clear'),('both','replace'),False,'Type Violet in chat and send it. Type Ochre. Undo until the field is empty. Undo once more and redo once. Did the new word return?','Fresh input'),
 ('Two fields',('none','replace'),('chat','replace'),False,'Type Label in the wall label. Type Violet in chat, send it and type Ochre. Undo twice in chat. What happened to the wall label?','Chat isolated'),
 ('Three fields',('chat','replace'),('both','replace'),True,'Type Orbit in Title, Label in Wall label, and Ochre in chat. Click Wall label, undo twice, then redo. Did Title stay intact?','Both isolated')]):
 rows.append(dict(id='history'+str(i)+'-demo-control-nudge',model=method,label=label,task=task,apps=[demo(*x,title) for x in [a,b]]))
s=Path('../research-58/review.template.html').read_text(encoding='utf8')
s=s.replace('58-v1','165-Review-v1').replace('Round 58','Round 165 · Undo lab').replace('round58.csv','round165.csv').replace('Skill on ','Variant on ').replace('trial,model,skill','trial,model,variant').replace('s.append(button)','button.hidden=true;s.append(button)')
s=re.sub('<small>Both revisions.*?</small>','<small>Hand-built experiments with identical styling. Choose Tie for design if appropriate. Try both sides with Ctrl+Z and Ctrl+Shift+Z or the browser menu. Restart pair clears the fields. No messages leave this page.</small>',s)
s=s.replace('</style>','button[data-reopen]{display:none!important}iframe{height:630px!important}</style>',1)
s=s.replace('__RECORDS__',json.dumps(rows).replace('<',r'\u003c'))
Path('Review.html').write_text(s,encoding='utf8')
