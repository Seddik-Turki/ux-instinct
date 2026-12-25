from pathlib import Path
src=Path('../research-298')
s=(src/'compare.py').read_text(encoding='utf8').replace('298','304').replace('Short windows','Target check').replace('apps=[];samples=[]','apps=[];samples=[];metrics=[]').replace('pics={}','pics={};stats={}').replace('[568,844,1024,390]','[568,667,720,844,915,1024,390]')
s=s.replace('    pics[str(w)]','    stats[str(w)]={**d["mask"],"moved":d.get("moved"),"height":d["height"]}\n    pics[str(w)]').replace('   samples.append(pics)','   samples.append(pics);metrics.append(stats)').replace('apps=apps,samples=samples','apps=apps,samples=samples,metrics=metrics').replace("get(src/'visual.js')","get(lab/'visual.js')").replace('Can you see and reach the blue pedestal without the camera controls getting in your way?', 'Compare each screenshot first. Choose Show target to check where a direct click lands.')
Path('compare.py').write_text(s,encoding='utf8')
s=(src/'visual.html').read_text(encoding='utf8')
s=s.replace('Short windows','Target check').replace('<option value="844">','<option value="667">Landscape · 667 × 375</option><option value="720">Landscape · 720 × 360</option><option value="844">').replace('<option value="1024">','<option value="915">Landscape · 915 × 412</option><option value="1024">')
s=s.replace('<button id="pixels"', '<button id="aim" aria-pressed="false">Show target</button><button id="pixels"').replace('<img id="photo" alt="">','<div id="surface"><img id="photo" alt=""><div id="pin" aria-hidden="true" hidden></div></div>').replace('<small>Use','<div role="status" id="readout" hidden></div><small>Use')
s=s.replace('#photo{display:block;margin-inline:auto;max-width:100%;height:auto}',"""#surface{position:relative;width:max-content;max-width:100%;margin-inline:auto}
#photo{display:block;max-width:100%;height:auto}
#still.actual #surface{max-width:none}
#pin{position:absolute;pointer-events:none;box-sizing:border-box;transform:translate(-50%,-50%);width:23px;height:23px;border:2px solid white;box-shadow:0 0 0 2px #092e40,0 1px 9px #0006,inset 0 0 0 1px #092e40;border-radius:50%}
#pin::before{content:"";position:absolute;width:5px;height:5px;top:7px;left:7px;border-radius:50%;background:white;box-shadow:0 0 0 1px #092e40}
#readout{padding:9px 11px;border-left:3px solid #23756d;margin:8px 0;font-size:14px;background:#eff7f6;color:#103b35;line-height:1.45}
#readout[data-hit="false"]{background:#fff2dd;color:#713f12;border-color:#b86816}
#look{overflow:auto}
#still{max-height:max(145px,calc(96dvh - 255px))}
""")
Path('visual.html').write_text(s,encoding='utf8')
s=Path('../research-284/visual.js').read_text(encoding='utf8').replace(' lookSide=j;', ' lookSide=j;updateTarget();').replace(" $('look').showModal();"," $('aim').setAttribute('aria-pressed','false');$('look').showModal();")
Path('visual.js').write_text(s,encoding='utf8')
for name in ['ballot_test.py','visual_test.py']:
 s=(src/name).read_text().replace('298','304').replace('[568,844,1024,390]','[568,667,720,844,915,1024,390]')
 Path(name).write_text(s)
