from pathlib import Path
p=Path('results.py')
s=p.read_text()
s=s.replace("row=dict(clean=","row=dict(typingSafe=read(out/(name+'.typing'))['typingSafe'],clean=").replace("['clean']+list(rows[0])[7:]","['typingSafe','clean']+list(rows[0])[8:]")
s=s.replace("checks={clean:","checks={typingSafe:'Text field keeps native undo',clean:").replace("The touch test holds","An extra test temporarily inserts a text field after a shelf move. Ctrl+Z must erase the typed word and Ctrl+Shift+Z restore it, without changing any shelf. The touch test holds")
s=s.replace("img{width:100%;display:block;max-height:620px;object-fit:contain}","img{width:100%;display:block;max-height:620px;object-fit:contain;cursor:zoom-in}img.full{position:fixed;inset:0;background:#181d1d;max-height:none;height:100vh;z-index:3;cursor:zoom-out}")
s=s.replace("main.append(article)","const photo=article.querySelector('img');photo.tabIndex=0;photo.onclick=()=>photo.classList.toggle('full');photo.onkeydown=e=>{if(e.key=='Enter')photo.click()};main.append(article)")
s=s.replace('pick.onchange=',"document.addEventListener('keydown',e=>{if(e.key=='Escape')document.querySelector('img.full')?.click()});pick.onchange=").replace('Compare the original screens','Click any screenshot to enlarge it. Compare the original screens')
Path('evidence.py').write_text(s)
