import probe as p
old=p.root.parent/'research-408'
assert p.prompt('show1')==(old/'brief.txt').read_text(encoding='utf8').strip()
p.out=old/'outputs'
p.dest=p.root/'earlier'
p.dest.mkdir(exist_ok=True)
p.cfg=p.read(old/'selectors.json')
with p.sync_playwright() as pw:
 b=pw.chromium.launch(channel='msedge')
 for n in p.cfg:
  if n.endswith('nudge'):p.runone(b,n,'essay')
