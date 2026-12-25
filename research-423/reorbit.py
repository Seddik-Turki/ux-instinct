from probe import *
n=sys.argv[1]
d=root/'calibration'/(n+'-orbit-initial');d.mkdir(parents=True)
(d/'grip.json').write_text(json.dumps(grips[n]['orbit']))
for p in dest.glob(n+'.orbit.*'):p.rename(d/p.name)
grips[n]['orbit']=list(map(int,sys.argv[2:6]))
(root/'grips.json').write_text(json.dumps(grips,indent=2))
