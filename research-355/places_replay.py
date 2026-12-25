from pathlib import Path
def edit(k,*pairs):
 p=Path(k);s=p.read_text(encoding='utf8')
 for a,b in pairs:
  assert a in s
  s=s.replace(a,b)
 p.write_text(s,encoding='utf8')
for k in ['compare.py','steps_test.py']:edit(k,("'otherReload', 'offlineDraft'","'otherReload', 'lineBefore', 'lineReturn', 'lineFocus', 'offlineDraft'"))
edit('visual.html',('<optgroup label="Offline chat">','<optgroup label="Long manuscript"><option value="lineBefore">Select line</option><option value="lineReturn">Switch away and back</option><option value="lineFocus">Refocus editor</option></optgroup><optgroup label="Offline chat">'))
edit('check.py',(' return out\n',""" v=readv(f,'place')
 for k in ['lineBefore','lineReturn','lineFocus']:
  x=v[k]
  scroll=max([item[1] for item in x['scroll']]+[x['outer']])
  out[k]=('Selection '+str(x.get('a'))+'–'+str(x.get('b')) if x.get('word') else 'No selection')+'. Scroll offset '+str(scroll)+' px.'
 return out
"""))
edit('audit.py',('22 if editor','25 if editor'),('352 if editor','400 if editor'),("  x=readv(f,'switch')","""  selection=readv(f,'place')
  def scroll(k):
   x=selection[k]
   return max([item[1] for item in x['scroll']]+[x['outer']])
  initial=scroll('lineBefore')
  assert initial>100
  r.update(selection=selection['selection'],scroll=abs(scroll('lineReturn')-initial)<=35,place=selection['refocus'] and abs(scroll('lineFocus')-initial)<=35)
  x=readv(f,'switch')"""))

