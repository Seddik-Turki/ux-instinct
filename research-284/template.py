s=get(lab.parent/'research-58/review.template.html')
s=s.replace('58-v1','284-Review-v1').replace('snapshot-58','snapshot-63').replace('storage-58','storage-63').replace('Round 58','Round 284 · Daybreak').replace('round58.csv','round284.csv')
s=re.sub(r'<small>Both revisions.*?</small>','<small>Compare a continuous hold with a focus interruption. The captured keyboard events come from Edge. Live previews simulate storage.</small>',s)
s=s.replace('</details>',get(lab/'replay.html')+'</details>',1).replace('function load(){',get(lab/'replay.js')+'\nfunction load(){drawSteps();')

from responsive import responsive
s=responsive(s)
s=s.replace('<button id="both">','<button id="compareSize">Compare sizes</button><button id="both">',1).replace('<div id="panels">',get(lab/'visual.html')+'<div id="panels">',1)
s=s.replace('function load(){',get(lab/'toolbar.js')+'\n'+get(lab/'visual.js')+'\nfunction load(){',1)
Path('sample.html' if '--sample' in sys.argv else 'Review.html').write_text(s.replace('__RECORDS__',json.dumps(rows).replace('<',r'\u003c')),encoding='utf8')
