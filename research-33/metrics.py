from pathlib import Path
import csv,json
root=Path(__file__).resolve().parent
def read(file):return json.loads((root/file).read_text(encoding='utf8'))
checks={
'soundcheck':('supplement',[
 ('Queue in Strings while offline','in_strings_after_send',1),
 ('Keep send after typing in Crew in a second tab','pending_in_fresh_tab',1),
 ('Deliver once to Strings after reconnect','strings_after_reconnect',1),
 ('Keep queued message out of Crew','wrong_room',False),
 ('Preserve Crew draft','draft',True),
 ('Start reply in Brass','quote_present',True),
 ('Keep Brass reply out of Strings','leak',False),
 ('Restore reply target in Brass','restored_quote',True),
 ('Restore reply text in Brass','restored_reply',True)]),
'errata':('checks',[
 ('Change the second occurrence only','immediate.correct_text',True),
 ('Close just that proposal','immediate.decision',True),
 ('Undo the replacement immediately','immediate.undo_text',True),
 ('Restore the proposal with undo','immediate.undo_proposal',True),
 ('Redo after successful undo','immediate.redo',True),
 ('Resolve correct phrase after a prefix and autosave','saved.correct_text',True),
 ('Update proposal after autosave','saved.decision',True),
 ('Reopen the saved replacement','saved.reopened_text',True),
 ('Reopen the matching review state','saved.reopened_status',True)])}
checks['roster']=('supplement',[
 ('Save first partial application','count1',1),
 ('Save a second independent application','count2',2),
 ('Reopen first production','production1',True),
 ('Restore first shift','shift1',True),
 ('Reopen second production','production2',True),
 ('Restore second shift','shift2',True),
 ('Restore first note','first',True),
 ('Restore second note','second',True),
 ('Keep unsaved notes on write failure','retained',True),
 ('Describe failed save','truthful',True),
 ('Persist after retry','retry',True),
 ('Keep other application intact','other',True),
 ('Reject incomplete submission','rejected',True),
 ('Preserve note after validation','retained_after_submit',True)])
checks['escapement']=('supplement',[
 ('Fullscreen action enters native mode','action_enter',True),
 ('Fullscreen action keeps model visible','action_includes_model',True),
 ('F on the focused canvas enters fullscreen','f_enter',True),
 ('F returns from fullscreen','f_return',True),
 ('Ignore Shift+F','modified_ignored',True),
 ('Explode assembly','exploded',True),
 ('Tap visible red hammer','picked_hammer',True),
 ('Select hammer from parts tree','tree_hammer',True),
 ('Keep keyboard focus on tree item','tree_focus',True),
 ('Orbit by dragging','orbit',True),
 ('Keep selection during orbit','selection_after_orbit',True),
 ('Hide hammer','hidden',True),
 ('Reassemble','assembled',True),
 ('Keep hammer hidden through reassembly','stays_hidden',True),
 ('Tap spring after resizing','spring_after_resize',True)])
def result(data,path,want):
 if path in ['retained','truthful','retry','other'] and not data.get('fault_hit'):return '?'
 for key in path.split('.'):
  if not isinstance(data,dict) or key not in data:return '?'
  data=data[key]
 return '?' if data is None else 'pass' if data==want else 'fail'
def main():
 with (root/'matrix.csv').open('w',newline='',encoding='utf8') as f:
  writer=csv.writer(f)
  writer.writerow(['app','reviser','action','source','control390','skill390','control1280','skill1280','draft390','draft1280'])
  for name,(source,rows) in checks.items():
   model='astra' if name in ('soundcheck','errata') else 'sol'
   paths=[name+'-'+model+'-'+a+'-'+source+'.json' for a in ['control','skill']]
   if not all((root/p).exists() for p in paths):continue
   data=list(map(read,paths))
   draft=root/(name+('-sol' if model=='astra' else '-astra')+'-draft-'+source+'.json')
   d0=read(draft) if draft.exists() else {}
   for label,path,want in rows:
    writer.writerow([name,model,label,source]+[result(d[str(w)],path,want) for w in (390,1280) for d in data]+[result(d0.get(str(w),{}),path,want) for w in (390,1280)])
