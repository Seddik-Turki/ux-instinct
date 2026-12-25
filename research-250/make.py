from pathlib import Path
src=Path('../research-245')
s=(src/'drag.py').read_text()
s=s[:s.index(' p.evaluate("""')]+""" p.mouse.click(x,y)
 snap('selected')
 p.evaluate('''()=>{window.diagnostic=[];for(const type of ['keydown','keyup'])window.addEventListener(type,e=>diagnostic.push([type,e.isTrusted,e.key,e.repeat]),true)}''')
 right,up='ArrowRight','ArrowUp'
 p.keyboard.down(right)
 snap('preview')
 if mode=='fixed':p.keyboard.up(right)
 p.keyboard.down(up)
 snap('resized')
 p.keyboard.up(right if mode=='narrow' else up)
 p.keyboard.down(right)
 snap('tiny')
 if mode=='narrow':p.keyboard.up(up)
 p.keyboard.up(right)
 snap('release')
 r['events']=p.evaluate('diagnostic')
 r['trusted']=len(r['events'])==6 and all(tr and not rep for _,tr,k,rep in r['events']) and [k for t,_,k,_ in r['events'] if t=='keydown']==[right,up,right]
 r['picked']=change(r['selected'],r['preview'],1)
 r['undo']=press(p,name,'Control+z')
 r['undos']=[r['undo']]
 while len(r['undos'])<3 and r['undos'][-1]!=r['selected']:r['undos'].append(press(p,name,'Control+z'))
 r['base']=r['undos'][-1]
 for i in r['undos']:r['redo']=press(p,name,'Control+Shift+z')
 r['history']=r['base']==r['selected'] and r['redo']==r['release'] and change(r['selected'],r['release'],1)
"""+s[s.index('with sync_playwright()'):]
Path('keys.py').write_text(s)
