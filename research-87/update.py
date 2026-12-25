from pathlib import Path
p=Path('report.py')
s=p.read_text()
s=s.replace('row=dict(app=',"row=dict(app=").replace("keyboard=bool","keyboard=bool")
s=s.replace("data.append(dict(**row,","data.append(dict(**row,mobile=base64.b64encode(f.with_suffix('.mobile.jpg').read_bytes()).decode(),")
s=s.replace('</label><main>', '</label> <label>Layout <select id=layout><option value=img>Desktop</option><option value=mobile>Phone</option></select></label><main>')
s=s.replace("'+r.img+'","'+r[document.querySelector('#layout').value]+'").replace("pick.onchange=show;","pick.onchange=document.querySelector('#layout').onchange=show;")
s=s.replace('width:100%;display:block','width:100%;display:block;max-height:620px;object-fit:contain')
p.write_text(s)
