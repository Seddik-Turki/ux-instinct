from pathlib import Path
import sys
lab=Path.cwd()
sys.path.insert(0,str(lab.parent/'research-284'))
from test import *
shared="""@media(min-width:560px) and (max-width:760px) and (max-height:430px){
 main{grid-template-columns:minmax(0,1fr) 210px;grid-template-rows:minmax(0,1fr)}
 aside{border-left:1px solid #ddd;min-width:0;min-height:0;overflow-y:auto}
 .equipment-list,.inventory{flex-direction:column;overflow:visible}
 .equipment-card,.item{min-width:0;flex:0 0 auto;padding:8px}
 .item-name{font-size:13px}
 .thumb,.thumbnail{width:30px;height:30px}
 .thumb svg,.thumbnail svg{width:28px;height:28px}
 .sidebar-footer{position:static;padding:10px}
 .inventory-scroll{flex:none;padding:10px;min-width:0}
 .camera-bar button,.views button{padding-inline:8px}
 .views,.camera-area{bottom:7px}
 .top-tools,.workspace-top{top:7px}
 .zoom,.zoom-controls{right:7px;bottom:55px}
 .camera-area{width:auto}
}
"""
for f in out.glob('*-astra-control.html'):
 t=lab/f.name
 assert get(f).count('</style>')==1
 t.write_text(get(f).replace('</style>',shared+'</style>'),encoding='utf8')
 t.with_suffix('.json').write_text(json.dumps(dict(output=sha(t.read_bytes()),manual=True)))
 t.with_suffix('.meta').write_text(json.dumps(dict(source=matches(f)['output'],patch=sha(t.read_bytes()))))
s=get(lab.parent/'research-304/reach.py')
s=s[s.index('measure='):].replace("out.glob('show*.html')","lab.glob('show*.html')").replace("matches(f)['output']","sha(f.read_bytes())")
sizes=[(568,320),(667,375),(720,360)]
exec(s)
