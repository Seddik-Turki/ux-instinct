"""Aggregate checks as observed outcomes without translating dissimilar tasks into one score."""
from pathlib import Path
import csv,json,operator
root=Path(__file__).resolve().parent
def read(f):return json.loads((root/f).read_text(encoding='utf8'))
tests={
 'relay':[
 ('Queued offline',{'queue':1}),('Reconnected once in correct room',{'copies':1,'wrong_room':False,'pending_after':0}),('Other draft kept',{'draft_after_reconnect':True,'sender_cleared':True}),('Multiline and send',{'multiline':True,'enter_sent':True}),('Two identical messages after reload',{'queued_identical':2,'identical_delivered':2}),('Draft after reload',{'draft_on_reload':True}),
 ('Other tab kept queue',{'copies_after_other_tab':1,'wrong_room_after_tab':0,'other_draft':True},'supplement'),
 ('Reply and body after switching',{'reply_leaked':False,'reply_intact':True,'reply_text':True,'quote_matches':True},'supplement'),
 ('Quote can receive keyboard focus',{'quote_keyboard':True},'supplement'),
 ('Jump focuses source',{'target_focus':True},'supplement'),
 ('Stable scroll on disconnect',{'scroll_change':0},'supplement')],
 'folio':[
 ('Correct proposal',{'target':True,'status':True}),('Undo typing',{'typing_undo':True}),
 ('Undo review by keyboard',{'undo_text':True,'undo_proposal':True}),('Redo review by keyboard',{'redo':True}),
 ('Undo review with button',{'undo_button':True}),('Redo review with button',{'redo_button':True}),
 ('Separate edits on reload',{'wrong_article':False,'switch':True,'reopened_1':True,'reopened_2':True}),
 ('Unsaved work after switching',{'failure_input':True,'failure_after_switch':True}),
 ('Overlapping saves both reopened',{'interleaved':True,'article_1':True,'article_2':True},'overlap'),
 ('Idle after overlapping writes',{'interleaved':True,'idle_writes':0},'overlap'),
 ('Duplicate within paragraph',{'prepared':True,'second_not_first':True},'supplement'),
 ('Typing then review undo',{'undo_typing_first':True,'undo_review_second':True},'supplement')],
 'axis':[
 ('Tree selects lens and changes scene',{'rendered':True,'lens':True,'selection_visible':True}),('Keyboard focus stays',{'tree_focus':True}),
 ('Explode and orbit',{'exploded':True,'kept_on_explode':True,'orbit':True,'kept_on_drag':True}),
 ('Tap visible battery',{'picked_battery':True,'battery_detail':True}),('Hide and reassemble',{'hidden':True,'assembled':True,'stays_hidden':True}),
 ('Pick lens after resize',{'resized_lens':True}),('Release outside',{'outside_drag':True,'released':True}),('No motion after touch cancellation',{'cancel_settled':True})]}
def score(row,expected):
 if not row or row.get('errors') or row.get('inconclusive'):return '?'
 if 'interleaved' in expected and not row.get('interleaved'):return '?'
 for k,v in expected.items():
  if k not in row or row[k] is None:
   if k=='undo_button' and k in row:return 'absent'
   if k=='redo_button' and row.get('undo_button') is None and 'undo_button' in row:return 'absent'
   return '?'
  if row[k]!=v:return 'fail'
 return 'pass'
def main():
 rows=[]
 for name,cases in tests.items():
  for model in ['astra','sol']:
   stem=name+'-'+model
   if not (root/'pilot'/(stem+'-control.html')).exists():continue
   for label,expected,*suffix in cases:
    line=[name,model,label,suffix[0] if suffix else 'checks']
    for w in ['390','1280']:
     for arm in ['control','skill']:
      path=root/(stem+'-'+arm+'-'+line[3]+'.json')
      line.append(score(read(path).get(w),expected) if path.exists() else '?')
    rows.append(line)
 with (root/'matrix.csv').open('w',encoding='utf8',newline='') as f:
  writer=csv.writer(f)
  writer.writerow(['app','reviser','action','source','control390','skill390','control1280','skill1280'])
  writer.writerows(rows)
 for row in rows:
  if row[4]!=row[5] or row[6]!=row[7] or 'fail' in row:print(*row[:3],*row[4:])
if __name__=='__main__':main()

