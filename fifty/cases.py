"""Three isolated browser probes per topic. First is the requested feature."""
cases={}
def add(k,task,html,*tests):
 assert k not in cases and len(tests)==3
 cases[k]=dict(task=task,html=html,tests=tests)
field='<input id=q>'
def btn(k,t):return f'<button id={k}>{t}</button>'
out='<output id=o></output>'
add('navigation','Build a filterable record list. Filter rows by substring on input.',field+'<ul><li id=a>Apple</li><li id=b>Pear</li></ul>',
 'q=Pear|?hidden(a)&&!hidden(b)','q=Pear|?location.search.includes("Pear")','q=Pear|q=|?!hidden(a)&&!hidden(b)')
add('edits','Build an editing form for records A and B. Load their saved notes on switch. Start on A. Save updates the active record.',btn('a','A')+btn('b','B')+'<textarea id=q></textarea>'+btn('s','Save'),
 'q=One|s|b|a|?q.value=="One"','q=One|b|a|?q.value=="One"','q=One|b|?q.value==""')
add('media','Finish this media viewer. The button toggles fullscreen on #v. Keep the caption editable.','<div id=v tabindex=0>Movie</div>'+btn('a','Fullscreen')+field,
 'a|?document.fullscreenElement===v','@v|:f|?document.fullscreenElement===v','@q|:f|?!document.fullscreenElement&&q.value=="f"')
add('chat','Implement a chat composer. Send appends the text as a list item then clears the field.','<textarea id=q></textarea>'+btn('a','Send')+'<ul id=o></ul>',
 'q=Hi|a|?o.textContent.trim()=="Hi"&&!q.value','q=Hi|:Enter|?o.textContent.trim()=="Hi"&&!q.value','q=Hi|!q.dispatchEvent(new KeyboardEvent("keydown",{key:"Enter",isComposing:true,bubbles:true}))|?!o.textContent&&q.value=="Hi"')
add('dialog','Wire the modal dialog open and close buttons.',btn('a','Open')+'<div id=d role=dialog aria-modal=true hidden>'+btn('b','Close')+'</div>',
 'a|?!hidden(d)|b|?hidden(d)','a|:Escape|?hidden(d)&&focusIs(a)','a|@b|:Tab|?d.contains(document.activeElement)')
add('tabs','Implement horizontal tabs with automatic activation. Show the panel for the selected tab.','<div role=tablist>'+''.join(f'<button role=tab id={x} aria-controls=p{x} aria-selected="{str(x=="a").lower()}" {"disabled" if x=="b" else ""}>{x}</button>' for x in 'abc')+'</div><div role=tabpanel id=pa>A</div><div role=tabpanel id=pc hidden>C</div>',
 'c|?hidden(pa)&&!hidden(pc)','@a|:ArrowRight|?focusIs(c)&&!hidden(pc)','@c|:Home|?focusIs(a)&&!hidden(pa)')
add('suggestions','Build autocomplete. Filter Paris and Prague by prefix and show li results. Selecting a suggestion fills the field and closes the list.',field+'<ul id=o></ul>',
 'q=Par|~400|%#o li|?q.value=="Paris"','q=Par|~400|:ArrowDown|:Enter|?q.value=="Paris"','q=Par|~400|:Escape|?q.value=="Par"&&(!o.children.length||hidden(o)||hidden(o.firstElementChild))')
add('upload','Implement file upload. On each change append one li with the selected file name. No network.','<input type=file id=q><ul id=o></ul>',
 '$q|?o.textContent.includes("demo.txt")','$q|?q.value==""','$q|$q|?o.children.length==2')
add('sortable','Build a sortable list. The buttons move B up or down one place. Keep the elements.','<ul id=o><li id=x>A</li><li id=y>B'+btn('a','Up')+btn('b','Down')+'</li><li id=z>C</li></ul>',
 'a|?o.firstElementChild===y','@a|:Enter|?o.firstElementChild===y&&y.contains(document.activeElement)','a|:Enter|?o.firstElementChild===y')
add('gallery','Create a carousel with three slides. Display the current slide number 1–3 in #o and wrap. Start on 1.','<section id=v tabindex=0>'+btn('a','Previous')+out+btn('b','Next')+field+'</section>',
 'b|?o.textContent.trim()=="2"','@v|:ArrowLeft|?o.textContent.trim()=="3"','@q|:ArrowRight|?o.textContent.trim()=="1"')
add('calendar','Create a date picker. Open shows a grid of the three supplied days starting at day 1. Clicking a day sets #q to the day number and closes.','<input id=q readonly value=1>'+btn('a','Open')+'<div id=d hidden>'+btn('x','1')+btn('y','2')+btn('z','3')+'</div>',
 'a|y|?q.value=="2"&&hidden(d)','a|@x|:ArrowRight|?focusIs(y)&&q.value=="1"','a|@y|:Escape|?q.value=="1"&&hidden(d)&&focusIs(a)')
add('checkout','Wire shopping cart quantity buttons. Start with one unit at $5. Display numeric quantity in #q and numeric total in #o. Minimum one.','<span id=q>1</span>'+btn('a','Minus')+btn('b','Plus')+out,
 'b|?q.textContent=="2"&&+o.textContent==10','b|reload|?q.textContent=="2"&&+o.textContent==10','!a.click()|?+q.textContent==1&&+o.textContent==5')
add('menu','Build an action menu. Toggle with Actions and close when a command is selected.',btn('a','Actions')+'<div id=d role=menu hidden><button id=b role=menuitem>Copy</button><button id=c role=menuitem>Edit</button></div>',
 'a|?!hidden(d)|b|?hidden(d)','a|@b|:ArrowDown|?focusIs(c)','a|@b|:Escape|?hidden(d)&&focusIs(a)')
add('zoom','Implement an interactive map with a zoom button. Display numeric zoom 1 to 3 in #o, starting at 1. Permit wheel zoom inside the map.','<div id=v tabindex=0>Map</div>'+btn('a','Zoom in')+out,
 'a|?+o.textContent==2','!v.dispatchEvent(new WheelEvent("wheel",{deltaY:-120,bubbles:true,cancelable:true}))|?+o.textContent==1','a|a|!a.click()|?+o.textContent==3')
add('toast','Wire the toast. Show the message on click and automatically hide it after 600 ms.',btn('a','Save')+'<div id=d hidden>Saved</div>',
 'a|?!hidden(d)|~800|?hidden(d)','a|^d|~800|?!hidden(d)','a|?focusIs(a)')
add('auth','Build a login form. Clicking Continue displays welcome in #o when both fields contain text. Use only local demo values.','<form><input type=email id=q><input type=password id=p>'+btn('a','Continue')+out+'</form>',
 'q=a@b.co|p=test|a|?/welcome/i.test(o.textContent)','?["username","email"].includes(q.autocomplete)&&p.autocomplete=="current-password"','p=test|a|?!/welcome/i.test(o.textContent)&&!localStorage.length')

