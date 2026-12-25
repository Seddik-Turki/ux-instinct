from pathlib import Path
old=Path('../research-30')
s=(old/'review.py').read_text(encoding='utf8')
s=s.replace("for modelrun in [1]:","for modelrun in [0]:").replace("model=draft if not modelrun else ('sol' if draft=='astra' else 'astra')","model='sol'").replace("root.parent/'research-29',root","root.parent/('research-30' if name=='folio' else 'research-29'),root")
s=s.replace('Accept only the second suggestion. Type a word at the end of that paragraph. Press Ctrl+Z twice, then redo twice. Watch both the text and the open suggestions. Compare keyboard and button history.', 'Accept the terracotta edit. Press Ctrl+Z immediately without touching the text. Check both suggestions and redo. Repeat with typing in between. Look for a way to undo without a keyboard. Restart the pair. Add “red clay, then ” at the start of the last paragraph. Wait for Saved locally, then accept the terracotta edit. Check the original phrase and the suggestion count.').replace('Pick the blue lens in the list. Orbit the model and move the explosion slider. Select another part in the scene, hide it and reassemble the camera. Check selection and visibility.', 'Try a phone-sized window. Explode the camera and tap the red battery. Orbit, then choose the lens from the list. Try hiding it and reassembling. Check focus, selection and visibility.')
Path('review.py').write_text(s,encoding='utf8')
s=(old/'review.template.html').read_text(encoding='utf8').replace('Round 30','Round 31').replace('round30','round31').replace('instinct-30','instinct-31').replace('Compare 2.10.6 with 2.11 on the same task.', 'Compare 2.11.1 with the previous replay for each app. Folio uses 2.11 as its baseline and Axis uses 2.10.6.').replace('2.11 on ','2.11.1 on ').replace('version211,','version2111,')
Path('review.template.html').write_text(s,encoding='utf8')
v=(old/'validate.py').read_text(encoding='utf8').replace('2.11 on','2.11.1 on')
Path('verify.py').write_text(v,encoding='utf8')
s=(old/'audit.py').read_text().replace("if app=='axis':continue","if app=='relay':continue")
Path('audit.py').write_text(s)

