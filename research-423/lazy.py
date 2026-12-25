from probe import *
n='show2-astra-nudge'
d=root/'calibration/lazy';d.mkdir(parents=True)
for m in ['switch','escape','blur']:
 for p in dest.glob(n+'.'+m+'.*'):p.rename(d/p.name)
p=root/'probe.py'
s=get(p).replace("    show(p,n,'chat');snap('return')","    if cfg[n].get('lazy'):show(p,n,'label')\n    show(p,n,'chat');snap('return')").replace("click(p,n,'other');show(p,n,'chat');snap('other')","click(p,n,'other')\n    if cfg[n].get('lazy'):show(p,n,'label')\n    show(p,n,'chat');snap('other')")
p.write_text(s,encoding='utf8')
p=root/'motion.py'
s=get(p).replace("p.wait_for_timeout(750);snap('reload')","p.wait_for_timeout(750)\n    if cfg[n].get('lazy'):show(p,n,'chat')\n    snap('reload')")
p.write_text(s,encoding='utf8')
