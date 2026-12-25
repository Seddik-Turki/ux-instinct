from pathlib import Path
s=Path('../research-320/verify.py').read_text().replace('320/Review','328/Review').replace('[-1,1]',"['same','resize']").replace("['picked','right','up']","['orbit','held','window','tiny','drop','undo']").replace("step!='picked'","step!='orbit'").replace("tag=rev+'-'+key","tag=key")
s=s[:s.index('      t=read')]+"""      d=read(lab/(tag+'.json'))[step]
      assert img.evaluate('e=>e.naturalWidth')==d['size']['width']
      text=p.locator('#motion figcaption').nth(j).inner_text()
      x,z=d['coords'][1]
      assert 'X '+format(x,'g')+' m' in text and 'Z '+format(z,'g')+' m' in text,text
      checks.append([width,i,j,direction,step])
     if not i and direction=='resize' and step=='tiny':p.screenshot(path=lab/('check'+str(width)+'.jpg'),quality=90)
   p.keyboard.press('ArrowLeft')
   assert p.locator('#keySteps button').nth(4).get_attribute('aria-pressed')=='true'
"""+s[s.index("   p.keyboard.press('Escape')"):]
Path('verify.py').write_text(s.replace('==96','==192'))
