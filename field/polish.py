from pathlib import Path
p=Path('variants/final.tsx')
s=p.read_text(encoding='utf8')
s=s.replace("  const pageCount = Math.max(1, table.getPageCount())","")
s=s.replace("      <DataTableBulkActions key={scope} table={bulkTable} />","")
s=s.replace("      <div role='status' className='flex flex-wrap items-center justify-between gap-2 text-sm tabular-nums'>","""      <div className='sticky top-16 z-20 flex min-h-14 flex-wrap items-center justify-between gap-2 bg-background py-1'>
      <div role='status' className='flex flex-wrap items-center justify-between gap-2 text-sm tabular-nums max-sm:w-full'>""")
s=s.replace("      <div\n        role='region'", """      <DataTableBulkActions key={scope} table={bulkTable} />
      </div>
      <div
        role='region'""").replace("        'has-[div[role=\"toolbar\"]]:pb-24',","").replace("font-mono","font-sans")
s=s.replace("className='data-[state=selected]","className='scroll-mt-48 data-[state=selected]")
p.write_bytes(s.encode())
p=Path('fix/src/components/data-table/bulk-actions.tsx')
s=p.read_text(encoding='utf8').replace("'fixed bottom-3 left-1/2 z-40 max-w-[calc(100vw-1rem)] -translate-x-1/2 rounded-xl sm:bottom-5'", """entityName === 'task' ? 'max-w-full rounded-xl max-sm:w-full' : 'fixed bottom-6 left-1/2 z-50 -translate-x-1/2 rounded-xl'""").replace("'p-2 shadow-xl'", "entityName === 'task' ? 'p-1.5 shadow-sm max-sm:justify-between' : 'p-2 shadow-xl'").replace("className='hidden sm:inline'","className='hidden sm:inline'").replace('            selected','            <span className="max-[380px]:sr-only">selected</span>')
p.write_bytes(s.encode())
p=Path('fix/src/features/tasks/components/tasks-columns.tsx')
p.write_bytes(p.read_bytes().replace(b'font-mono text-xs',b'tabular-nums text-xs'))

