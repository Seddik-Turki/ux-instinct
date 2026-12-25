from pathlib import Path
def edit(k,*pairs):
 p=Path(k);s=p.read_text(encoding='utf8')
 for a,b in pairs:
  assert a in s
  s=s.replace(a,b)
 p.write_text(s,encoding='utf8')
steps=dict(enqueued='Send offline',reconnect1='Reconnect once',reconnect2='Reconnect twice',checkReload='Reopen draft',repeatMessage='Repeat intentionally')
for k in ['compare.py','steps_test.py']:edit(k,("'onlineAgain', 'written'","'onlineAgain', "+repr(list(steps))[1:-1]+", 'written'"))
edit('visual.html',('<optgroup label="Edit and chat">','<optgroup label="Two reconnects">'+''.join(f'<option value="{k}">{v}</option>' for k,v in steps.items())+'</optgroup><optgroup label="Edit and chat">'))
edit('check.py',(' return out\n',""" data=readv(f,'delivery')
 for k in ['enqueued','reconnect1','reconnect2','checkReload','repeatMessage']:
  v=data[k]
  out[k]='Copies in conversation '+str(v['count'])+'. '+('Later draft present.' if v['draft']=='Agate 236' else 'Composer empty.' if not v['draft'] else 'Draft changed.')
 return out
"""))
edit('audit.py',('17 if editor','22 if editor'),('272 if editor','352 if editor'),("  x=readv(f,'switch')","""  v=readv(f,'delivery')
  def pending(k):return bool(re.search(r'queued|pending|in outbox|waiting|unsent',json.dumps(v[k]['status']),re.I))
  r.update(single=v['single'],laterStayed=v['kept'],repeat=v['repeat'],queueCleared=pending('enqueued') and not pending('reconnect2'))
  x=readv(f,'switch')"""))

