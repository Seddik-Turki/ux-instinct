from repair import *
s=get(base/'compare.py')
s=s[:s.index(' assert read(lab/"freeze')]+""" assert matches(original)['output']==read(updated.with_suffix('.json'))['source']
 assert sha(updated.read_bytes())==read(updated.with_suffix('.json'))['output']
 rows=[dict(id='send322',label='Loom · Sent draft',model='GPT-6.2 Sol · manual repair',apps=[app(original),app(updated)],task='Type Lime 618 in Tidal chat. Wait one second and click Link tab. Send it from that tab. Return here, click inside the empty composer and press Ctrl+Z, then Ctrl+Shift+Z. Reopen and check whether the draft came back.')]
"""+s[s.index(" s=get(root.parent/"):]
s='\n'.join(line for line in s.splitlines() if "get(lab/'lab." not in line)
s=s.replace("get(lab/'peer.js')","get(base/'peer.js')").replace(" s=responsive(s)"," s=responsive(s).replace('Skill on ','Manual change on ')").replace('Four new pairs.','One manual change to remote Send.').replace('319','322').replace("lab.parent/'research-322'","lab.parent/'research-319'")
exec(s)
