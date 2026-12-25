from pathlib import Path
s=Path('original.js').read_text(encoding='utf8')
anchor='\n }\n async function submitVotes(){'
assert s.count(anchor)==1
s=s.replace(anchor,'\n'+Path('status.js').read_text().rstrip()+anchor)
# The existing page switches between stills and live mode after vote() has run.
s=s.replace(" button.onclick=submitVotes;", """ if(typeof captureTasks!=='undefined' && captureTasks){
  const observer=new MutationObserver(refresh);
  observer.observe(document.body,{attributes:true,attributeFilter:['class']});
 }
 button.onclick=submitVotes;""")
Path('submit.js').write_bytes(s.encode())
p=Path('../research-530/qa.py').read_text()
p=p.replace('from ballot import *',"import sys\nsys.path.insert(0,'../research-530')\nfrom ballot import *").replace(" s.DB=td/'qa.db'"," s.DB=td/'qa.db'\n s.HOME=Path.cwd()")
p=p.replace("  choose('A Done');save()", """  choose('Interaction Tie');save()
  info=p.locator('#submitInfo')
  assert 'Votes saved · First pass 0/2' in info.inner_text() and 'Mark A and B' in info.inner_text(),info.inner_text()
  assert p.locator('#show').is_disabled()
  p.reload()
  assert 'Try live apps' in info.inner_text(),info.inner_text()
  p.click('#openLive');choose('A Done');save()
  assert 'Mark B' in info.inner_text() and 'First pass 0/2' in info.inner_text()
  fit()""")
p=p.replace("  assert p.locator('#trial').input_value()=='1'","  assert p.locator('#trial').input_value()=='1'\n  assert 'First pass 1/2' in info.inner_text()").replace("  assert not p.locator('#show').is_disabled()","  assert not p.locator('#show').is_disabled()\n  assert 'With instructions 2/2' in info.inner_text()")
p=p.replace('readrows(s)[0][0]==1','readrows(s)[0][0]==2').replace('rev==2','rev==3')
Path('qa.py').write_bytes(p.encode())
