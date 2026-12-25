import compare
from common import *
def identify(p):
 el=p.locator('#panels .active iframe').first
 p.wait_for_function("()=>Array.from(document.querySelectorAll('#panels .active iframe')).some(e=>e.offsetWidth&&e.srcdoc)")
 s=el.get_attribute('srcdoc')
 paths=[out,root.parent/'research-414/outputs']
 matches=[f for folder in paths for f in folder.glob('*.html') if compare.app(f).replace('__SAVED__','[]',1)==s]
 assert len(matches)==1,len(matches)
 return matches[0]

