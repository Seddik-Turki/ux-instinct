from pathlib import Path
base=Path('../research-101')
for f in ['review.py','qa.py','ballot_test.py']:
 s=(base/f).read_text(encoding='utf8').replace('101','106').replace('durable','recoverable').replace('bound','durable')
 if f=='review.py':
  s=s[:s.index('modes=')]+"""modes={'fresh':'Fresh start','restore':'Reopen after restore','click':'Send · two tabs','restart':'Reopen two drafts'}
"""+s[s.index('def pairs'):]
  s=s[:s.index(' folder=')]+""" folder=work
 if not f.stem.endswith('recoverable'):
  folder=work.parent/'research-105' if case=='restore' else recent if case=='click' and f.stem.endswith('control') else last
 return read(folder/'outputs'/(f.stem+'.'+case))
"""+s[s.index('def build'):]
  s=s[:s.index('  task=')]+"""  task='In Reopen after restore, look for Opal 942 in Moon Hotel chat. The notes should show an older version. Can you find the newer text beginning with Saffron 681 in version history? If the app only offered previews, the notes still begin with Saffron. Try your own edit and restore on Fresh start, then undo. In Send, look for one sent Saffron and an unsent Opal. In Reopen two drafts, look for Saffron in Moon Hotel and Opal in Glass Garden.'
"""+s[s.index('  records.append'):]
  s=s.replace('Confirmed text snapshots were taken while the cursor was still in the field.','Restore shows the reopened document. Undo history can be tested on a live edit.')
 if f=='qa.py':
  s=s.replace("('click','key')","('click','key','restore')")
  s=s.replace("       if mode in ('restart','clear'):", """       if mode=='restore':
        from history import inspect
        texts=inspect(frame,selected.stem)
        assert [v[:32] for v in texts]==read(work/'outputs'/(selected.stem+'.history'))['previews'],(selected.stem,width,[v[:32] for v in texts])
       if mode in ('restart','clear'):""")
  s=s.replace("        texts=inspect(frame,selected.stem)","        texts=inspect(Adapter(frame,p),selected.stem)").replace('page=sys.argv[1]',"""class Adapter:
 def __init__(self,frame,page):
  self.locator=frame.locator
  self.wait_for_timeout=page.wait_for_timeout
  self.select_option=lambda sel,**kw:frame.locator(sel).select_option(**kw)
page=sys.argv[1]""")
 Path(f).write_text(s,encoding='utf8')
