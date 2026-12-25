from fix import *
from check import angles
import base64
s=get(root/'compare.py')
s=s.replace('for i in [1,2]:','for i in [2]:').replace('for model in models:',"for model in models[1:]:")
s=s.replace('    tests.append(describe(f))',"""    h=here/f.name
    assert sha(h.read_bytes())==read(h.with_suffix('.json'))['output']
    assert get(h).replace('precision highp float;', 'precision mediump float;')==get(f)
    tests.append({})""")
s=s.replace("if cfg[f.stem].get('broken') and '.' in step:image=f.with_suffix('.1280.jpg')","""if '.' in step:
      image=here/(f.stem+'.'+step+'.jpg')
      mode,tag=step.split('.')
      trace=read(h.with_suffix('.'+mode))
      assert trace['source']==sha(h.read_bytes()) and not trace['errors']
      a=angles(h,trace[tag])
      tests[-1][step]='Blue, red, green · '+' / '.join(f'{x:g}°' for x in a)""")
s=s[:s.index("    samples.append")]+"""    samples.append(extra)
    apps.append(app(h))
"""+s[s.index('   rows.append'):]
s=s.replace('343','345').replace('Pinwheel · Pair ','Repaired · Pair ').replace('Replay shows native browser captures.','Both WebGL viewers have a one-line shader precision correction. These results are separate from the blind study.')
s=s.replace("get(lab/'visual.html')","get(here/'visual.html')").replace("get(lab/'visual.js')","get(root/'visual.js')")
html=get(root/'visual.html')
(here/'visual.html').write_text(html[:html.index('<optgroup label="Brief')]+html[html.index('</select>'):],encoding='utf8')
exec(s)
