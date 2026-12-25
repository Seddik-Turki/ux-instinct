from results import *
def build():
 render449.lab=base
 html=get(root/'base.html')
 tags="".join(f'<optgroup label="{title} · Run {i}">'+"".join(f'<option value="{mode}{i}.{k}">{labels[k]}</option>' for k in steps(mode))+"</optgroup>" for mode,title in names.items() for i in (1,2))
 (base/'visual.html').write_text(html[:html.index('<optgroup')]+tags+html[html.index('</select>',html.index('<optgroup')):],encoding='utf8')
 shutil.copy(root/'visual.js',base/'visual.js')
 row=dict(id='wing467',label='Beamroom · Keep the grip',model='Matched prototype',apps=[],tests=[],samples=[],task='Try Full screen at a short desktop height. Grab the left door. Scroll down without releasing. Move the mouse a tiny amount, then release. Compare with Replay tests at the one-pixel step.')
 for case in cases:
  data=pair(case)
  row['apps'].append(render449.app(version(case)))
  row['tests'].append({k:t for k,(img,t) in data.items()})
  row['samples'].append({k:base64.b64encode(img.read_bytes()).decode() for k,(img,t) in data.items()})
 p=base/'Review.html'
 assert not p.exists()
 render449.build([row])
 p.write_text(get(p).replace('462-Review-v1','467-Review-v1').replace('Round 462 · Stage lighting','Round 467 · Keep the grip').replace('round462-','round467-').replace('Skill on ','Prototype on '),encoding='utf8')
if __name__=='__main__':audit();build()


