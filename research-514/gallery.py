from pathlib import Path
for f in ['stage.html','stage.js','ballot.py','build.py','verify.py']:
 s=(Path('../research-512')/f).read_text(encoding='utf8').replace('512','514')
 if f=='stage.js':
  s=s.replace('let width514=2','let width514=4')+"""
$('land').onclick=()=>{
 const main=document.querySelector('main');
 if(main.classList.contains('compact'))$('phone').click();
 const small=main.classList.toggle('landscape');
 $('land').setAttribute('aria-pressed',String(small));
};
$('phone').addEventListener('click',()=>{
 document.querySelector('main').classList.remove('landscape');
 $('land').setAttribute('aria-pressed','false');
});
"""
 if f=='stage.html':
  s=s.replace('<style>',"""<style>
body.stills #land{display:none}
main.landscape #panels>section{max-width:680px;width:100%;margin-inline:auto}
main.landscape #panels iframe:not(:fullscreen){display:block;width:100%;height:360px!important;min-height:360px!important;max-height:360px!important;border:none;box-sizing:border-box}
main.landscape #panels:not(.single){max-width:1378px;margin-inline:auto}
""").replace('Select an image to inspect it.','Toggle After arrow key to see the focused control. Select an image to enlarge it.')
 if f=='build.py':
  s='from fix import patch\n'+s
  s=s.replace("  row['id']='visual514-'", """  orig=row['apps'][1]
  row['apps']=[orig,patch(row['id'].split('fold491-')[1],orig)]
  row['id']='visual514-'""").replace("('-prior' if side else '-control')","'-prior'").replace("p=Path('frames')/", "p=Path('frames' if side else '../research-512/frames')/").replace("sha((Path('../research-488/outputs')/", "sha((Path('frames' if side else '../research-488/outputs')/")
  s=s.replace("assert 'function loadLive()'", """s=s.replace('Skill on ','Layout change on ').replace('Leafpress keyboard review','Landscape layout').replace('<button id="both">','<button id="land" aria-pressed="false" title="Limit the live app to 680 by 360 pixels">Landscape</button><button id="both">')
assert 'function loadLive()'""")
 if f=='verify.py':
  s=s.replace("   for j,label", """   p.click('#land')
   for j,label""").replace("    f.evaluate('window.review514", """    if w==1280:
     f.wait_for_function('innerWidth===680 && innerHeight===360',timeout=3500)
     assert f.evaluate("!!document.querySelector('input[type=range]')")
    f.evaluate('window.review514""").replace("   p.click('#openLive');p.click", """   p.click('#land')
   p.click('#openLive');p.click""")
 Path(f).write_text(s,encoding='utf8')
