from pathlib import Path as P
import json
for n in ('probes','detail'):
 p=P(n+'.py')
 s=p.read_text(encoding='utf-8-sig').replace("and mail.first.is_editable():","and mail.first.is_editable() and not mail.first.input_value():").replace('import both|upload both','import synthetic|import demo|import both|upload both').replace('import.*(both|all','import.*(synthetic|demo|both|all')
 s=s.replace("  click('add to|add bench|add ash|add item')","  if not button('add to|add bench|add ash|add item|add.*cart|add.*bag').count():return result(None,'No matching cart control on the available surface. '+text()[:290])\n  click('add to|add bench|add ash|add item|add.*cart|add.*bag')")
 s=s.replace('p.set_default_timeout(750)','p.set_default_timeout(1600)').replace('p.set_default_timeout(950)','p.set_default_timeout(1600)')
 p.write_text(s,encoding='utf8')

