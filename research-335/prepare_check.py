from pathlib import Path
s=Path('visual_test.py').read_text()
s=s.replace('for w in [1280,768,600,390,320]:',"""for w in ['pick.start','pick.arrow','cancel.held','cancel.cancel','resize.held','resize.tiny','resize.drop']:""")
s=s.replace("==w\n"," in [1280,1120]\n")
s=s.replace("p.evaluate(\"document.getElementById('photo').decode()\")","""if not p.locator('#photo').get_attribute('src'):
      assert not (out/(version+('-nudge' if j==side else '-control')+'.'+str(w)+'.jpg')).exists()
      continue
     p.evaluate("document.getElementById('photo').decode()")""")
s=s.replace('visual_check','steps_check').replace("p.select_option('#lookWidth','1280')","p.select_option('#lookWidth','1280');p.evaluate(\"document.getElementById('photo').decode()\")")
Path('steps_test.py').write_text(s)

