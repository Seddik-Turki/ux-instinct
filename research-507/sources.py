from index import *
from urllib.parse import urlsplit
items=[
('_components/typography/typography.md','Reading order','Look at the shape of the whole page before reading individual labels. Check the type hierarchy and line breaks at the same viewport.'),
('_components/button/guidance/usability.md','Action emphasis','After adding shortcuts or recovery, can you still pick out the primary action? Avoid turning each interaction rule into a visible button.'),
('_components/text-input/guidance/usability.md','Composers','Check how the message area grows after several lines of text. Essential labels must still make sense after typing.'),
('_components/modal/guidance/usability.md','Interruptions','Avoid surprising the user with an unsolicited dialog. Check that a triggered dialog fits its content.'),
('_components/table/guidance/when-to-consider-something-else.md','Data density','Check whether long prose is trapped in narrow cells and whether the columns really support comparison.'),
('pages/design-tokens/spacing-units.md','Spacing','Reuse the project spacing scale. Check gaps around new feedback at small and large text sizes.'),
('/toolbar/toolbar-pattern.md','Toolbars','Where related controls already form a toolbar, keep its keyboard navigation and visual grouping aligned.'),
('/components/service-navigation/README.md','Orientation','Keep the identity of the current service visible alongside navigation. This source is a component example.'),
('/Ribbon.md','Alternate access','When a ribbon collapses, verify an existing route to its actions. A tooltip alone cannot expose the command on touch.'),
('/Sidebar.md','Small screens','Check that reopening the side panel remains discoverable on touch.'),
('/docs/user-manual/user-interface/safe-area.md','Full screen','Test edge controls against phone cutouts and system gesture areas.'),
('/docs/user-manual/user-interface/layout-groups.md','Responsive controls','Check how related controls wrap as width changes. Preserve order and reachability.'),
('/page-layout.md','Commerce','Compare the header, core content and secondary regions before adding an action. Preserve the intended column structure.'),
('/accessibility-and-appearance.md','Appearance modes','If a theme toggle exists, inspect the same content in each mode before signing off on legibility.')]
rows=json.load(open('index.json'));out=['# Visual review evidence','', 'Local archive sample. Each link identifies the repository revision stored in the archive. The questions below are project interpretations. Product behavior is an example, not a requirement for every app.','']
proof=[]
for path,label,note in items:
 hits=[r for r in rows if r['url'].endswith(path) and r['state']=='candidate']
 if len(hits)!=1:print(path,len(hits));continue
 r=hits[0];assert re.search('/blob/[a-f0-9]{40}/',r['url'])
 out+=['## '+label,'',note+' ['+r['repo']+']('+r['url']+')','']
 proof.append(dict(**r,question=note))
print('selected',len(proof))
Path('sources.md').write_text('\n'.join(out),encoding='utf8')
Path('citations.json').write_text(json.dumps(proof,indent=2))
