 if inline and cue and 'Pick visible geometry.' in cue:
  revised=cue.replace('Resize reprojects grip.', 'Rebase on scroll/resize.').replace('Reproject grip on resize.', 'Rebase on scroll/resize.')
  if len(revised)>LIMIT:revised=revised.replace('Rebase on scroll/resize.','Rebase scroll/resize.')
  if len(revised)<=LIMIT:cue=revised

