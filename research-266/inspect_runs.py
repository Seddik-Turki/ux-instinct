from pathlib import Path
import json,csv,sys
modes=['offline','online']
steps=['typed','peer','sent','next','before','reopen','final','other']
def read(f):return json.loads(f.read_text(encoding='utf8'))
def sent(d):
 def line(k):
  row=d[k]
  state='Absent' if not row['count'] else 'Repeated' if row['count']>1 else 'Queued' if row['queued'] else 'In chat'
  if row['leak']:state+=' + leak'
  return [row['draft'] or 'Empty',state,('Saved' if d['notes'] else 'Lost edit') if k=='final' else 'Other' if k=='other' else 'Unchecked' if k=='reopen' else 'Original']
 return [line(k) for k in steps]

modes+=['clear','replace','idle','chat']
def trial(key,m):
 d=read(Path(key+'.'+m))
 assert d['source']==read(Path(key+'.json'))['output'] and d['setup'] and not d['errors']
 return d
def present(d,m):
 if m in ('online','offline'):return sent(d)
 if m in ('clear','replace'):
  return [[d[k] or 'Empty','—',('Saved' if d['notes'] else 'Lost edit') if k=='after' else 'Original'] for k in ['initial','peer','writer','before','after']]
 return [[d[k]['text'],d[k]['range'] or 'None','Yes' if d[k]['focus'] else 'No'] for k in ['selected','returned','replaced','undo','redo']]+[[d['saved'],'Chat draft',d['draft'] or 'Empty']]
