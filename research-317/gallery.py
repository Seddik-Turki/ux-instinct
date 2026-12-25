from repair import *
base=lab.parent/'research-316'
s=get(base/'compare.py')
s=s.replace("sys.path.insert(0,str(lab.parent/'research-303'))","sys.path.insert(0,str(lab.parent/'research-303'))")
s=s[:s.index(' for i in [1,2]:')]+""" key='show2-sol-nudge'
 raw=out/(key+'.html')
 repaired=lab/'updated.html'
 meta=read(repaired.with_suffix('.json'))
 assert meta['source']==matches(raw)['output'] and meta['output']==sha(repaired.read_bytes())
 rows.append(dict(id='handoff317',label='Kiln · Description',model='GPT-6.2 Sol · manual repair',apps=[app(raw),app(repaired)],task='Type Lime 618 at the start of the Juniper description. Click Link tab. Return to the first editor and click inside it. Switch back to the linked tab and replace Lime 618 with Rose 972, then save. In the first tab, check the description. Undo and redo. Reopen. Which version remains?'))
"""+s[s.index(" s=get(root.parent/"):]
s=s.replace('316','317').replace("get(lab/'peer.js')","get(base/'peer.js')").replace("These are the same apps as round 303.","One side has a manual change to draft updates.").replace(" s=responsive(s)"," s=responsive(s).replace('Skill on ','Manual change on ')")
exec(s)
