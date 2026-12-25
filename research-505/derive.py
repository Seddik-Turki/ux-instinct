from pathlib import Path
src=Path('../research-502')
for k in ['ballot.py','verify.py','layout.py','publish.py']:
 s=(src/k).read_text(encoding='utf8').replace('502','505').replace('show2-astra-nudge','show1-astra-nudge').replace('Reading messages','Reading space')
 if k=='layout.py':
  s=s.replace('#jump','#newBottom').replace('#feed','#thread').replace('widths=[390,680,1280]','widths=[320,390,680,820,1280]')
  s=s[:s.index(' return s.replace')]+""" btn=next(line for line in s.splitlines() if 'id="newBottom"' in line)
 hint='<div class="compose-hint">'
 assert s.count(btn)==s.count(hint)==1
 css='.compose-hint{flex-wrap:wrap;row-gap:4px}.compose-hint .new-bottom{position:static;transform:none;flex:none;min-height:30px;margin:-7px 0;padding:0 6px;border:0;box-shadow:none;background:transparent;color:var(--ink,#333);font-weight:600}.new-bottom:hover{text-decoration:underline}.compose-hint .new-bottom:not([hidden]){display:inline-flex;align-items:center;gap:4px}.compose-hint>span:last-child{order:1}.compose-hint .new-bottom{order:2}@media(max-width:360px){.compose-hint{gap:4px}.compose-hint .new-bottom{padding:0 1px;font-size:11px}}'
 return s.replace(btn,'').replace(hint,hint+btn).replace('</style>',css+'</style>')
"""+s[s.index('def version'):]
 Path(k).write_text(s,encoding='utf8')

