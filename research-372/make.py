from pathlib import Path
other=Path('../research-366')
for name in ['steps_test.py','allFull.py','ballot_test.py','live_tab.py']:
 s=(other/name).read_text(encoding='utf8').replace('remote_gallery','split_gallery').replace('366','372').replace("'delivered'","'other'")
 Path(name).write_text(s,encoding='utf8')
s=(other/'remote_gallery.py').read_text(encoding='utf8')
s=s[:s.index('steps=')]+"""from split import stages as steps
def describe(f):
 d=read(lab/(f.stem+'.json'))
 assert d['source']==matches(f)['output'] and d.get('setup') and not d.get('issue') and not d['errors']
 lines={}
 for k in steps:
  prose,chat=d[k]
  marker='Flax 680' if k not in ['other','check','again'] else 'River 210'
  state='present' if marker in prose else 'absent'
  lines[k]=f'The {marker} edit is {state}. '+('The draft reads “'+chat+'”.' if chat else 'The draft is empty.')
 return lines
"""+s[s.index("if __name__"):]
s=s.replace('366','372').replace('Send and undo','Story history').replace('after sending','across stories')
s=s[:s.index('Edit the manuscript and type')]+"""Edit the manuscript and chat draft on two stories. Return to the first manuscript and undo once. Check the other story before trying Redo. Which text changed?"""+s[s.index("'+s[b+1:]"):]
Path('split_gallery.py').write_text(s,encoding='utf8')
