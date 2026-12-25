from probe import *
def click(p,label):
 b=p.get_by_role('button',name=re.compile(label,re.I)).first
 if not b.count():b=p.get_by_text(re.compile(label,re.I)).first
 b.click()
 p.wait_for_timeout(260)
def switch(tab,r):
 p=tab()
 x=field(p)
 orig=x.input_value()
 x.fill('Birch 419 '+orig)
 p.wait_for_timeout(1250)
 click(p,r'save (?:a )?version')
 x.fill('Alder 632 '+orig)
 p.wait_for_timeout(1250)
 click(p,'Low Light')
 other=x.input_value()
 assert other and other!=orig and 'Alder' not in other
 x.fill('Maple 810 '+other)
 p.wait_for_timeout(1250)
 click(p,'Salt Line')
 r['switchBack']=x.input_value()=='Alder 632 '+orig
 p.reload()
 p.wait_for_timeout(440)
 click(p,'Salt Line')
 r['reopened']=x.input_value()=='Alder 632 '+orig
 r['savedSnapshot']=any('Birch 419' in v for k,v in saved(p))
 r['visible']=p.locator('body').inner_text()[:350]
 click(p,'Low Light')
 r['independent']=x.input_value()=='Maple 810 '+other
if __name__=='__main__':run(switch,'.switch')
