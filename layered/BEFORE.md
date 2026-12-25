# Prompt routing diagnostic

These 24 hand-written examples were selected after development to expose weak spots. They are not a sample of production traffic. An exact match requires the expected set of cards, with no guidance for negative examples. No model calls were made.

Interactive exact matches 9/12.

Skip exact matches 4/12.

| Request | Expected | Delivered | Exact |
|---|---|---|---|
| Create a 3D website | media | media | yes |
| Add a full screen button to the video | media | media | yes |
| When I go back to the orders table I lose my filters | navigation | skip | no |
| Let me send messages with a multiline composer | chat | chat | yes |
| The city suggestions reappear after I dismiss them | suggestions | skip | no |
| I need to upload a file and be able to try again | upload | upload | yes |
| Let people rearrange cards by dragging them | sortable | skip | no |
| Implement a photo carousel with a modal | gallery dialog | gallery dialog | yes |
| Build an interactive map with a date picker | zoom calendar | zoom calendar | yes |
| Add a login page that asks for a verification code | auth | auth | yes |
| Make the settings tabs work with the keyboard | tabs | tabs | yes |
| Keep a draft when switching between records | edits | edits | yes |
| Save this CSV as JSON | skip | edits | no |
| Write a blog post about chat applications | skip | chat | no |
| Fix the checkout API endpoint | skip | checkout | no |
| Change the modal background color only | skip | dialog | no |
| Explain how a toast notification works | skip | toast | no |
| Write unit tests for the database save method | skip | edits | no |
| Proofread our dashboard documentation | skip | skip | yes |
| Update the server that sends notifications | skip | toast | no |
| Create a static site about galleries | skip | skip | yes |
| Add a SQL index on the draft table | skip | edits | no |
| Implement a backend-only chat service | skip | skip | yes |
| Translate the password field label to Italian | skip | skip | yes |