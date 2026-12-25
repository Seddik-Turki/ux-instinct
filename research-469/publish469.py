from results import *
def build():
 render449.lab=base
 html=get(root/'base.html')
 tags="".join(f'<optgroup label="{title} · Run {i}">'+"".join(f'<option value="{mode}{i}.{k}">{labels[k]}</option>' for k in steps(mode))+"</optgroup>" for mode,title in names.items() for i in (1,2))
 (base/'visual.html').write_text(html[:html.index('<optgroup')]+tags+html[html.index('</select>',html.index('<optgroup')):],encoding='utf8')
 shutil.copy(root/'visual.js',base/'visual.js')
 row=dict(id='shader469',label='Beamroom · Renderer startup',model='Matched prototype',apps=[],tests=[],samples=[],task='Compare the fixture at startup. Move the left slider and try dragging across the center. Check which controls actually change the image.')
 for case in cases:
  data=pair(case)
  row['apps'].append(render449.app(version(case)))
  row['tests'].append({k:t for k,(img,t) in data.items()})
  row['samples'].append({k:base64.b64encode(img.read_bytes()).decode() for k,(img,t) in data.items()})
 p=base/'Review.html'
 assert not p.exists()
 render449.build([row])
 p.write_text(get(p).replace('462-Review-v1','469-Review-v1').replace('Round 462 · Stage lighting','Round 469 · Renderer startup').replace('round462-','round469-').replace('Skill on ','Prototype on '),encoding='utf8')
if __name__=='__main__':audit();build()



