"""Rebuild the two identical catalogs and examples from the frozen 2.6 release."""
import json
from pathlib import Path
root=Path(__file__).resolve().parent
old=root.parent/'evidence-first/release'
out=root/'release'
a=json.loads((old/'package/library.json').read_text(encoding='utf8'))
requests=json.loads((old/'requests.json').read_text(encoding='utf8'))
index={row['id']:row for row in a}
index['edits']['pattern']=index['edits']['pattern'].replace('|dashboard|','|editable dashboard|')
index['navigation']['pattern']=index['navigation']['pattern'].replace('|dashboard|','|dashboard filters|')
index['charts']['pattern']+=r'|sparklines?|trend lines?|analytics (?:overview|workspace|screen)|graphs? of (?:sales|revenue|traffic)|kpi (?:cards?|tiles?)'
index['charts']['text']='Name each chart and its scope. Support both overview and exact lookup without hover or color alone. Keep units, values and summary in sync with filters. Distinguish zero from missing. While refreshing, label stale results and ignore late responses.'
index['charts']['extra']='Test by keyboard and touch. Inspect a second point, dismiss it, then leave the chart. Preserve page scrolling and an exit path. Avoid hundreds of tab stops.'
index['table']['pattern']+=r'|sort(?:able|ing)? (?:the )?(?:data|sales|orders?|inventory|results?) table|sort (?:by|on) (?:price|quantity|revenue|date|amount)'
index['table']['extra']='Preserve the active sort and stable row IDs on refresh. Sort raw values, with a consistent missing-value policy. Do not conflate a missing amount and zero.'
index['grid']['extra']='For virtual rows, move logical focus by record and column before scrolling them into view. After recycling the visible cells, verify the focused value still belongs to the announced headers.'
def add(key,pattern,rule,example):
    a.append(dict(id=key,pattern=pattern,text=rule))
    requests[key]=example
add('cellcontext',r'(?:(?:data|results?|comparison|financial|sales|pricing|wide|responsive|scrollable|numeric|report|pivot|sortable|inventory|orders?|metrics?|performance|specifications?|transaction|transactions) )tables?|tables? (?:of|with) (?:sales|prices|metrics|numbers|statistics|measurements|transactions|grouped headers)|(?:grouped|multi.level) (?:column )?headers',
    'For a read-only table use native semantics. Associate the table with its title and each value with its row, column, group and unit. Check the last cell after horizontal scroll and at phone width. Keep labels with values when stacking. Avoid grid key handling on ordinary tables.',
    'Build a responsive sales table by region.')
add('linkscope',r'cross[ -]?filter(?:ing|s|ed)?|linked (?:views?|charts?|plots?|tables?|selections?)|coordinated (?:views?|charts?)|brushing and linking|drill[ -]?down|(?:click|select|tap)(?:ing)? (?:on )?(?:a |the )?(?:bar|segment|data point|chart point) (?:to |should )?(?:show|filter|update|open)s?',
    'Separate hover preview from committed selection. Match linked views by stable keys, not displayed row position. Keep the active slice apparent. Apply it to all dependent values together. Clear only that selection, preserving other filters. Sort a linked table before repeating the action.',
    'Build a sales dashboard where clicking a bar filters the orders table.')
add('observations',r'missing (?:observations?|readings?|samples?|data points?|values?|measurements?)|(?:sparse|incomplete|gappy|irregular|sensor) (?:series|data|measurements?|readings?)|gaps? in (?:the |a )?(?:data|chart|graph|series)|time[ -]series|sensor (?:dashboard|history|trends?)|telemetry (?:charts?|dashboard)',
    'Try measured zero, absent, estimated and still loading in the same series. Preserve time spacing. Avoid silently joining gaps or counting missing as zero. Reflect the same provenance in detail, summary and export. For an empty slice avoid a fabricated average.',
    'Make a sensor dashboard with temperature readings.')
add('forecast',r'forecast (?:bands?|charts?|plots?|dashboard|graph|intervals?|visuali[sz]ation)|(?:confidence|prediction|credible|uncertainty) (?:intervals?|bands?)|error bars?|projected (?:revenue|sales|growth)|actuals? (?:vs\.?|versus|and) (?:forecast|predicted|projected)',
    'Distinguish observed and projected periods. If bounds exist, expose estimate, lower and upper values with units and the supplied interval meaning. Never invent a confidence level. Check the last actual and first forecast after changing dates. Exclude future estimates from actual totals.',
    'Build a forecast chart for monthly demand.')
add('panelcompare',r'small multiples|(?:compare|comparing) (?:monthly |weekly |daily )?(?:trends?|time series|sales trends?)|(?:side.by.side|synchronized|faceted) (?:charts?|plots?|graphs?)|(?:trend|period) comparison|year.over.year|month.over.month|week.over.week',
    'Align the intended comparison by period and unit. Flag partial periods and independent scales. When comparing points use the same timestamp, not the same array index. Preserve the chosen series on resize. Check the comparison without requiring users to remember a previous animation frame.',
    'Build small multiples comparing weekly trends across regions.')
add('insight',r'(?:dashboard|analytics|metric|sales|chart|revenue|performance) (?:summar(?:y|ies)|insights?|narrative)|(?:ai|generated|automatic) (?:insights?|chart descriptions?|dashboard summaries)|summari[sz]e (?:the )?(?:chart|dashboard) (?:on|in|after|when)',
    'Bind the narrative to the same filters, time window, precision and response version as the values. Separate observed change from speculation. For a zero baseline avoid infinite growth. Change filters twice and confirm the old explanation cannot appear over the new result.',
    'Create a dashboard summary of changes since last month.')
for folder in [out/'package',out/'ux-instinct/scripts']:
    (folder/'library.json').write_text(json.dumps(a,ensure_ascii=False,indent=2)+'\n',encoding='utf8')
    s=(old/'package/route.py').read_text(encoding='utf8').replace("'productdetail','consent'","'productdetail','consent','charts','cellcontext','linkscope','observations','forecast','panelcompare','insight'")
    s=s.replace(" priority={'bulk'",''' if worklist and not has(r'wide|responsive|grouped headers|scrollable|multi.level',text):
  hits=[x for x in hits if x[3]!='cellcontext']
 priority={'bulk' ''').replace("'bulk' :","'bulk':")
    s=s.replace(" else:hits.sort()\n scene=",''' else:
  # Specific analytical work can otherwise be crowded out by broad app nouns.
  specific={'linkscope','observations','forecast','panelcompare','insight','cellcontext'}
  hits.sort(key=lambda x:(0 if x[3] in specific else 2 if x[3] in {'navigation','charts'} else 1,x))
 scene=''')
    (folder/'route.py').write_text(s,encoding='utf8')
(out/'requests.json').write_text(json.dumps(requests,ensure_ascii=False,indent=2)+'\n',encoding='utf8')
for name in ['test_router.py','test_evidence.py','INSTALL.md','SOURCES.md']:
    s=(old/name).read_text(encoding='utf8').replace('),73)', '),79)').replace('73 topics','79 topics').replace('v2.6 design-first candidate','v2.7 design-first candidate')
    if name=='SOURCES.md':
        s=s.replace('79 topics','79 topics\n\n[Research update for 2.7](ux-instinct/references/analytics.md) links 13 study abstracts and four product guides to analytical tasks.')
    (out/name).write_text(s,encoding='utf8')
print(len(a),len(requests))
