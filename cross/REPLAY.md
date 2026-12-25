# Replaying the interaction trials

Use the cross directory. Keep these checkouts local. The skill zip only includes release files. A public repository link alone does not grant redistribution rights. Review screenshots and source rights before publishing, especially for NOIR.

| Folder under apps | Revision | Local setup |
|---|---|---|
| shop | [NOIR](https://github.com/lreh2025/noir-ecommerce/tree/cc12f3fb46b764933651029721a4a3201dbddc88) | Portfolio storefront and browser cart. No explicit license found. Its CSS overrides hidden on the checkout overlay, blocking clicks. Every shop run applies the same display none rule for hidden elements. No purchases. |
| messages | [Socket.IO chat example](https://github.com/socketio/chat-example/tree/07a183a618aea3e1c7f63c8d9bb1fcb78a1e99e8) | Original client with a local single-process Socket.IO adapter using in-memory SQLite, per-trial rooms and offset acknowledgments. No production traffic, cluster or outage test. |
| editor | [ZenPen](https://github.com/tholman/zenpen/tree/b39f57bbf505890bc6371700a1c532c58d1a59c0) | Static app, original storage and downloads. |
| viewer | [glTF Viewer](https://github.com/donmccurdy/three-gltf-viewer/tree/e10c599170ae0552fd74660bce15fbbe93f7f11a) | Local production build with a generated desk lamp and Chrome software WebGL. |

Use Node with node:sqlite. Run npm install --ignore-scripts in messages and viewer, then npm run build in viewer. From cross run node lamp.mjs. Install Python Playwright, tiktoken and Chrome. External app requests including hosted fonts are blocked by the harness. Use a separate disposable environment when running generated scripts and review them first.

The design references in hosts are [Anthropic Frontend Design](https://github.com/anthropics/skills/blob/c82f95bc9d46711013adb11f692bcd915f559ce0/skills/frontend-design/SKILL.md) as frontend.md and [Impeccable Harden](https://github.com/pbakaus/impeccable/blob/637e3adaa1adc72a38bbb80c82e1f200f239ceec/.agents/skills/impeccable/reference/harden.md) as harden.md. Harden is one reference from the larger skill. No access to other workflows or tools in either collection was assumed. The hashes in runs record the normalized prompts, responses and CLI usage. The design texts are excluded from the package.

## Local commands

Use a scratch copy to preserve these results. The browser scripts overwrite matching results and captures.

    python release/test_router.py
    python test.py original alone v1 v2 v3 v4
    python narrow.py
    python narrow.py viewer
    python report.py
    python verify.py
    python package.py

The harness uses Chrome at 1120 × 760 for the main test. If a run aborts, repeat python test.py with the exact build stem and investigate the traceback. report.py verifies all 60 prompt and script hashes, checks unchanged prompts and embeds screenshots in Compare.html. verify.py exercises all 16 default pairings and the image viewer. The original study also reran cart tests to handle confirmations and editor tests to avoid pressing Enter on an unrelated element. A generic chat button locator was narrowed to Send after multiple buttons appeared.

Only for fresh hosted generations, use an isolated scratch copy with empty runs and the two local references. The command python generate.py alone v1 v2 v3 v4 sends design references, synthetic app contracts and tasks through Codex CLI. Existing metadata skips that build. The snapshots previous, second, third and release/package correspond to v1 through v4. Generated output and timing will vary.
