from pathlib import Path
prev=Path('../research-148')
old=(prev/'build.py').read_text()
code=old[:old.index("a='Switch")].replace('research-144','research-148')+"""edits=[
 ('On success replace matching composer, rebind handlers. After Send type again without clicking.', 'On successful Send keep any iframe, replace matching input and rebind handlers. Type again without clicking.'),
 ('Use source-checked postMessage, never use contentDocument. Check self.origin in srcdoc. Use direct Send click handlers.', 'Use only source-checked postMessage across frames, never use contentDocument. Check self.origin. Use direct Send click handlers.'),
 ('Offline, click Send at its center. Verify delivery on reconnect.', 'Offline, click Send at its center.')
]
for a,b in edits:
 assert src.count(a)==1,(a,src.count(a))
 src=src.replace(a,b)
"""+old[old.index("for n in ['package/route.py'"):].replace('2.17.28','2.17.29').replace('2.17.27','2.17.28').replace("['without clicking',","['keep any iframe','replace matching input','without clicking',")
Path('build.py').write_text(code)
p=Path('coverage.py')
p.write_text(p.read_text().replace('[144,148]','[148,154]'))




