import sys
from pathlib import Path
lab=Path.cwd()
sys.path.insert(0,str(lab.parent/'research-213'))
from views import *
dark='{color:#484956!important}'
patches={
 'show1-astra-control':'.hint'+dark,
 'show1-astra-nudge':'.hall-size'+dark,
 'show1-sol-nudge':'.orbit-hint{flex:0 0 auto!important;margin-left:auto;background:#29283ae6;color:#fff!important;box-shadow:0 0 0 4px #29283ae6;border-radius:2px}',
 'show2-astra-control':'.instructions,.instructions span'+dark,
 'show2-astra-nudge':'.hints,.hints span,.room-label p,.room-label p span'+dark}
def prepare(f):
 raw=get(f)
 assert raw.count('</head>')==1
 return raw.replace('</head>','<style>'+patches[f.stem]+'</style></head>')
def build():
 rows=[]
 for i,name in enumerate(patches):
  f=out/(name+'.html')
  m=matches(f)
  rows.append(dict(id='contrast'+str(i+1),label='Plinth · Label visibility · '+str(i+1),model=m['model'],apps=[render(get(f)),render(prepare(f))],task='Use Solo at desktop width. Look for the room dimensions and camera instructions over the scene. Orbit until a bright floor sits beneath the text. Rate which side feels easier to read while moving.'))
 s=get(root.parent/'research-58/review.template.html')
 s=s.replace('58-v1','221-Review-v1').replace('snapshot-58','snapshot-63').replace('storage-58','storage-63').replace('Round 58','Round 221 · Plinth · Label visibility').replace('round58.csv','round221.csv').replace('Skill on ','Adjusted contrast on ').replace('trial,model,skill','trial,model,adjustment')
 s=re.sub(r'<small>Both revisions.*?</small>','<small>One generated app per pair. Only the styling of existing labels changes. Rate design first, then readability while moving the camera. Some labels are hidden on phones.</small>',s)
 Path('Review.html').write_text(s.replace('__RECORDS__',json.dumps(rows).replace('<',r'\u003c')),encoding='utf8')
if __name__=='__main__':build()
