from build import *
import re
def create():
 rows=[]
 for k,pair in files.items():
  prompt='Type a line in notes and a draft in chat. Click the notes again and press Ctrl+Z. Repeat from a fresh start with the browser’s Undo command if available. Did only the line in notes disappear? Try Redo, then use Tab and Shift+Tab to move between fields. Reopen after saving and check your draft.'
  rows.append(dict(id=k.replace('scoped','history'),model=read(pair[0].with_suffix('.json'))['model'],label='Cuehouse · '+str(len(rows)+1),apps=[render(get(f)) for f in pair],task=prompt))
 s=get(here.parent/'research-58/review.template.html')
 s=s.replace('58-v1','96-v1').replace('snapshot-58','snapshot-63').replace('storage-58','storage-63').replace('Round 58','Round 96 · Cuehouse').replace('round58.csv','round96.csv').replace('Skill on ','Isolated fields on ').replace('trial,model,skill','trial,model,isolated')
 s=s.replace('f.isConnected&&f.offsetWidth&&f.offsetHeight','f.isConnected')
 s=re.sub(r'<small>Both revisions.*?</small>','<small>One generated app and a hand-edited version share the same design. Use Solo for typing. Reopen reloads saved data and clears undo history. All messages stay in this demo.</small>',s)
 Path('Review.html').write_text(s.replace('__RECORDS__',json.dumps(rows).replace('<',r'\u003c')),encoding='utf8')
if __name__=='__main__':create()
