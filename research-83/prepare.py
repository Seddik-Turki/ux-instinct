from pathlib import Path
old=Path('../research-82')
def get(f):return f.read_text(encoding='utf8')
s=get(old/'gallery.py')
s=s.replace(" for m in models:", " for other in ['guided','control']:\n  for m in models:")
a=s.index("  name='folio-")
b=s.index(" assert len(records)")
s=s[:a]+''.join(' '+line+'\n' for line in s[a:b].splitlines())+s[b:]
s=s.replace("fs=[out/(name+'-'+a+'.html') for a in ['control','guided']]","fs=[root.parent/'research-82/outputs'/(name+'-'+other+'.html'),out/(name+'-inline.html')]")
s=s.replace("dict(id=name,model=m,label='Quire · '+str(len(records)+1)", "dict(id=name+'-'+other,model=m,label='Quire · '+str(len(records)+1)")
s=s.replace("len(records)==2","len(records)==4").replace("'82-'+page","'83-'+page").replace('Round 82','Round 83').replace('round82-','round83-')
s=s.replace('The candidate used automatic project guidance through an adapter.', 'The candidate received inline guidance. The other side used a deferred command in pairs 1–2 and the brief alone in pairs 3–4. Designs repeat.')
s=s.replace("check(b,w,page,2)","check(b,w,page,4)")
s=s.replace("r=read(out/(k+'.restored'))","""name,other,slot=k.rsplit('-',2)
   src=out/(name+'-inline.restored') if slot=='guided' else root.parent/'research-82/outputs'/(name+'-'+other+'.restored')
   r=read(src)""")
Path('gallery.py').write_text(s,encoding='utf8')
p=get(old/'pack.py')
p=p.replace('for k,m,a in plan:',"""for k,m,a in [('folio',m,a) for m in models for a in ['control','guided','inline']]:
 folder=out if a=='inline' else root.parent/'research-82/outputs'""").replace(" f=out/f'"," f=folder/f'").replace("rows.append(row)","""row['cached']=sum(u['cached_input_tokens'] for u in meta['usage'])
 row['uncached']=row['inputTokens']-row['cached']
 rows.append(row)""").replace("'*guided.json'","'*inline.json'").replace('Quire-82','Quire-83').replace("['Review.html'","['deferred.txt','Review.html'")
Path('pack.py').write_text(p,encoding='utf8')
Path('deferred.txt').write_bytes((old/'context.txt').read_bytes())
