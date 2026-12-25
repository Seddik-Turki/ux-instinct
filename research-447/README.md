# When the Chat tab opens an empty panel

[Compare the two copies](http://127.0.0.1:48731/447/Review). Click History, close it if it opens, then try Chat and Send. Full screen keeps the current instance. New tab opens a fresh copy.

One generated app in 442 had three SVG symbols sharing IDs with interactive elements. The Chat tab changed its selected state while the actual panel stayed hidden. A document lookup found the symbol first. The same collision affected History and the enabled state of Send.

test_ids.py checks the original hash and changes only the three symbol IDs and icon references in a study copy. Edge ran both versions at 390, 680 and 1280 CSS pixels. At every width, the original failed to display history and chat, so sending was unreachable. The changed version opened both panels and sent a single copy. This tests one app with one controlled change. The 442 score remains unchanged. build.py adapts the local comparison and verification scripts. comparison.py validates the captures and creates the gallery once. verify.py checks the live previews.

For skill guidance, reserve a prefix for inline SVG symbols. When testing a tab, verify that its panel and first control are visible, then use the control. Checking only the selected tab or console misses this failure.
