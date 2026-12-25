from probe import *
n='show2-sol-nudge'
for k in fields:cfg[n][k][1]='textarea:not([hidden])'
(root/'selectors.json').write_text(json.dumps(cfg,indent=2),encoding='utf8')
for d in [dest,root/'smoke/opened']:
 tmp=root/'calibration/inactive'/d.name;tmp.mkdir(parents=True)
 for f in d.glob(n+'.*'):f.rename(tmp/f.name)
