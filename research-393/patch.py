from pathlib import Path
import shutil
base=Path('../research-392/fix')
d=Path('candidate');d.mkdir(exist_ok=True)
shutil.copyfile(base/'library.json',d/'library.json')
s=(base/'route.py').read_text(encoding='utf8')
start=s.index('def angular_edit(')
end=s.index('def angular_checks(',start)
new=r'''def constrained_turn(text):
 # Pair joint evidence with the edit that acts on it. A camera can coexist
 # with a movable part, so discard camera actions locally.
 axis=r'(?:axes|axis|axles?|bearings?|pins?|spindles?|shafts?|hinges?|pivots?|bolts?|hubs?|spines?|bindings?)'
 pivot=r'\b(?:about|around|along|on) (?:[\w-]+ ){0,3}'+axis+r'\b'
 degrees=r'\d+(?:\.\d+)?\s*(?:°|degrees?\b)'
 direct=r'\b(?:drag(?:s|ging)?|pull(?:s|ing)?|lift(?:s|ing)?)\b'
 command=r'\b(?:sets?|setting|adjust(?:s|ing)?|chang(?:e[sd]?|ing)|choos(?:e|ing)|controls?|edits?) (?:its |the |an? )?(?:opening|tilt|joint|hinge|fold) angle\b'
 ignore=r'\b(?:camera|photo|image|view(?:port)?|map|orbit|sun|light|spotlight|fov|canvas|timeline|dialog|window|menu|bookmark|page|settings|scrub|pan|zoom|scroll)\b'
 veto=r'\b(?:not|never|cannot|can.t|won.t|don.t|no|without|disable\w*|avoid|impossible|automatically|automatic|animation|animate\w*|tutorial|video|recording|caption|instructions?|footage|screenshot|labelled|labeled|readonly|read.only|noninteractive|view.only|static (?:scene|render|poster|image)|shows? (?:an? |the )?(?:user|operator|person|hand)|watch|machine|called|titled|label reads|chapter|slide|sliding|slope|divider|ramp gradient)\b'
 chunks=re.split(r'[.!?;\n]+(?:\s+|$)',text)
 for i,part in enumerate(chunks):
  if not part or re.search(veto,part):continue
  # Require an actual operation rather than words in a description.
  if re.search(r'\b(?:reads?|states?|says?|depicts?|shows?|tooltip|menu|logo|movie|still render|picture of|painting of|photo of)\b',part):continue
  if re.search(direct,part) and re.search(pivot,part) and not re.search(ignore,part) and re.search(r'\b(?:turns?|pivots?|swivels?|rotates?)\b',part):return True
  for clause in re.split(r',\s+|\s+(?:and|but|then)\s+',part):
   if re.search(ignore,clause):continue
   if re.search(command,clause):return True
   if re.search(r'\b(?:adjust|set|change) the angle of (?:[\w-]+ ){0,2}hinged\b',clause):return True
   if not re.search(direct,clause):continue
   if re.search(r'\b(?:pull|drag)\w* (?:[\w-]+ ){1,7}to (?:rotate|swivel|pivot) (?:the |an? |it\b)',clause):return True
   if re.search(pivot,clause) and (not re.search(r'\balong\b',clause) or re.search(r'\b(?:open|shut|fold|swing)\b',clause)):return True
   if re.search(r'\bset its angle\b',part) and re.search(degrees,' '.join(chunks[max(0,i-1):i+1])):return True
   if not re.search(r'\b(?:open|shut|close|turn|swivel|pivot|fold|tilt|rotate|swing|lift)\b',clause):continue
   for nearby in chunks[max(0,i-1):i+2]:
    if re.search(veto,nearby) or re.search(ignore,nearby):continue
    if re.search(degrees,nearby) or re.search(pivot,nearby):return True
 return False

'''
b=s[start:end].replace('  item=m[',r"""  if re.search(r'\b(?:recording of|caption instructs?|footage of|video of|instructions? for)(?: [\w-]+){0,7} $',before):continue
  item=m[""")
b=b[:b.rindex(' return False')]+' return constrained_turn(text)\n\n'
(d/'route.py').write_text(s[:start]+new+b+s[end:],encoding='utf8')
