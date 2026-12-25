def adapt(f,s):
 # The opaque preview can report a zero-size scene on its first layout.
 # Let the app's existing ResizeObserver initialize it when visible.
 if f.stem=='show1-astra-prior':
  token='\nrenderer.draw();\nif(typeof ResizeObserver'
  assert s.count(token)==1
  s=s.replace(token,'\nif(projection)renderer.draw();\nif(typeof ResizeObserver')
 return s
