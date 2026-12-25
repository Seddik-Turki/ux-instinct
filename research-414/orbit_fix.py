from probe import *
for n in ['show1-sol-control','show2-sol-nudge']:
 d=root/'calibration'/(n+'-orbit-initial')
 d.mkdir()
 (d/'grip.json').write_text(json.dumps(grips[n]['orbit']))
 for p in dest.glob(n+'.orbit.*'):p.rename(d/p.name)
grips['show1-sol-control']['orbit']=[259,541,49,-32]
cfg['show2-sol-nudge']['orbitMode']='button[data-mode=orbit]'
for k,x in [('grips',grips),('selectors',cfg)]:(root/(k+'.json')).write_text(json.dumps(x,indent=2,ensure_ascii=False),encoding='utf8')
p=root/'motion.py'
p.write_text(p.read_text().replace('   p.mouse.move(x,y);snap',"""   if m=='orbit' and 'orbitMode' in cfg[n]:click(p,n,'orbitMode')
   p.mouse.move(x,y);snap"""))
