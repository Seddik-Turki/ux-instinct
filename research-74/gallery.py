from patch import *
inject="""<script>
(()=>{const c=document.querySelector('canvas');let id;
c.addEventListener('pointerdown',e=>id=e.pointerId,true);
window.addEventListener('keydown',e=>{
if(e.repeat||e.ctrlKey||e.metaKey||e.altKey||e.isComposing||id==null||!c.hasPointerCapture(id))return;
switch(e.code){
case 'KeyL': c.releasePointerCapture(id);break;
case 'KeyB': window.dispatchEvent(new Event('blur'));break;
case 'KeyP': c.dispatchEvent(new PointerEvent('pointercancel',{bubbles:true,pointerId:id,pointerType:'mouse',isPrimary:true}));break;
default:return}
e.preventDefault()
},true)})();
</script>"""
def app(path):
 s=get(path)
 assert s.count('</html>')==1
 return render(s.replace('</html>',inject+'</html>'))
task='Use Solo with a mouse and keyboard. Move Ruby right and release. Undo with Ctrl+Z. Drag left, hold the mouse button and press L to release pointer capture. Move a little more, then release. Press Ctrl+Shift+Z. Did the original rightward move return? Reopen to repeat with B for simulated window blur or P for pointer cancellation.'
records=[dict(id='stage-sol',model='gpt-6.1-sol + manual comparison',label='Block · Interrupted drag',apps=[app(files['sol']),app(f)],task=task)]
s=get(root.parent/'research-58/review.template.html')
s=s.replace('58-v1','74-v1').replace('snapshot-58','snapshot-63').replace('storage-58','storage-63').replace('Round 58','Round 74').replace('round58.csv','round74.csv')
s=s.replace('Skill on ','Rollback on ').replace('trial,model,skill','trial,model,rollback')
s=re.sub(r'<small>Both revisions.*?</small>', '<small>Same design on both sides. One version has a manual change to how an interrupted drag ends. Both include the same test shortcuts.</small>',s)
assert 'unedited model' not in s
(here/'Review.html').write_text(s.replace('__RECORDS__',json.dumps(records).replace('<',r'\u003c')),encoding='utf8')
q=get(root/'qa.py').replace('from verified import *','from probe import *').replace('(root/page)','(here/page)').replace('Review.html\',2','Review.html\',1').replace('Candidate on','Rollback on')
pos=q.index("   f.locator('body').evaluate")
q=q[:pos]+"""   committed=label(f)
   p.keyboard.press('Control+z')
   p.wait_for_timeout(160)
   assert label(f)==before
   p.mouse.move(*pt)
   p.mouse.down()
   p.mouse.move(pt[0]-17,pt[1]+10,steps=5)
   p.wait_for_timeout(160)
   assert label(f)!=before
   p.keyboard.press('l')
   p.mouse.move(pt[0]-25,pt[1]+17,steps=4)
   p.mouse.up()
   p.wait_for_timeout(180)
   assert (label(f)==before)==k.endswith('-guided'),(k,label(f),before)
   p.keyboard.press('Control+Shift+z')
   p.wait_for_timeout(180)
   assert (label(f)==committed)==k.endswith('-guided'),(k,label(f),committed)
"""+q[pos:]
(here/'qa.py').write_text(q,encoding='utf8')

