"""Reviewed follow-up to the combined candidate. Keep all raw samples."""
from experiment import original
from pathlib import Path
def fix(p,fn):
 s=original('src/'+p)
 f=Path('fix/src')/p
 f.parent.mkdir(exist_ok=True,parents=True)
 text=fn(s)
 assert s!=text
 f.write_bytes(text.encode())
fix('features/tasks/components/tasks-multi-delete-dialog.tsx',lambda s:s.replace('onOpenChange={onOpenChange}',"""onOpenChange={(next) => {
        if (!next) setValue('')
        onOpenChange(next)
      }}""").replace('    onOpenChange(false)','    setValue(\'\')\n    onOpenChange(false)').replace("        setValue('')\n        table.resetRowSelection()", "        table.resetRowSelection()"))
fix('features/tasks/index.tsx',lambda s:s.replace('Here&apos;s a list of your tasks for this month!','Review priorities and update tasks in batches.'))
fix('features/tasks/components/tasks-columns.tsx',lambda s:s.replace("aria-label='Select row'","aria-label={`Select row ${row.original.id}`}").replace("className='translate-y-0.5'","className='translate-y-0.5 rounded-sm max-sm:size-5'").replace("className='flex space-x-2'","className='flex space-x-2 max-sm:flex-col-reverse max-sm:gap-2 max-sm:space-x-0'").replace("className='truncate font-medium'","title={row.original.title} className='truncate font-medium max-sm:whitespace-normal max-sm:leading-5 max-sm:break-words'").replace("className='w-20'","className='w-20 font-mono text-xs font-semibold tracking-tight'").replace("<span>{priority.label}</span>","""<span className={priority.value === 'high' ? 'font-semibold text-amber-800 dark:text-amber-300' : ''}>{priority.label}</span>"""))
fix('components/data-table/toolbar.tsx',lambda s:s.replace('placeholder={searchPlaceholder}',"aria-label={searchPlaceholder} placeholder={searchPlaceholder}").replace("className='h-8 w-37.5 lg:w-62.5'","className='h-9 w-full sm:w-44 lg:w-62.5'"))
fix('components/data-table/bulk-actions.tsx',lambda s:s.replace("'fixed bottom-6 left-1/2 z-50 -translate-x-1/2 rounded-xl'","'fixed bottom-3 left-1/2 z-40 max-w-[calc(100vw-1rem)] -translate-x-1/2 rounded-xl sm:bottom-5'").replace("hover:scale-105","motion-reduce:transition-none").replace("'bg-background/95 backdrop-blur-lg supports-backdrop-filter:bg-background/60'","'bg-background'").replace("'flex items-center gap-x-2'","'flex items-center gap-x-2 max-sm:gap-x-1'").replace("className='size-6 rounded-full'","className='size-8 rounded-full'"))
fix('components/data-table/pagination.tsx',lambda s:s.replace('const totalPages = table.getPageCount()', 'const totalPages = Math.max(1, table.getPageCount())'))
p=Path('variants/frontend+vercel-typed.tsx')
s=p.read_text(encoding='utf8')
s=s.replace('positiveInteger(search.pageSize, defaultPageSize)', 'Math.min(50, positiveInteger(search.pageSize, defaultPageSize))')
s=s.replace("        'max-sm:has-[div[role=\"toolbar\"]]:mb-16',","        'has-[div[role=\"toolbar\"]]:pb-24',")
s=s.replace('  return (\n    <div\n      className={cn(','''  const mobileCell: Record<string, string> = {
    select: 'max-sm:[grid-area:1/1] max-sm:self-center',
    id: 'max-sm:[grid-area:1/2/2/4] max-sm:self-center',
    actions: 'max-sm:[grid-area:1/4] max-sm:justify-self-end',
    title: 'max-sm:[grid-area:2/2/3/5] max-sm:w-auto max-sm:max-w-none max-sm:min-w-0',
    status: 'max-sm:[grid-area:3/2] max-sm:text-xs',
    priority: 'max-sm:[grid-area:3/3/4/5] max-sm:text-xs',
  }
  return (
    <div
      className={cn(''')
s=s.replace('      <div\n        role="region"', '      <div\n        role="region"')
s=s.replace("      <div\n        role='region'", """      <div role='status' className='flex flex-wrap items-center justify-between gap-2 text-sm tabular-nums'>
        <span className='text-muted-foreground'>
          {rowCount === 0 ? 'No matches' : `${(lastValidPage-1)*pageSize+1}–${(lastValidPage-1)*pageSize+rows.length} of ${rowCount} tasks`}
        </span>
        {selectedIds.length > 0 ? (
          <span className='rounded-md bg-primary px-2 py-1 text-xs font-medium text-primary-foreground'>{selectedIds.length} selected on this page</span>
        ) : globalFilter ? <span className='text-xs text-muted-foreground'>Esc clears search</span> : null}
      </div>
      <div
        role='region'""")
s=s.replace("<div className='min-w-xl'>","<div className='sm:min-w-xl'>").replace("<Table aria-label='Tasks'>","<Table aria-label='Tasks' className='max-sm:block'>").replace('<TableHeader>',"""<TableHeader className='max-sm:block max-sm:overflow-x-auto max-sm:[&_tr]:flex max-sm:[&_tr]:items-center max-sm:[&_th]:flex max-sm:[&_th]:w-auto max-sm:[&_th]:max-w-none max-sm:[&_th]:items-center max-sm:[&_th]:px-2 max-sm:[&_th]:text-xs'>""").replace('<TableBody>',"<TableBody className='max-sm:block'>")
s=s.replace('                  key={row.id}',"""                  key={row.id}
                  className='data-[state=selected]:bg-sky-50 dark:data-[state=selected]:bg-sky-950 max-sm:grid max-sm:grid-cols-[26px_1fr_1fr_32px] max-sm:gap-x-1 max-sm:gap-y-2 max-sm:p-3'""")
s=s.replace("cell.column.columnDef.meta?.tdClassName","cell.column.columnDef.meta?.tdClassName, 'max-sm:block max-sm:p-0', mobileCell[cell.column.id]")
s=s.replace('                      key={header.id}',"""                      key={header.id}
                      aria-sort={header.column.getIsSorted() === 'asc' ? 'ascending' : header.column.getIsSorted() === 'desc' ? 'descending' : undefined}""")
i=s.index("      <p role='status'")
s=s[:i]+s[s.index('      <DataTablePagination',i):]
s=s.replace("    setSelection(keepVisibleSelection(selection, visibleIds))","    setSelection(keepVisibleSelection(selection, visibleIds))")
Path('variants/final.tsx').write_bytes(s.encode())

