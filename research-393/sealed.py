from cases2 import evaluate
p=['Unfold the wrist rest by dragging the lip around the fixed hinge.',
'Adjust the opening angle of a jewelry case.',
'Drag the lid to open the thermos. It goes from 0 to 110 degrees.',
'Pull the long lever around its axle.',
'The music box lid swings 105 degrees. Drag the lid upward to open it.',
'The reader can set the fold angle of a map.',
'Set the tilt angle to change the pitch of the playing surface.',
'The painter can open the palette by dragging the top half around its pin.',
'The sunshade tilts to 70°. Pull the cord to tilt it.',
'Drag the guard to adjust how far it swings. Maximum travel 55 degrees.']
n=['Set the tilt angle of the virtual camera.',
'Drag the envelope to open a letter. The stamp is rotated 15 degrees.',
'View a film of an operator pulling a lever around its axle.',
'Show a diagram with the words “Set the joint angle”.',
'The operator is forbidden to drag the guard around the pin.',
'A slider moves a weight along a shaft.',
'Drag the viewpoint around the hinge.',
'An illustration showing the crew pulling a lever around its axle.',
'Enter a title and upload a cover image. Let users turn the page.',
'Users can drag tiles along the axis to sort them.']
evaluate('sealed',p,n)
