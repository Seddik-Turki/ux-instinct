# Offline checks for standalone UI builds

Run preflight.py with one or more local HTML paths using Python 3 and Node. It parses literal HTML and compiles each inline classic script separately using Node's vm.Script. It never evaluates the guest JavaScript. The output reports duplicate element IDs and syntax errors with line numbers. A repeated function name at matching indentation is a review signal. Functions in separate closures are often valid. The detector cannot resolve all scopes or identify duplicate names created at runtime.

Run shadercheck.py with the same inputs using Python, Playwright and Edge. It uses a blank offline page, scanning classic scripts for self-contained GLSL template strings and compiling recognized vertex and fragment shaders in WebGL. No application code is evaluated. Unavailable contexts, unmatched languages, interpolation, modules, strings with escape sequences and shader linking are outside the check. No detected shaders means no coverage. These are partial checks, not a security boundary or proof that a page will render.

## Evidence

verify.py checks six fixtures, compares three failures to separate diagnostic copies and deduplicates generated apps by digest. shaders.py summarizes the offline shader results. camera.py separately exercises actual app code in the isolated offline Edge harness. With the duplicated fit ID in an earlier Canopy build, the visible reset button left zoom at 110 percent. Prefixing only that icon and its reference brought the view back to 100 percent. See zoom.json.

The 382 step functions are distinct nested animation handlers. The 390 post collision actually removed greenhouse supports. Study 392 had a duplicate local declaration, a reserved shader identifier and overlapping SVG IDs. See the study reports for behavioral confirmation. These examples informed the checks. No accuracy claim on new apps follows.

The checks run outside the skill at present and add no prompt tokens. No benchmark application has been rewritten or removed from a comparison.

Across 32 unique builds through study 394, five contained recognized shader pairs. Nine of ten shader stages compiled and one failed on the reserved identifier in study 392. The four new 394 builds raised no flags in either scan. All six fixtures and three diagnostic comparisons passed.
