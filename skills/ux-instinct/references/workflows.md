# Visual workflow checks

Choose the section that matches the task. Look at what the user sees before taking an action, while waiting, and after the state changes. Keep related information near the point of decision. Do not add a separate panel explaining these rules.

## Booking

In [UX Peak's reservation example, around 1:00](https://www.youtube.com/watch?v=2TlIg3VokY8&t=60s), a short row of times has a selected option and a way to see the full schedule. Party size is visible between adjustment buttons. The [availability frame](https://www.youtube.com/watch?v=2TlIg3VokY8&t=67s) shows a count on the search action and highlights tables on a floor plan.

- Choose sensible, editable starting values only where guessing is low risk. Show the date, time and party size as a coherent summary. Never infer accessibility needs or agreement to charges.
- Change the group from two people to six. Immediately remove the old count or mark it stale. Let the older response arrive last. The action and map must both reflect six people. Verify zero matches and a failed lookup separately.
- On narrow screens, offer access to the remaining choices. Give the selected state a text or semantic equivalent. A floor plan should have a list alternative.

## Purchase

In [UX Peak's product redesign, around 10:50](https://www.youtube.com/watch?v=GGg61sdEjeI&t=650s), unit price sits near the quantity control. [Around 12:42](https://www.youtube.com/watch?v=GGg61sdEjeI&t=762s), the action includes the subtotal. Several weight presets show both amount and cost alongside a custom stepper.

- Use one source of truth for selected variant, quantity, units and price. Put the current amount beside the action, or in its accessible label if the label stays stable enough to operate. Explain estimated weights and distinguish the line subtotal from final charges.
- At $6.20 per kg, select 3 kg, then increase to 4 kg. Expect $18.60 then $24.80. Verify the actual cart line and available stock. Never show an old option as selected when the custom amount differs.
- A sticky action must not cover the last choice, focus ring or error. If there is no verified discount, omit the comparison price.

### Repeated adds and a change of mind

- When shoppers are collecting several products, keep the catalog, scroll position and focus available after Add. Update the badge and acknowledge the chosen item near the button. Let shoppers open the basket deliberately. A dedicated Buy now flow may take them straight to checkout.
- For a reversible Empty cart action, keep Undo reachable in the empty state and after closing the drawer. Move focus off disabled or removed controls. Keep the recovery action clear of products on narrow screens. Dismiss it after use or commitment. Make the scope clear if a second clear replaces the first.
- Test with two units of one variant and another product. Clear, close, add another of the same variant and a different size, then undo. Expect three of the first variant, the untouched product and the new size separately. Recalculate from current availability and prices, explain any limits and prevent repeat activation from duplicating lines.
- Test continued shopping separately. Clear, return to the store, add three products and repeat the first. Check four units, three lines, one accurate subtotal and no forced dismissal between adds.

## Onboarding

[The first-use discussion around 4:30](https://www.youtube.com/watch?v=2TlIg3VokY8&t=270s) suggests letting people experience the result early. [Task completion and learnability](https://www.youtube.com/watch?v=tFfQAPDGmok&t=638s) provide a second review lens.

- Show one useful next step. Offer an example or small preview if the real task requires an account. Never bypass access requirements or imply sample data is the user's.
- Try a template, customize it and return from sign-in. The user should recognize the same work. Skip an optional setup step and confirm core use is still possible.
- Credit actual work, including steps already completed elsewhere. A brand new account may legitimately show zero. Avoid fabricated progress or threats of losing a draft to force signup.

## Goals

[Tim Gabe on streaks](https://www.youtube.com/watch?v=LXX_qOA5D8E&t=420s) and [skill development](https://www.youtube.com/watch?v=LXX_qOA5D8E&t=682s) inspired this check. A research excerpt shown near 9:31 concerns a specific standing reminder. Do not generalize its percentage to any progress indicator.

- Pick a unit that represents achievement. A learner who completed three sessions toward five should be able to read both the count and what is left, even without the graphic.
- Reload or retry the same session. It must count once. Let a user change a goal or return after a missed day without deleting earned progress. Do not add a streak, random reward or points system by default.

## Ranking

The [Strava visual around 3:00](https://www.youtube.com/watch?v=LXX_qOA5D8E&t=180s) pairs a segment map with a scoped leaderboard. The rank has meaning because the route, comparison filters and performance measures provide context.

- Keep the route or cohort, time window and metric visible. Provide a personal comparison if competition is optional. Never infer sensitive traits or publish private results by default.
- Change segments after viewing one ranking. Do the heading, entries and personal record all update together? If the person hasn't tried the new segment, show no attempt, not a last-place result.

## Delivery and recovery

[Re: Design's feedback example](https://www.youtube.com/watch?v=tFfQAPDGmok&t=245s) shows individual transfer rows. In [the Gmail example around 9:40](https://www.youtube.com/watch?v=tFfQAPDGmok&t=580s), the sent status, reversal and message link share one compact surface. This extends the existing toast and Undo guidance.

- Acknowledge the exact action and keep the relevant object reachable. Reserve Undo for a genuine cancellation window. If sending is irreversible, offer View. A disappearing notice must not be the only path to a failed item.
- Delay one transfer and fail another. The user should identify which failed and retry only that item. Test keyboard access to recovery and make sure the announcement does not steal focus from ongoing work.

## Evidence limits

These checks are original implementation advice based on sampled tutorial frames, chapter markers and available narration. Frames were inspected in all four videos. The product redesign was reviewed visually with chapter markers and visible on-screen captions. The other three also had separate English caption tracks available for analysis. The tutorials are examples, not evidence of universal conversion or retention effects. No third-party images, video or transcripts are bundled.
