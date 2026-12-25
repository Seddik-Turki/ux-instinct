from pathlib import Path
p=Path('build.py')
s=p.read_text()
s=s.replace('Commit a change once on owner release.', 'Owner release commits a change as one scene undo step.')
s=s.replace("  passive=objects",r"""  actors=r'(?:users?|visitors?|artists?|designers?|people|staff|directors?|players?|crews?|shoppers?|editors?|you)'
  passive=objects""")
s=s.replace("  direct=r'(?:draggable|movable|repositionable|slides|drags|moves|repositions|rearranges|rotates) (?:the |a |an |selected )?'+objects",r"""  direct=r'(?:(?:draggable|movable|repositionable) |(?:'+actors+r' (?:slides|drags|moves|repositions|rearranges|rotates) |'+moving+r' each of )(?:the |a |an |selected ){0,2})'+objects
  automatic=r'(?:automatically|by (?:a |the )?(?:script|timer|system)|on load|without user input)'
  if has(automatic,text) and not has(actors+r' (?:can |may )?'+moving,text):
   passive=r'(?!)'""")
s=s.replace(" sub(k,'Escape reverts", """ sub(k," pending=r'(?:replies|messages?|posts?)", " pending=r'(?:(?:holds?|queues?) (?:replies|messages?|posts?) (?:until|till|for)|(?:replies|messages?|posts?)")
 sub(k,"are held) (?:until|for|till)'","are held) (?:until|for|till))'")
 sub(k,'Escape reverts""")
p.write_text(s)

