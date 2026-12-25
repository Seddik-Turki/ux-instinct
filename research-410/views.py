from pathlib import Path
def edit(f,pairs):
 p=Path(f)
 s=p.read_text(encoding='utf8')
 for a,b in pairs:
  assert a in s,a
  s=s.replace(a,b)
 p.write_text(s,encoding='utf8')
edit('compare.py',[('def build(rows):',"def build(rows,page='Review'):"),("(lab/'Review.html').write_text", """s=s.replace('410-Review-v1','410-'+page+'-v1').replace('round410.csv','round410-'+page+'.csv')
 if page=='Revision':s=s.replace('Round 410 · Folio','Round 410 · Folio revisions')
 (lab/(page+'.html')).write_text""")])
edit('gallery_build.py',[
 ("def pair(f):", """sections[0]=('Screen widths',['Desktop','Split view','Tablet','Phone','Small phone'])
allm['layout']=['1280','720','680','390','320']
previous=root.parent/'research-408'
def pair(f):"""),
 ("survey=read(root/", "base=f.parent.parent\n survey=read(base/"),
 ("path=dest/(n+", "path=(root/'earlier' if base==previous and m=='essay' else base/'checks')/(n+"),
 ("img=root/'survey'", "img=base/'survey'"),
 ("    caption=k+' px", """    if k in ['320','720']:
     name=('408' if base==previous or n.endswith('control') else '410')+'-'+n
     stats=read(root/'layout'/(name+'.json'))
     assert stats['source']==matches(f)['output']
     survey[k]=next(a for a in stats['results'] if a['width']==int(k))
     img=root/'layout'/(name+'.'+k+'.jpg')
     assert sha(img.read_bytes())==survey[k]['sha']
    caption=k+' px"""),
 ("if __name__=='__main__':","def publish(page):"),
 ("root/'Review.html'","root/(page+'.html')"),
 ("    f=out/(key+", """    src=out
    if page=='Revision' and arm=='control':src=previous/'outputs';arm='nudge'
    f=src/(key+"""),
 (" compare.build(rows)"," compare.build(rows,page)\nif __name__=='__main__':\n for page in ['Review','Revision']:publish(page)")])
edit('summary.py',[('==46','==48')])
edit('steps.py',[('layout.390','layout.320')])
edit('ballot_test.py',[("['Review']","['Review','Revision']")])
for n in ['allFull','steps','live_tab']:
 s=Path(n+'.py').read_text().replace('Review','Revision')
 s=s.replace('allFull.json','rev-full.json').replace('revision-checks.json','rev-steps.json').replace('tabChecks.json','rev-tabs.json').replace('events.jsonl','rev-events.jsonl')
 if n=='steps':s=s.replace("    p.click('#solo'", """    if not idx:f=previous/'outputs'/(name+'-nudge.html')
    p.click('#solo'""")
 if n=='live_tab':
  s=s.replace('   p.click(\'#solo\'',"""   if j!=side:
    n=n.replace('-control','-nudge')
    cfg[n]=read(root.parent/'research-408'/'selectors.json')[n]
   else:cfg[n]=read(root/'selectors.json')[n]
   p.click('#solo'""")
 Path('rev_'+n+'.py').write_text(s,encoding='utf8')
