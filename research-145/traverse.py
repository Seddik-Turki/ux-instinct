from exercise import *
def traverse(tab,name,r):
 p,a=begin(tab,name,r)
 n,m=fields(p,name)
 n.click()
 def seek(key,target):
  path=[]
  for _ in range(16):
   p.keyboard.press(key)
   path.append(p.evaluate("()=>{const e=document.activeElement;return [e.tagName,e.title||e.id||e.getAttribute('aria-label')]}"))
   if target.evaluate('x=>x===document.activeElement && document.hasFocus()'):return path,True
   if path[-1][0]=='BODY':break
  return path,False
 r['forward'],r['chatReached']=seek('Tab',m)
 if not r['chatReached']:m.click()
 r['reverse'],r['notesReached']=seek('Shift+Tab',n)
 r['both']=r['chatReached'] and r['notesReached'] and values(p,name)==[a,'']


