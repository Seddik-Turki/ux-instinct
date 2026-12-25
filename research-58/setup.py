from pathlib import Path
s=Path('../research-51/freeze.py').read_text(encoding='utf8')
s=s[:s.index("s=(root.parent")] + r'''s=(root.parent/'research-51/pilot.py').read_text(encoding='utf8')
s=s[:s.index(" return 'Visual direction: '")]+""" return 'Visual direction: '+dict(press='a fine press notebook, warm cream paper, dark plum headings, an elegant reading measure and spare marginalia.',sound='an independent FM studio, mist gray surfaces, bold black grotesk type and a crisp red on-air accent.',stage='a theatre design atelier, warm spotlight on a dark model stage, precise drafting controls and restrained ivory type.')[name]+' Use the full window. No marketing copy.\\n'
"""+s[s.index('def draftmodel'):]
s=s.replace("name!='folio'","name!='press'").replace('2.13.8-review','2.14.0-preview').replace('f862ab98b4bdd33fd9a35c92fb7e080cc64b162575112d6a5211d1f3f40d8787',digest)
guard=(root.parent/'research-57/external.py').read_text(encoding='utf8')
guard=guard[guard.index('thread=os.'):guard.index('tasks=[')]
s=s.replace(' t=time.monotonic()', ' import os\n'+'\n'.join(' '+x for x in guard.splitlines())+'\n t=time.monotonic()')
''' +s[s.index("put('pilot.py'"):]
s=s.replace("['folio','relay','burr']","['press','sound','stage']").replace("n!='folio'","n!='press'").replace('research-50','research-57')
s=s.replace('2.13.8-review.zip','2.14.0-preview.zip').replace("digest='f862ab98b4bdd33fd9a35c92fb7e080cc64b162575112d6a5211d1f3f40d8787'","digest='8b82bfd4b058a4d66a2ad711b7fa34019d07cfe0c7a7a3b890664105394d7cff'")
Path('freeze.py').write_text(s,encoding='utf8')
