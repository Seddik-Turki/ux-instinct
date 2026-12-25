from pathlib import Path
old=Path('../research-33')
def copy(f,*pairs):
 s=(old/f).read_text(encoding='utf8')
 for a,b in pairs:
  assert a in s,a
  s=s.replace(a,b)
 Path(f).write_text(s,encoding='utf8')
copy('review.py',("paths=[out/(stem+'-'+arm+'.html') for arm in ['control','skill']]","paths=[d/'pilot'/(stem+'-skill.html') for d in [root.parent/'research-33',root]]"))
copy('review.template.html',('Round 33','Round 34'),('round33','round34'),('instinct-33','instinct-34'),('One gets general feedback and one also gets the skill’s checks.', 'Compare 2.11.2 with 2.12 on the same draft.'),('Skill on ','2.12 on '),('trial,model,skill,','trial,model,version212,'))
copy('verify.py',("'Skill on'","'2.12 on'"))
copy('audit.py',("for arm in ['control','skill']:","for arm in ['skill']:"),(" if not df.exists():continue"," if app not in ['errata','escapement']:continue"))
copy('drift.py',("for f in sorted(out.glob('*.html')):","for f in sorted(out.glob('*-skill.html')):"),("right=out/(f.stem+str(w)+'.png')","right=out/(f.stem+str(w)+'.png')\n  previous=root.parent/'research-33'/'pilot'/(f.stem+str(w)+'.png')"),("rows.append(dict(name=name","baseline=Image.open(previous).convert('RGB')\n  prior=round(sum(max(rgb)>16 for rgb in ImageChops.difference(x,baseline).get_flattened_data())*100/(860*w),3)\n  rows.append(dict(prior=prior,name=name"))

