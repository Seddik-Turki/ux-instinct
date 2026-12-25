from results import *
def build():
 render449.lab=base
 html=get(root/'base.html')
 tags="".join(f'<optgroup label="{title} · Run {i}">'+"".join(f'<option value="{mode}{i}.{k}">{labels[k]}</option>' for k in steps(mode))+"</optgroup>" for mode,title in names.items() for i in (1,2))
 (base/'visual.html').write_text(html[:html.index('<optgroup')]+tags+html[html.index('</select>',html.index('<optgroup')):],encoding='utf8')
 shutil.copy(root/'visual.js',base/'visual.js')
 row=dict(id='ime457',label='Foldline · Interrupted typing',model='Matched prototype',apps=[],tests=[],samples=[],task='Open Replay tests. A second tab sends Order 84 during Japanese text input. Compare both sides after Undo twice, Redo and reopening. Try all three cases. Use the arrow keys to switch sides and steps. The live apps also support ordinary linked-tab practice.')
 for case in cases:
  data=pair(case)
  row['apps'].append(render449.app(version(case)))
  row['tests'].append({k:t for k,(img,t) in data.items()})
  row['samples'].append({k:base64.b64encode(img.read_bytes()).decode() for k,(img,t) in data.items()})
 p=base/'Review.html'
 assert not p.exists()
 render449.build([row])
 p.write_text(get(p).replace('449-Review-v1','457-Review-v1').replace('Round 449 · Folding screens','Round 457 · Interrupted typing').replace('round449-','round457-').replace('Skill on ','Prototype on '),encoding='utf8')
if __name__=='__main__':audit();build()

