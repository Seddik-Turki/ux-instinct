from pathlib import Path
root=Path(__file__).resolve().parent
old=root.parent/'research-29'
s=(old/'review.py').read_text(encoding='utf8')
s=s.replace("for modelrun in [0,1]:","for modelrun in [1]:").replace("paths=[out/(stem+'-'+arm+'.html') for arm in ['control','skill']]","paths=[f/'pilot'/(stem+'-skill.html') for f in [root.parent/'research-29',root]]").replace("label=label+' · '+str(modelrun+1)","label=label")
s=s.replace('Find the lead article and accept only the second suggestion. Undo and redo. Type a word, switch articles and return. Check the text and both suggestions after each action.', 'Accept only the second suggestion. Type a word at the end of that paragraph. Press Ctrl+Z twice, then redo twice. Watch both the text and the open suggestions. Compare keyboard and button history.')
s=s.replace(" assert records"," assert records")
(root/'review.py').write_text(s,encoding='utf8')
t=(old/'review.template.html').read_text(encoding='utf8').replace('Round 29','Round 30').replace('round29','round30').replace('ux-instinct-29','ux-instinct-30').replace('One gets general feedback and one also gets the skill’s checks.', 'Both use the skill. Compare 2.10.6 with 2.11 on the same task.').replace('Skill on ','2.11 on ').replace('trial,model,skill,','trial,model,version211,')
(root/'review.template.html').write_text(t,encoding='utf8')
v=(old/'validate.py').read_text(encoding='utf8').replace("'Skill on'","'2.11 on'")
(root/'validate.py').write_text(v,encoding='utf8')

