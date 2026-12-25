cases=[
 ("Build a translator directory with translator suggestions",[],["reviewedits"]),
 ("Build a 3D viewer with a parts tree but no picking",[],["picking"]),
 ("Show a report for saved applications in a registration dashboard",[],["reentry"]),
 ("Add accept and reject controls to proposed corrections in a document",["reviewedits"],[]),
 ("Build a CAD browser with linked parts tree",["selectiontree","picking"],[]),
 ("Create a translation editor without reviewer suggestions",[],["suggestions","reviewedits"]),
 ("Build a 3D viewer with a parts tree without an assembly tree",["selectiontree","picking"],[]),
 ("Make a translator directory with search suggestions",["suggestions"],["reviewedits"]),
 ("Create an editable translation pane with reviewer suggestions and accept and reject buttons",["reviewedits"],["suggestions"]),
 ("Build a translator's desk with reviewer suggestions, autosave, and a change log",["reviewedits"],["suggestions"]),
 ("Build a bilingual editor with translator suggestions and a search autocomplete",["reviewedits","suggestions"],[]),
 ("Create a writing desk with copyeditor suggestions and rejection reasons",["reviewedits"],["suggestions"]),
 ("Build an editable film review page with search suggestions",["suggestions"],["reviewedits"]),
 ("Build a product review form with suggested products",[],["reviewedits"]),
 ("Create a dashboard for finding freelance translators using search suggestions",["suggestions"],["reviewedits"]),
 ("Create a translation editor without reviewer suggestions",[],["reviewedits"]),
 ("Build an expense claim form with saved applications and submission",["reentry"],[]),
 ("Make a sign-up form listing saved applications",["reentry"],[]),
 ("Show saved applications in a desktop launcher",[],["reentry"]),
 ("Create a contact form with no saved applications",[],["reentry"]),
 ("Create a report of saved applications by month",[],["reentry"]),
 ("Make a CAD model viewer with a parts tree and visibility toggles",["selectiontree","picking"],[]),
 ("Build a 3D exploded diagram with a parts hierarchy",["selectiontree","picking"],[]),
 ("Build a parts tree for an automotive webshop",[],["selectiontree","picking"]),
 ("Build a 3D model viewer without a parts tree",[],["selectiontree"]),
 ("Build a product viewer with 3D imagery and component pricing",[],["selectiontree"])
]
def score(route):
 return [(i,ids) for i,(q,want,avoid) in enumerate(cases) if not (set(want)<=set(ids:=route.select(q)[0]) and not set(avoid).intersection(ids))]
if __name__=='__main__':
 import sys
 sys.path.insert(0,'../research-33/release/package')
 import route
 print(score(route))
