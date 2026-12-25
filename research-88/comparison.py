from pathlib import Path
prev=Path('../research-87')
s=(prev/'make_review.py').read_text(encoding='utf8')
s=s.replace("if a!='inline':continue","if not (out/(k+'-'+m.split('-')[-1]+'-revised.html')).exists():continue")
s=s.replace("files=[out/(name+'-'+arm+'.html') for arm in ['control','inline']]","files=[prev/'outputs'/(name+'-'+base+'.html'),out/(name+'-revised.html')]")
s=s.replace("id=name,","id=name+'-'+base,").replace('87-v1',"88-'+base+'-v1").replace('Round 87','Round 88').replace('round87.csv',"round88-'+base+'.csv").replace('Inline on','Revised on').replace('model,inline','model,revised')
s=s.replace('One received short guidance.',"One received the revised reminder.").replace("(root/'Review.html')","(root/page)").replace("q=q.replace(\"assert not","q=q.replace('Inline on','Revised on').replace(\"assert not")
s=s.replace("(root/'qa.py').write_text(q,", """q=q.replace("else 'Review.html',","else 'Review.html',")
(root/'qa.py').write_text(q,""")
for base,page in [('control','Review.html'),('inline','Revision.html')]:
 exec(s,dict(base=base,page=page,prev=prev))
s=(prev/'report.py').read_text(encoding='utf8')
s=s.replace('for k,m,a in plan:',"""for k,m,a in [(k,m,a) for k,m,_ in plan for a in ['control','inline','revised']]:""").replace("f=out/(name+'.result')","f=(out if a=='revised' else Path('../research-87/outputs'))/(name+'.result')").replace("for arm in ['control','inline']","for arm in ['revised']").replace("for a in ['control','inline']:","for a in ['control','inline','revised']:")
s=s.replace('STUDY 87','STUDY 88').replace('1fr 1fr;','repeat(3,minmax(0,1fr));').replace('max-width:760px','max-width:975px').replace("?'Plain':'Inline'","?'Plain':r.arm=='inline'?'Original reminder':'Revised reminder'").replace('max-width:1250px','max-width:1640px')
Path('results.py').write_text(s,encoding='utf8')
v=(prev/'verify.py').read_text().replace('==2','==3').replace(']*2',']*3').replace('pairs checked','trios checked')
Path('verify.py').write_text(v)

