# Round 60 • Semantic topic selection

The 2.14.1 experiment scored 7/24 on fresh positives. Treat those 48 requests as diagnostic. Test the short map separately with new wording. Freeze the map first. Shuffle all prompts and withhold expected IDs and sibling pairings. Use two models. Return at most three IDs from the map per request. Count a target as present in any slot. For negative probes report avoidance of that specific target and the rate of selecting nothing. Track average labels and invalid answers. Keep all original prompts in the denominators.

The diagnostic is a batch classification test. It measures whether a model can use the map when directly instructed. It cannot establish automatic invocation, tool use or success implementing the checks. A later production trial should exercise those separately. The proposed skill would use the coding agent already present in the session. No classifier service in the installed package.

Use synthetic requests only. The comparison rules are the frozen 2.13.8, 2.14.0 and 2.14.1 routers. Use the same scenarios with separately generated wording for a held-out language check. No further tuning before that check.
