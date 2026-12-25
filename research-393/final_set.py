from cases2 import evaluate
pos=[
 'A drafting kit. Drag the movable jaw about its pin.',
 'Lift the grille by dragging it upward. Travel is limited to 75°.',
 'The adjustable awning lets a visitor choose the tilt angle.',
 'Allow staff to rotate the wheel by pulling on the outer edge. It stops at 240 degrees.',
 'Set the opening angle of the folding ruler.',
 'Drag the hatch to swing it open around its rear hinge.',
 'The desk folds by 90°. Pull the front edge to open it.',
 'Move the lever around its hub by dragging the knob.',
 'The user may drag the silver bar to pivot the boom.',
 'Turn the iris by dragging its brass ring. It has a 50 degree range.',
 'Adjust the outer shield by dragging its edge around the hinge.',
 'The book opens through 135 degrees. Pull the flap open to inspect the endpaper.']
neg=[
 'The wheel rotates through 90 degrees. Drag the camera to turn the view.',
 'Drag the guide along a shaft to locate a retaining ring.',
 'The specification states: adjust the tilt angle. No editing is possible.',
 'A still render of the operator pulling a handle around a pivot.',
 'Do not adjust the fold angle.',
 'An image of a hand about to pull the screen down around the spindle.',
 'Open a tooltip by dragging a badge. It is 40 degrees outside.',
 'A diagram shows a slider labelled “Set the opening angle”.',
 'The engineer can drag a camera around a hinge.',
 'A flat logo that reads “Adjust the tilt angle”.',
 'A movie of an operator dragging a lever around its pivot.',
 'Rotate only the camera, leaving the crank at 90 degrees.']
evaluate('final-set',pos,neg)
