from pathlib import Path
import shutil
for tag in ['final','final-large']:
 src=Path('artifacts')/tag
 dst=Path('intermediate')/tag
 if src.exists() and not dst.exists():shutil.copytree(src,dst)
p=Path('variants/final.tsx')
s=p.read_text(encoding='utf8')
s=s.replace('  useEffect,','  useEffect, useMemo,').replace('  const columnFilters = readFacets(search)',"""  const columnFilters = useMemo(
    () => readFacets({status: search.status, priority: search.priority}),
    [search.status, search.priority]
  )
  const needle = globalFilter.trim().toLowerCase()
  const searchable = useMemo(() => new Map(data.map(task => [task, task.id.toLowerCase() + '\\n' + task.title.toLowerCase()])), [data])""")
i=s.index('    globalFilterFn:')
j=s.index('    getCoreRowModel:',i)
s=s[:i]+"""    // Search the two fields once per record, regardless of visible columns.
    getColumnCanGlobalFilter: column => column.id === 'id',
    globalFilterFn: (row) => searchable.get(row.original)?.includes(needle) ?? false,
"""+s[j:]
s=s.replace('max-sm:', '@max-3xl/content:').replace("className='sm:min-w-xl'","className='@3xl/content:min-w-xl'").replace('of ${rowCount} tasks','of ${rowCount.toLocaleString("en-US")} tasks')
p.write_bytes(s.encode())
p=Path('fix/src/features/tasks/components/tasks-columns.tsx')
s=p.read_text(encoding='utf8').replace('max-sm:', '@max-3xl/content:')
p.write_bytes(s.encode())
