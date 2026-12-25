from pathlib import Path
def edit(f,a,b):
 p=Path(f);s=p.read_text(encoding='utf8');assert s.count(a)==1
 p.write_text(s.replace(a,b),encoding='utf8')
edit('compare.py','    apps.append(app(f))',"""    import limits_report
    for keyname,(image,reading) in limits_report.samples(f).items():
     tests[-1]['limit.'+keyname]=reading
     samples[-1]['limit.'+keyname]=base64.b64encode(image.read_bytes()).decode()
    apps.append(app(f))""")
edit('compare.py','In plan view, swing the cobalt door. Try Escape before release and Undo after a second turn. Compare typing and editing in the two fields.','In plan view, drag the cobalt door past closed. Return to your starting point before release. Compare the angle, then try Undo while editing notes and chat.')
edit('visual.html','<optgroup label="Door swing">','<optgroup label="Beyond the stop">'+''.join('<option value="limit.'+k+'">'+v+'</option>' for k,v in [('start','Initial angle'),('grab','Grab the door'),('out','24° past closed'),('reverse','Start reversing'),('return','Back at start'),('release','Release')])+'</optgroup><optgroup label="Door swing">')
edit('steps_test.py','   for w in [',"""   from limits_report import samples,stages
   for j,label in enumerate('AB'):
    p.click('#look'+label)
    f=out/(version+('-nudge' if j==side else '-control')+'.html')
    for k,(img,reading) in samples(f).items():
     p.select_option('#lookWidth','limit.'+k)
     p.evaluate("document.getElementById('photo').decode()")
     assert p.locator('#reading').inner_text()==reading
     assert base64.b64decode(p.locator('#photo').get_attribute('src').split(',')[1])==img.read_bytes()
     count+=1
   for w in [""")
s=Path('steps_test.py').read_text(encoding='utf8')
a=s.index("   p.select_option('#lookWidth','turn.top')")
b=s.index('   from limits_report')
s=s[:a]+s[a:b].replace("turn.top","limit.start").replace("turn.grab","limit.grab")+s[b:]
Path('steps_test.py').write_text(s,encoding='utf8')
edit('audit.py','else 432','else 528')

