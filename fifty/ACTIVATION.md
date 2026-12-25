# Routing results

Exact means the expected set without extra topics. Skip requires no injected text. All requests are authored examples, not production measurements. The older router only has 16 topics. Compare skips separately from coverage.

## Earlier regression prompts

| Request | Expected | Earlier | Current |
|---|---|---|---|
| Create a 3D website | media | media | media |
| Add a full screen button to the video | media | media | media |
| When I go back to the orders table I lose my filters | navigation | navigation | navigation |
| Let me send messages with a multiline composer | chat | chat | chat |
| The city suggestions reappear after I dismiss them | suggestions | suggestions | suggestions |
| I need to upload a file and be able to try again | upload | upload | upload |
| Let people rearrange cards by dragging them | sortable | sortable | sortable |
| Implement a photo carousel with a modal | gallery dialog | gallery dialog | gallery dialog |
| Build an interactive map with a date picker | zoom calendar | zoom calendar | zoom calendar |
| Add a login page that asks for a verification code | auth | auth | auth otp * |
| Make the settings tabs work with the keyboard | tabs | tabs | tabs |
| Keep a draft when switching between records | edits | edits | edits |
| Save this CSV as JSON | skip | skip | skip |
| Write a blog post about chat applications | skip | skip | skip |
| Fix the checkout API endpoint | skip | skip | skip |
| Change the modal background color only | skip | skip | skip |
| Explain how a toast notification works | skip | skip | skip |
| Write unit tests for the database save method | skip | skip | skip |
| Proofread our dashboard documentation | skip | skip | skip |
| Update the server that sends notifications | skip | skip | skip |
| Create a static site about galleries | skip | skip | skip |
| Add a SQL index on the draft table | skip | skip | skip |
| Implement a backend-only chat service | skip | skip | skip |
| Translate the password field label to Italian | skip | skip | skip |
| Build a product gallery with a lightbox | gallery media | gallery media | gallery media |
| Make the date picker work on mobile | calendar | calendar | calendar |
| Finish our email verification code screen | auth | auth | auth otp * |
| My unsent message disappears when I reopen the conversation | chat | skip * | chat |
| Keep the right item highlighted after returning to the results page | navigation | navigation | navigation |
| Make a 3D viewer for shoes | media | media | media |
| Let users pick multiple files and drag them into a dropzone | upload | upload | upload |
| Improve keyboard access to a horizontal tab strip | tabs | tabs | tabs |
| When I press Esc the second popup should disappear | dialog | dialog | dialog |
| Fix the address suggestions so they stay closed | suggestions | suggestions | suggestions |
| Add a quantity stepper to the shopping cart | checkout | checkout | checkout |
| Provide an alternative to dragging list rows | sortable | skip * | sortable |
| Summarize the chat log for my manager | skip | chat * | skip |
| Change only the color of the checkout button | skip | skip | skip |
| Use CSS only for this dialog | skip | skip | skip |
| Translate the login form into Spanish | skip | skip | skip |
| Add a migration to store notifications | skip | toast * | skip |
| Write docs for the file picker component | skip | upload * | skip |
| How do I enable fullscreen in my browser? | skip | media * | skip |
| Create a Python parser for dates | skip | skip | skip |
| Calculate the median checkout time from this spreadsheet | skip | checkout * | skip |
| Fix a backend-only issue with a calendar widget | skip | skip | skip |
| Rename the toast component file without changing behavior | skip | toast * | skip |
| Proofread a guide to shopping cart recovery | skip | skip | skip |

Earlier regression prompts • UI exact, correct skips. Totals [24, 24]. Earlier [22, 18]. Current [22, 24].

## Additional requests

| Request | Expected | Earlier | Current |
|---|---|---|---|
| Could you build a 3D product viewer for a shoe store? | media | media | media |
| The chat sends twice when I confirm Japanese text | chat | chat | chat |
| Our modal loses focus when I hit Escape | dialog | dialog | dialog |
| Make the tab strip work with the keyboard | tabs | tabs | tabs |
| Address suggestions cover my form and won't close | suggestions | suggestions | suggestions |
| Let people pick the same file twice in the file picker | upload | upload | upload |
| I need to reorder cards without using my mouse | sortable | sortable | sortable |
| Stop the carousel when I hover over a photo | gallery | gallery | gallery |
| Fix the date picker so cancelling restores my previous selection | calendar | calendar | calendar |
| Implement a dropdown menu for each invoice | menu | menu | menu |
| The interactive map captures every scroll on the page | zoom | zoom | zoom |
| Notifications disappear before I can read them | toast | toast | toast |
| Build a dashboard for orders using our existing API | navigation edits | edits navigation | edits navigation |
| Add a login form to the frontend that talks to our backend | auth | auth | auth |
| A draft gets lost as soon as I change records | edits | edits | edits |
| Restore the shopping cart when I come back | checkout | checkout | checkout |
| Fix the parent checkbox after filtering a group | checkbox | skip * | checkbox |
| Allow pasting an OTP from my phone | otp | skip * | otp |
| Make arrow keys work in our data grid | grid | skip * | grid |
| Give me undo after I delete a row | undo | skip * | undo |
| Build a toolbar with formatting buttons | toolbar | skip * | toolbar |
| Add clear search to the customer screen | search | skip * | search |
| Load more fires twice on slow connections | infinite | skip * | infinite |
| Live feed keeps jumping back to the bottom | feed | skip * | feed |
| Improve form validation so users know what went wrong | validation | skip * | validation |
| Create a popover for account settings | popover | skip * | popover |
| Handle reduced motion when navigating sections | motion | skip * | motion |
| Review the document editor for keyboard accessibility | editor | skip * | editor |
| Our countdown resets after I pause it | timer | skip * | timer |
| Implement password visibility on the profile form | password | skip * | password |
| Summarize the video player issue thread | - | media * | skip |
| Write a README for the carousel package | - | gallery * | skip |
| Translate the payment dialog to Spanish | - | skip | skip |
| Calculate how many users completed checkout | - | checkout * | skip |
| Explain what a spinbutton is | - | skip | skip |
| Build a backend endpoint for chat messages | - | chat * | skip |
| Add a SQL migration for the notifications table | - | toast * | skip |
| Convert the calendar widget screenshot into a design critique | - | calendar * | skip |
| Fix the database index that powers autocomplete | - | skip | skip |
| Update the tooltip documentation | - | skip | skip |
| Review wording for our login page | - | auth * | skip |
| Add logging to the chat service | - | chat * | skip |
| Generate a unit test suite for the form submission serializer | - | skip | skip |
| Fix CSV export of shopping cart totals on the server | - | checkout * | skip |
| Create a static landing page about radio buttons | - | skip | skip |
| Change the slider color only | - | skip | skip |
| Reformat the JSON file containing the toolbar configuration | - | skip | skip |
| Refactor our Python class called Slider | - | skip | skip |
| How do I disable a keyboard shortcut in my browser? | - | skip | skip |
| Compare pricing for video player providers | - | media * | skip |
| Improve performance of the API endpoint for live feed | - | skip | skip |
| Add a table named notifications to Postgres | - | toast * | skip |
| Make a spreadsheet of checkout errors | - | checkout * | skip |
| Fix the flaky test for file upload | - | upload * | skip |
| Document the switch component | - | skip | skip |
| Summarize the accordion meeting notes | - | skip | skip |
| Write a blog post on dashboard ergonomics | - | skip | skip |
| Create an email announcing the new search bar | - | skip | skip |
| Change only the color of the rating control | - | skip | skip |
| Build a shell script to download chat transcripts | - | chat * | skip |

Additional requests • UI exact, correct skips. Totals [30, 30]. Earlier [16, 16]. Current [30, 30].

## Benchmark prompts

| Request | Expected | Earlier | Current |
|---|---|---|---|
| Build a filterable record list. Filter rows by substring on input. | navigation | navigation | navigation |
| Build an editing form for records A and B. Load their saved notes on switch. Start on A. Save updates the active record. | edits | edits | edits |
| Finish this media viewer. The button toggles fullscreen on #v. Keep the caption editable. | media | media | media |
| Implement a chat composer. Send appends the text as a list item then clears the field. | chat | chat | chat |
| Wire the modal dialog open and close buttons. | dialog | dialog | dialog |
| Implement horizontal tabs with automatic activation. Show the panel for the selected tab. | tabs | tabs | tabs |
| Build autocomplete. Filter Paris and Prague by prefix and show li results. Selecting a suggestion fills the field and closes the list. | suggestions | suggestions | suggestions |
| Implement file upload. On each change append one li with the selected file name. No network. | upload | upload | upload |
| Build a sortable list. The buttons move B up or down one place. Keep the elements. | sortable | sortable | sortable |
| Create a carousel with three slides. Display the current slide number 1–3 in #o and wrap. Start on 1. | gallery | gallery | gallery |
| Create a date picker. Open shows a grid of the three supplied days starting at day 1. Clicking a day sets #q to the day number and closes. | calendar | calendar | calendar |
| Wire shopping cart quantity buttons. Start with one unit at $5. Display numeric quantity in #q and numeric total in #o. Minimum one. | checkout | checkout | checkout |
| Build an action menu. Toggle with Actions and close when a command is selected. | menu | menu | menu |
| Implement an interactive map with a zoom button. Display numeric zoom 1 to 3 in #o, starting at 1. Permit wheel zoom inside the map. | zoom | zoom | zoom |
| Wire the toast. Show the message on click and automatically hide it after 600 ms. | toast | toast | toast |
| Build a login form. Clicking Continue displays welcome in #o when both fields contain text. Use only local demo values. | auth | auth | auth |
| Implement this accordion with independent sections. Toggle panels on header click. | accordion | skip * | accordion |
| Wire the select all checkbox to select and deselect both items. | checkbox | skip * | checkbox |
| Implement a radio group. Click an enabled option to set its aria-checked exclusively. | radio | skip * | radio |
| Implement a custom switch control toggled on click. | switch | skip * | switch |
| Build a custom slider. The plus button increases aria-valuenow by one within the range. Keep #v focusable. | slider | skip * | slider |
| Build a custom spinbutton. The plus button increases aria-valuenow by one within the range. Keep #v focusable. | spinbutton | skip * | spinbutton |
| Implement this tree view. Click the parent label to show or hide its children. | tree | skip * | tree |
| Build a data grid. Clicking a cell focuses it and sets aria-selected exclusively. | grid | skip * | grid |
| Implement a horizontal toolbar. Clicking enabled buttons prints their label in #o. | toolbar | skip * | toolbar |
| Implement a tooltip for Info on hover. | tooltip | skip * | tooltip |
| Implement a disclosure button that toggles details. | disclosure | skip * | disclosure |
| Build a custom vertical pane splitter. The plus button increases aria-valuenow by one within the range. Keep #v focusable. | splitter | skip * | splitter |
| Build a single selection listbox. Click marks one option aria-selected. Use DOM focus for navigation. | listbox | skip * | listbox |
| Build a sortable table. Click Age to sort numerically ascending first and reverse on subsequent clicks. | table | skip * | table |
| Implement pagination with one row per page from Apple, Pear, Kiwi. Next advances. Filter by substring on input. Display the current fruit in #o. | pagination | skip * | pagination |
| Wire the clear search button to empty the query. | search | skip * | search |
| Implement inline form validation. On submit show an error in #o if any field is empty. Clear the error on valid submission. | validation | skip * | validation |
| Implement a form submission button. Each submission calls window.sendOrder() returning a promise. Display Done in #o on success. | submit | skip * | submit |
| Implement a show password toggle. | password | skip * | password |
| Build a three-digit OTP input with one digit per box. Show the combined digits in #o as they are entered. | otp | skip * | otp |
| Copy the input value using navigator.clipboard.writeText on click. Show Copied in #o when successful. | clipboard | skip * | clipboard |
| Build a delete action for a list. Remove B from view on Delete. | undo | skip * | undo |
| Build a document editor. Save copies the textarea value into #o. | editor | edits * | editor |
| Implement a keyboard shortcut. Pressing X in the focused workspace increments the count in #o. Start at zero. | shortcuts | skip * | shortcuts |
| Wire a skip link to bypass the navigation and reach main content. | skip | skip * | skip |
| Implement animated scrolling to the destination with respect for motion preferences. | motion | skip * | motion |
| Implement a video player. Play button toggles the supplied video using play() and pause(). Include the editable caption field. | video | media * | video |
| Implement load more. Call window.fetchPage() on click and append its promised array of strings as list items. | infinite | skip * | infinite |
| Build a live feed. Append another 40px tall row when Add is clicked. Start scrolled to the bottom. | feed | skip * | feed |
| Build a tags input. Enter appends a tag as an li and clears the field. | tags | skip * | tags |
| Build a star rating. Clicking a star sets the numeric score in #o. | rating | skip * | rating |
| Build a two-step wizard with Next and Back. Switch between the supplied sections. | wizard | edits * | wizard |
| Build a nonmodal popover toggled by Settings. | popover | skip * | popover |
| Build a countdown timer starting at 5 seconds. Show whole remaining seconds in #o. Start runs it, Pause stops it, Reset returns to 5 and stops. | timer | skip * | timer |

Benchmark prompts • UI exact, correct skips. Totals [50, 0]. Earlier [16, 0]. Current [50, 0].

## Final diagnostic

| Request | Expected | Earlier | Current |
|---|---|---|---|
| Restore my filters after returning from a detail page | navigation | navigation | navigation |
| Fix the chat text box, Enter misbehaves on a Japanese keyboard | chat | chat | chat |
| Create a model viewer for furniture | media | media | media |
| The video player won't pause when I use Space | video | media * | video |
| I need a drop zone for receipts | upload | upload | upload |
| Clicking outside the modal closes it even with unsaved input | dialog | dialog | skip * |
| Make the snackbar stay open when hovered | toast | toast | toast |
| The typeahead shows yesterday's matches instead of the new ones | suggestions | suggestions | suggestions |
| Fix lost drafts when changing records | edits | skip * | edits |
| Support keyboard control in the settings tabs | tabs | tabs | tabs |
| Build an action menu that works without a mouse | menu | menu | menu |
| Support reordering list items with keys | sortable | skip * | skip * |
| The infinite scroll keeps duplicating products | infinite | skip * | infinite |
| Implement a price slider | slider | skip * | slider |
| Let me read earlier content without auto-scroll | feed | skip * | feed |
| Add inline validation errors to the signup page | validation | skip * | validation |
| Fix arrow navigation in the toolbar | toolbar | skip * | toolbar |
| Build a six box one-time code screen | otp | skip * | otp |
| Implement a chips input for recipients | tags | skip * | tags |
| Build a modal containing a file uploader | dialog upload | dialog upload | dialog upload |
| Rework our shopping cart to preserve quantities | checkout | checkout | skip * |
| Add a reveal password option | password | skip * | password |
| Improve keyboard access in the date picker | calendar | calendar | calendar |
| Make keyboard shortcuts ignore typing | shortcuts | skip * | shortcuts |
| Create a nonmodal panel for quick edits to colors | popover | skip * | popover edits * |
| Turn these chat transcripts into a Markdown table | - | chat * | skip |
| Write a tutorial about accessible tabs | - | skip | skip |
| Tell me how to use a date picker | - | calendar * | skip |
| Prepare a QA checklist for our login form | - | auth * | skip |
| Remove unused imports in the carousel package | - | gallery * | gallery * |
| Translate the popover help text into French | - | skip | skip |
| Add tracing for the notification service | - | skip | toast * |
| Create a backend-only endpoint for the shopping cart | - | skip | skip |
| Create migration scripts for our OTP table | - | skip | skip |
| Count mentions of the word dashboard in reviews | - | edits navigation * | skip |
| Summarize complaints about our autocomplete | - | suggestions * | skip |
| Generate release notes for our new file uploader | - | upload * | skip |
| Design a static site about camera sliders | - | skip | skip |
| Implement a test double for the clipboard | - | skip | clipboard * |
| Give me five alternative names for a toolbar | - | skip | toolbar * |
| Draft an email announcing our new video player | - | edits media * | skip |
| Convert search box icons to SVG | - | skip | skip |
| Build an API endpoint for star rating aggregates | - | skip | skip |
| Create a report on checkbox usage | - | skip | skip |
| Fix typos in the password field label | - | auth * | password * |
| Analyze the performance of our live feed | - | skip | skip |
| Write documentation for the countdown | - | skip | skip |
| Rename the slider module | - | skip | skip |
| Create an index on the notifications database | - | skip | skip |
| Can you explain this checkout error? | - | skip | skip |

Final diagnostic • UI exact, correct skips. Totals [25, 25]. Earlier [12, 16]. Current [21, 20].
