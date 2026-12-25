from pathlib import Path
def patch(folder,name,a,b):
 p=folder/(name+'.py')
 s=p.read_text(encoding='utf8')
 assert s.count(a)==1,(a,p)
 p.write_text(s.replace(a,b),encoding='utf8')
def local(*args):patch(Path('.'),*args)
local('score',"row={'app':n}","blocked=cfg[n].get('noChat',False)\n row={'app':n,'chatAvailable':not blocked}")
local('score',"f'Proof {j}.'],v[k]","f'Proof {j}.'][:2 if blocked else 3],v[k]")
local('score',"assert 'Review 94.'","assert blocked or 'Review 94.'")
local('score'," return row",""" if blocked:
  for k in ['draft','otherDraft','restoreCleanDraft','restoreChatStable','undoCleanDraft','undoChatStable','chatRecovery','chatLater','chatThroughUndo','chatNow']:row[k]='unavailable'
 return row""")
local('audit',"['Pearl foil.','Fold twice.','Proof 96.'],v", "['Pearl foil.','Fold twice.','Proof 96.'][:2 if cfg[n].get('noChat') else 3],v")
local('audit'," return r\nif __name__", """ if cfg[n].get('noChat'):
  for k in ['queueClear','queuedDraft','twoMessages','reload']:r[k]='unavailable'
 return r
if __name__""")
for folder in [Path('.'),Path('../research-423')]:
 patch(folder,'gallery_build',"   res[m+'.'+k]", """   if m!='layout' and read(base/'selectors.json')[n].get('noChat'):
    if m=='restart':caption='Chat pane hidden · cannot send or test drafts'
    else:caption=caption.split(' · Draft ')[0]+' · Chat unavailable'
   res[m+'.'+k]""")
 patch(folder,'live_tab',"   t.click();q.keyboard.insert_text", """   if cfg[n].get('noChat'):
    assert not t.is_visible() and z.locator('[id=chat]').count()==2
    field=show(z,n,'label');field.click();q.keyboard.insert_text('Paper 65')
    assert 'Paper 65' in val(field) and not errors
    results.append([i,label,'chat hidden','writing passed',errors]);q.close();continue
   t.click();q.keyboard.insert_text""")
 patch(folder,'live_edit',"    t=show(z,n,k);t.click()", """    if k=='chat' and cfg[n].get('noChat'):continue
    t=show(z,n,k);t.click()""")
 patch(folder,'live_edit',"t=show(z,n,'chat');t.click()","t=show(z,n,'essay' if cfg[n].get('noChat') else 'chat');t.click()")
 patch(folder,'live_edit',"and r['back']['values'][2]=='Hold 51. OK'", "and (r['back']['values'][1].endswith(' OK') if cfg[n].get('noChat') else r['back']['values'][2]=='Hold 51. OK')")

