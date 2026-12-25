"""Narrow build repairs kept separate from one-shot model output."""
from pathlib import Path
for host in ['frontend','vercel','frontend+vercel']:
 p=Path('variants')/(host+'-active.tsx')
 s=p.read_text(encoding='utf8').replace('Object.hasOwn(next, id)','Object.prototype.hasOwnProperty.call(next, id)')
 s=s.replace("let confirmation = document.getElementById","let confirmation: Element | null = document.getElementById")
 s=s.replace("const locationSearch = useLocation({ select: (location) => location.search })","const locationSearch: Record<string, unknown> = useLocation({ select: (location) => location.search })")
 s=s.replace('const rawSearch = useRouterState','const rawSearch: Record<string, unknown> = useRouterState')
 s=s.replace('status?: string[]','status?: (typeof statuses)[number]["value"][]').replace('priority?: string[]','priority?: (typeof priorities)[number]["value"][]')
 s=s.replace("status: readFacet(next, 'status'),","status: readFacet(next, 'status')?.filter((v): v is (typeof statuses)[number]['value'] => statuses.some(x=>x.value===v)),").replace("priority: readFacet(next, 'priority'),","priority: readFacet(next, 'priority')?.filter((v): v is (typeof priorities)[number]['value'] => priorities.some(x=>x.value===v)),")
 (p.parent/(host+'-typed.tsx')).write_bytes(s.encode())

