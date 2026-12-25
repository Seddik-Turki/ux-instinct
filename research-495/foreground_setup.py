from pathlib import Path
s=Path('trial.py').read_text()
s=s.replace("lab/'held'","lab/'front'").replace("c.bring_to_front();c.wait_for_timeout(500)","c.wait_for_timeout(500)").replace("t.click();t.press('Control+a');","t.evaluate('e=>{e.focus();e.select()}');").replace("c=visit();snap(c,'shared')","""c=visit();snap(c,'shared')
   c.evaluate("()=>{window.inputs=[];addEventListener('input',e=>inputs.push([document.hidden,e.isTrusted,e.target.value]),true)}")""")
s=s.replace("a.mouse.move(x,y);","""a.evaluate("()=>{window.lostFocus=0;addEventListener('blur',()=>lostFocus++)}")
   a.mouse.move(x,y);""").replace("a.bring_to_front();snap(a,'resume')","""r['inputs']=c.evaluate('inputs')
   snap(a,'resume')""").replace("r['events']=send","r['blur']=a.evaluate('lostFocus')\n   r['events']=send").replace("for i in [1,2]:","for i in [1]:")
Path('foreground.py').write_text(s)

