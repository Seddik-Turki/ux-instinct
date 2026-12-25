from pathlib import Path
old=Path('../research-402')
files='common.py frames.py preview.py adapter.py responsive.py visual.html visual.js toolbar.js peer.js child-storage.js allFull.py contact.py survey.py probe.py audit.py metrics.py delivery.py preview_check.py gallery_build.py compare.py ballot_test.py tab_live.py steps.py'.split()
for f in files:
 s=(old/f).read_text(encoding='utf8')
 if f=='tab_live.py':f='live_tab.py'
 s=s.replace('402','404').replace('Relay','Knuckle').replace('desk404-','lamp404-').replace('Introduction only','Rationale only').replace('Two stories','Two prototypes').replace('Night Ferry','Finch').replace('Glasshouse','Heron').replace('Confirm the ferry slot.','Test the hinge.').replace('Hold for station ID.','Check the swivel.').replace('Use the shorter signoff.','Try the lighter shade.')
 if f=='child-storage.js':s=s.replace('function install(seed,channel){',"function install(seed,channel){Object.defineProperty(navigator,'locks',{value:undefined});")
 if f=='gallery_build.py':
  s=s.replace('Edit intro','Edit rationale').replace('in intro','in rationale').replace("msg='Intro '","msg='Rationale '").replace(' · Script ',' · Notes ').replace('Edit the intro and script. Start a chat draft. Try Undo in the intro, switch stories and return. Use Link tab to send from a second tab.','Drag either arm, press Escape and release. Try Undo after a move. Edit both fields and chat, then switch prototypes and return.')
 if f=='survey.py':
  s=s.replace('p.wait_for_timeout(430)','p.wait_for_timeout(1100)').replace('input,textarea,','canvas,svg[viewBox]:not(button *),input,textarea,').replace('e.innerText?.slice','e.innerText?.slice')
 if f=='probe.py':s=s.replace("p=tab();result['initial']","p=tab();p.wait_for_timeout(700);result['initial']")
 assert not Path(f).exists()
 Path(f).write_text(s,encoding='utf8')
Path('grips.json').write_text('{}')
Path('failures.json').write_text('{}')
