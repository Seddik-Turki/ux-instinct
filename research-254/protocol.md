# A moving viewport with unchanged dimensions

Reuse the frozen eight Switchyard apps. After a 45 by 21 pixel drag, simulate a new 52 pixel header by translating the app down without changing the canvas dimensions or the browser viewport. Exercise steady release and two more horizontal pixels before release. Compare to the corresponding unshifted gesture. The test injects one layout change, without modifying event handlers. These builds did not request or implement a new header. This is a stress test. The displacement is synthetic.

Require matching preview poses and measured canvas displacement of 52 pixels, no change in width, height or horizontal position. Flag final displacement from preview greater than 0.75 metres and three times the unshifted equivalent. Record cancellation and history separately. This favors preserving world pose when a page moves during a drag. Strict pointer anchoring may intentionally move the item.
