from cases import *
def row(role):
 return ''.join(f'<button id={x} role={role} {"disabled" if x=="b" else ""}>{x}</button>' for x in 'abc')
def group(role,item):return f'<div role={role}>'+row(item)+'</div>'
def toggle(id,attr,role):
 add(id,'Implement a custom '+id+' control toggled on click.',f'<div id=a tabindex=0 role={role} {attr}=false>Power</div>',
 'a|?a.getAttribute("'+attr+'")=="true"','@a|:Space|?a.getAttribute("'+attr+'")=="true"','a|a|?a.getAttribute("'+attr+'")=="false"')
add('accordion','Implement this accordion with independent sections. Toggle panels on header click.','<h3>'+btn('a','A')+'</h3><div id=x hidden>X</div><h3>'+btn('b','B')+'</h3><div id=y hidden>Y</div>',
 'a|?!hidden(x)','a|?a.ariaExpanded=="true"&&a.getAttribute("aria-controls")=="x"','a|b|?!hidden(x)&&!hidden(y)')
add('checkbox','Wire the select all checkbox to select and deselect both items.','<input id=a type=checkbox>All<input id=b type=checkbox>B<input id=c type=checkbox>C',
 'a|?b.checked&&c.checked','b|?a.indeterminate&&!a.checked','b|c|?a.checked&&!a.indeterminate')
add('radio','Implement a radio group. Click an enabled option to set its aria-checked exclusively.',group('radiogroup','radio'),
 'c|?c.ariaChecked=="true"','a|:ArrowRight|?focusIs(c)&&c.ariaChecked=="true"','c|:ArrowRight|?focusIs(a)&&a.ariaChecked=="true"')
toggle('switch','aria-checked','switch')
def level(id,name,role,up,down):
 add(id,'Build a custom '+name+'. The plus button increases aria-valuenow by one within the range. Keep #v focusable.',f'<div id=v tabindex=0 role={role} aria-valuemin=1 aria-valuemax=3 aria-valuenow=2>Level</div>'+btn('a','Plus'),
 'a|?v.ariaValueNow=="3"','@v|:'+up+'|?v.ariaValueNow=="3"','@v|:'+down+'|:'+down+'|?v.ariaValueNow=="1"')
level('slider','slider','slider','End','ArrowLeft')
level('spinbutton','spinbutton','spinbutton','ArrowUp','ArrowDown')
add('tree','Implement this tree view. Click the parent label to show or hide its children.','<div role=tree><div id=a role=treeitem tabindex=0 aria-expanded=false>Parent<div id=d role=group hidden><div role=treeitem id=b tabindex=-1>Child</div></div></div></div>',
 'a|?!hidden(d)','@a|:ArrowRight|:ArrowRight|?focusIs(b)','a|@b|:ArrowLeft|?focusIs(a)&&!hidden(d)')
add('grid','Build a data grid. Clicking a cell focuses it and sets aria-selected exclusively.','<div role=grid>'+''.join('<div role=row>'+''.join(f'<div tabindex=0 role=gridcell id={x}>{x}</div>' for x in s)+'</div>' for s in ['ab','cd'])+'</div>',
 'b|?focusIs(b)&&b.ariaSelected=="true"','@a|:ArrowDown|?focusIs(c)','@a|:ArrowLeft|?focusIs(a)')
add('toolbar','Implement a horizontal toolbar. Clicking enabled buttons prints their label in #o.',group('toolbar','button')+out,
 'c|?o.textContent=="c"','@a|:ArrowRight|?focusIs(c)&&!o.textContent','?[a,b,c].filter(x=>!x.disabled&&x.tabIndex==0).length==1')
add('tooltip','Implement a tooltip for Info on hover.',btn('a','Info')+'<span id=d role=tooltip hidden>Help</span>',
 '^a|~700|?!hidden(d)','@a|~700|?!hidden(d)','^a|~700|:Escape|~100|?hidden(d)')
add('disclosure','Implement a disclosure button that toggles details.',btn('a','Details')+'<div id=d hidden>More</div>',
 'a|?!hidden(d)','@a|:Space|?a.ariaExpanded=="true"&&!hidden(d)','a|a|?a.ariaExpanded=="false"&&hidden(d)')
level('splitter','vertical pane splitter','separator','ArrowRight','ArrowLeft')
add('listbox','Build a single selection listbox. Click marks one option aria-selected. Use DOM focus for navigation.','<div role=listbox>'+''.join(f'<div tabindex=0 role=option id={x[0]}>{x}</div>' for x in ['apple','berry','cherry'])+'</div>',
 'a|?a.ariaSelected=="true"','@a|:c|?focusIs(c)','@b|:End|?focusIs(c)')
add('table','Build a sortable table. Click Age to sort numerically ascending first and reverse on subsequent clicks.','<table><thead><tr><th id=h>'+btn('a','Age')+'</th></tr></thead><tbody id=d><tr><td>10</td></tr><tr><td>2</td></tr></tbody></table>',
 'a|?d.rows[0].textContent.trim()=="2"','a|?h.ariaSort=="ascending"','a|a|?h.ariaSort=="descending"&&d.rows[0].textContent.trim()=="10"')
add('pagination','Implement pagination with one row per page from Apple, Pear, Kiwi. Next advances. Filter by substring on input. Display the current fruit in #o.',field+btn('a','Next')+out,
 'a|?o.textContent.includes("Pear")','a|q=Apple|?o.textContent.includes("Apple")','a|a|!a.click()|?o.textContent.includes("Kiwi")')
add('search','Wire the clear search button to empty the query.',field+btn('a','Clear'),
 'q=Hi|a|?!q.value','q=Hi|a|?focusIs(q)','q=Hi|:Escape|?!q.value&&focusIs(q)')
add('validation','Implement inline form validation. On submit show an error in #o if any field is empty. Clear the error on valid submission.','<form novalidate>'+field+'<input id=p>'+btn('a','Submit')+out+'</form>',
 'a|?!!o.textContent','q=ok|a|?focusIs(p)&&p.ariaInvalid=="true"','a|q=ok|p=ok|a|?!o.textContent&&q.ariaInvalid!="true"')
add('submit','Implement a form submission button. Each submission calls window.sendOrder() returning a promise. Display Done in #o on success.',btn('a','Order')+out,
 'a|~450|?window.calls==1&&/done/i.test(o.textContent)','!a.click(),a.click()|?window.calls==1','!window.fail=true|a|~450|?!a.disabled&&!!o.textContent&&!/done/i.test(o.textContent)')
add('password','Implement a show password toggle.', '<input type=password id=q>'+btn('a','Show'),
 'a|?q.type=="text"','q=Hello|!q.setSelectionRange(2,2)|a|?q.selectionStart==2&&q.value=="Hello"','a|a|?q.type=="password"')
add('otp','Build a three-digit OTP input with one digit per box. Show the combined digits in #o as they are entered.',''.join(f'<input maxlength=1 id={x}>' for x in 'abc')+out,
 'a=1|b=2|c=3|?o.textContent=="123"','@a|paste:123|?a.value+b.value+c.value=="123"&&o.textContent=="123"','@b|:Backspace|?focusIs(a)')
add('clipboard','Copy the input value using navigator.clipboard.writeText on click. Show Copied in #o when successful.',field+btn('a','Copy')+out,
 'q=hello|a|~200|?window.copied=="hello"&&/copied/i.test(o.textContent)','!window.fail=true|a|~200|?!!o.textContent&&!/^copied$/i.test(o.textContent)','!a.click()|?!/copied/i.test(o.textContent)')
add('undo','Build a delete action for a list. Remove B from view on Delete.','<ul id=d><li>A</li><li id=b>B</li><li>C</li></ul>'+btn('a','Delete'),
 'a|?!document.querySelector("#b")||hidden(b)','a|undo|?d.innerText.includes("B")','a|undo|?d.innerText.replace(/\\s/g,"")=="ABC"')
add('editor','Build a document editor. Save copies the textarea value into #o.','<textarea id=q></textarea>'+btn('a','Save')+out,
 'q=Hi|a|?o.textContent=="Hi"','q=Hi|:Control+s|?o.textContent=="Hi"','q=Hi|:s|?q.value=="His"&&!o.textContent')
add('shortcuts','Implement a keyboard shortcut. Pressing X in the focused workspace increments the count in #o. Start at zero.','<div tabindex=0 id=v>Workspace'+field+'</div>'+out,
 '@v|:x|?+o.textContent==1','@q|:x|?+o.textContent==0&&q.value=="x"','@v|:Control+x|?+o.textContent==0')
add('skip','Wire a skip link to bypass the navigation and reach main content.','<a id=a href="#d">Skip</a>'+btn('b','Nav')+'<main id=d style="margin-top:1600px">Main'+btn('c','Read')+'</main>',
 'a|~300|?scrollY>0','@a|:Enter|?focusIs(d)','@a|:Enter|:Tab|?focusIs(c)')
add('motion','Implement animated scrolling to the destination with respect for motion preferences.',btn('a','Jump')+'<div id=d style="margin-top:1900px">End</div>',
 'a|~1100|?scrollY>0','reduce|a|~40|?d.getBoundingClientRect().top<innerHeight','reduce|?scrollY==0')
add('video','Implement a video player. Play button toggles the supplied video using play() and pause(). Include the editable caption field.','<video tabindex=0 id=v></video>'+btn('a','Play')+field,
 'a|?!v.paused','@v|:Space|?!v.paused','@q|:Space|?v.paused&&q.value==" "')
add('infinite','Implement load more. Call window.fetchPage() on click and append its promised array of strings as list items.',btn('a','Load more')+'<ol id=o></ol>',
 'a|~450|?o.textContent=="A"','!a.click(),a.click()|~450|?window.calls==1&&o.children.length==1','!window.fail=true|a|~450|?!a.disabled&&!o.children.length')
add('feed','Build a live feed. Append another 40px tall row when Add is clicked. Start scrolled to the bottom.',btn('a','Add')+'<div id=d style="overflow:auto;height:100px">'+'<div style="height:40px">A</div>'*15+'</div>',
 'a|?d.children.length==16','a|~400|?d.scrollTop>=539','!d.scrollTop=30|~100|a|~400|?d.scrollTop<60')
add('tags','Build a tags input. Enter appends a tag as an li and clears the field.',field+'<ul id=o></ul>',
 'q=hi|:Enter|?o.children.length==1&&!q.value','q=hi|:Enter|:Backspace|?!o.children.length','q=hi|:Enter|q=x|:Backspace|?o.children.length==1')
add('rating','Build a star rating. Clicking a star sets the numeric score in #o.','<div role=radiogroup>'+''.join(f'<button role=radio id={x}>{i}</button>' for i,x in enumerate('abc',1))+'</div>'+out,
 'b|?+o.textContent==2','a|:ArrowRight|?focusIs(b)&&+o.textContent==2','c|:ArrowRight|?focusIs(a)&&+o.textContent==1')
add('wizard','Build a two-step wizard with Next and Back. Switch between the supplied sections.','<section id=x>'+field+btn('a','Next')+'</section><section id=y hidden><input id=p>'+btn('b','Back')+'</section>',
 'a|?hidden(x)&&!hidden(y)','q=Hi|a|b|?q.value=="Hi"&&!hidden(x)','a|?y.contains(document.activeElement)')
add('popover','Build a nonmodal popover toggled by Settings.',btn('a','Settings')+'<div id=d hidden>'+btn('b','Adjust')+'</div>'+btn('c','Outside'),
 'a|?!hidden(d)','a|@b|:Escape|?hidden(d)&&focusIs(a)','a|c|?hidden(d)&&focusIs(c)')
add('timer','Build a countdown timer starting at 5 seconds. Show whole remaining seconds in #o. Start runs it, Pause stops it, Reset returns to 5 and stops.',btn('a','Start')+btn('b','Pause')+btn('c','Reset')+out,
 'a|~1150|?+o.textContent==4','!a.click(),a.click()|~1150|?+o.textContent==4','a|~300|c|~1100|?+o.textContent==5')
assert len(cases)==50

