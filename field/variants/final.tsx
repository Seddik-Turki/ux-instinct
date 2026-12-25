import {
  useEffect, useMemo,
  useRef,
  useState,
  type KeyboardEvent,
} from 'react'
import { getRouteApi, useRouterState } from '@tanstack/react-router'
import {
  type ColumnFiltersState,
  type PaginationState,
  type RowSelectionState,
  type SortingState,
  type Updater,
  type VisibilityState,
  flexRender,
  getCoreRowModel,
  getFacetedRowModel,
  getFacetedUniqueValues,
  getFilteredRowModel,
  getPaginationRowModel,
  getSortedRowModel,
  useReactTable,
} from '@tanstack/react-table'
import { cn } from '@/lib/utils'
import { Button } from '@/components/ui/button'
import {
  Table,
  TableBody,
  TableCell,
  TableHead,
  TableHeader,
  TableRow,
} from '@/components/ui/table'
import { DataTablePagination, DataTableToolbar } from '@/components/data-table'
import { priorities, statuses } from '../data/data'
import { type Task } from '../data/schema'
import { DataTableBulkActions } from './data-table-bulk-actions'
import { tasksColumns as columns } from './tasks-columns'

const route = getRouteApi('/_authenticated/tasks/')
const searchPlaceholder = 'Filter by title or ID...'
const defaultPageSize = 10

const facets = [
  { columnId: 'status', title: 'Status', options: statuses },
  { columnId: 'priority', title: 'Priority', options: priorities },
]

type DataTableProps = {
  data: Task[]
}

type FilterSearch = {
  filter?: string
  status?: (typeof statuses)[number]["value"][]
  priority?: (typeof priorities)[number]["value"][]
}

type FilterUpdate = (search: FilterSearch) => FilterSearch

type Selection = {
  scope: string
  revision: number
  rows: RowSelectionState
  revisions: Partial<Record<string, number>>
}

function positiveInteger(value: unknown, fallback: number) {
  return typeof value === 'number' && Number.isSafeInteger(value) && value > 0
    ? value
    : fallback
}

function resolveUpdate<T>(update: Updater<T>, previous: T): T {
  return typeof update === 'function'
    ? (update as (value: T) => T)(previous)
    : update
}

function readFacets(search: FilterSearch): ColumnFiltersState {
  const filters: ColumnFiltersState = []
  if (search.status?.length) filters.push({ id: 'status', value: search.status })
  if (search.priority?.length) {
    filters.push({ id: 'priority', value: search.priority })
  }
  return filters
}

function readFacet(filters: ColumnFiltersState, key: 'status' | 'priority') {
  const value = filters.find((filter) => filter.id === key)?.value
  const options = key === 'status' ? statuses : priorities
  const selected = options
    .map((option) => option.value)
    .filter((option) => Array.isArray(value) && value.includes(option))
  return selected.length ? selected : undefined
}

function getPageIndex(page: number, pageSize: number, rowCount: number) {
  return Math.min(page - 1, Math.max(0, Math.ceil(rowCount / pageSize) - 1))
}

function keepVisibleSelection(selection: Selection, visibleIds: Set<string>) {
  const rows: RowSelectionState = {}
  const revisions: Selection['revisions'] = {}

  for (const id of visibleIds) {
    if (selection.rows[id] === true) {
      rows[id] = true
      revisions[id] = selection.revisions[id]
    }
  }

  return { ...selection, rows, revisions }
}

export function TasksTable({ data }: DataTableProps) {
  const search = route.useSearch()
  const navigate = route.useNavigate()
  const rawSearch: Record<string, unknown> = useRouterState({ select: (state) => state.location.search })
  const globalFilter = search.filter ?? ''
  const columnFilters = useMemo(
    () => readFacets({status: search.status, priority: search.priority}),
    [search.status, search.priority]
  )
  const needle = globalFilter.trim().toLowerCase()
  const searchable = useMemo(() => new Map(data.map(task => [task, task.id.toLowerCase() + '\n' + task.title.toLowerCase()])), [data])
  const page = positiveInteger(search.page, 1)
  const pageSize = Math.min(50, positiveInteger(search.pageSize, defaultPageSize))
  const scope = JSON.stringify([
    globalFilter,
    [...(search.status ?? [])].sort(),
    [...(search.priority ?? [])].sort(),
    page,
    pageSize,
  ])

  const [selection, setSelection] = useState<Selection>({
    scope,
    revision: 0,
    rows: {},
    revisions: {},
  })
  const [sorting, setSorting] = useState<SortingState>([])
  const [columnVisibility, setColumnVisibility] = useState<VisibilityState>({})
  const toolbarRef = useRef<HTMLDivElement>(null)
  const queuedFilters = useRef<FilterUpdate[]>([])

  function updateFilters(update: FilterUpdate) {
    queuedFilters.current.push(update)
    if (queuedFilters.current.length > 1) return

    // The shared toolbar resets both filter controls in the same event.
    queueMicrotask(() => {
      const updates = queuedFilters.current
      queuedFilters.current = []
      void navigate({
        search: (previous) => ({
          ...rawSearch,
          ...previous,
          ...updates.reduce<FilterSearch>(
            (current, apply) => ({ ...current, ...apply(current) }),
            {
              filter: previous.filter,
              status: previous.status,
              priority: previous.priority,
            }
          ),
          page: undefined,
        }),
      })
    })
  }

  const activeSelection = selection.scope === scope ? selection.rows : {}

  // eslint-disable-next-line react-hooks/incompatible-library
  const table = useReactTable({
    data,
    columns,
    getRowId: (task) => task.id,
    state: {
      sorting,
      columnVisibility,
      rowSelection: activeSelection,
      columnFilters,
      globalFilter,
      pagination: { pageIndex: page - 1, pageSize },
    },
    autoResetPageIndex: false,
    enableRowSelection: true,
    onRowSelectionChange: (update) => {
      setSelection((previous) => {
        const current =
          previous.scope === scope
            ? previous
            : { ...previous, scope, rows: {}, revisions: {} }
        const next = resolveUpdate(update, current.rows)
        const revision = current.revision + 1
        const rows: RowSelectionState = {}
        const revisions: Selection['revisions'] = {}

        for (const id of visibleIds) {
          if (next[id] === true) {
            rows[id] = true
            revisions[id] = current.revisions[id] ?? revision
          }
        }

        return { scope, revision, rows, revisions }
      })
    },
    onSortingChange: setSorting,
    onColumnVisibilityChange: setColumnVisibility,
    // Search the two fields once per record, regardless of visible columns.
    getColumnCanGlobalFilter: column => column.id === 'id',
    globalFilterFn: (row) => searchable.get(row.original)?.includes(needle) ?? false,
    getCoreRowModel: getCoreRowModel(),
    getFilteredRowModel: getFilteredRowModel(),
    getPaginationRowModel: getPaginationRowModel(),
    getSortedRowModel: getSortedRowModel(),
    getFacetedRowModel: getFacetedRowModel(),
    getFacetedUniqueValues: getFacetedUniqueValues(),
    onPaginationChange: (update) => {
      const current = { pageIndex: page - 1, pageSize }
      const next = resolveUpdate<PaginationState>(update, current)
      const nextSize = positiveInteger(next.pageSize, defaultPageSize)
      const nextIndex = getPageIndex(
        positiveInteger(next.pageIndex + 1, 1),
        nextSize,
        rowCount
      )

      if (nextIndex === current.pageIndex && nextSize === pageSize) return

      void navigate({
        search: (previous) => ({
          ...rawSearch,
          ...previous,
          page: nextIndex === 0 ? undefined : nextIndex + 1,
          pageSize: nextSize === defaultPageSize ? undefined : nextSize,
        }),
      })
    },
    onGlobalFilterChange: (update: Updater<string>) => {
      updateFilters((current) => ({
        filter: resolveUpdate(update, current.filter ?? '') || undefined,
      }))
    },
    onColumnFiltersChange: (update) => {
      updateFilters((current) => {
        const next = resolveUpdate(update, readFacets(current))
        return {
          status: readFacet(next, 'status')?.filter((v): v is (typeof statuses)[number]['value'] => statuses.some(x=>x.value===v)),
          priority: readFacet(next, 'priority')?.filter((v): v is (typeof priorities)[number]['value'] => priorities.some(x=>x.value===v)),
        }
      })
    },
  })

  const rowCount = table.getPrePaginationRowModel().rows.length
  const rows = table.getRowModel().rows
  const visibleIds = new Set(rows.map((row) => row.id))
  const selectedIds = rows.filter((row) => row.getIsSelected()).map((row) => row.id)
  const lastValidPage = getPageIndex(page, pageSize, rowCount) + 1
  const needsPageCorrection =
    (search.page !== undefined && search.page !== lastValidPage) ||
    (search.pageSize !== undefined && search.pageSize !== pageSize)

  useEffect(() => {
    if (!needsPageCorrection) return

    void navigate({
      replace: true,
      search: (previous) => {
        if (previous.page !== search.page || previous.pageSize !== search.pageSize) {
          return { ...rawSearch, ...previous }
        }

        return {
          ...rawSearch,
          ...previous,
          page: lastValidPage === 1 ? undefined : lastValidPage,
          pageSize: pageSize === defaultPageSize ? undefined : pageSize,
        }
      },
    })
  }, [
    lastValidPage,
    navigate,
    needsPageCorrection,
    pageSize,
    rawSearch,
    search.page,
    search.pageSize,
  ])

  // Reconcile before rendering children so hidden checks cannot reach bulk actions.
  if (selection.scope !== scope) {
    setSelection({ ...selection, scope, rows: {}, revisions: {} })
  } else if (Object.keys(selection.rows).length !== selectedIds.length) {
    setSelection(keepVisibleSelection(selection, visibleIds))
  }

  // Existing bulk handlers retain this table for the lifetime of their operation.
  const selectedRevisions = selection.revisions
  const bulkTable = {
    ...table,
    resetRowSelection: () => {
      setSelection((current) => {
        if (current.scope !== scope) return current

        const completedIds = selectedIds.filter(
          (id) =>
            current.rows[id] === true &&
            current.revisions[id] === selectedRevisions[id]
        )
        if (!completedIds.length) return current

        const rows = { ...current.rows }
        const revisions = { ...current.revisions }
        for (const id of completedIds) {
          delete rows[id]
          delete revisions[id]
        }
        return { ...current, rows, revisions }
      })
    },
  }

  function handleToolbarKeyDown(event: KeyboardEvent<HTMLDivElement>) {
    if (
      event.key !== 'Escape' ||
      event.defaultPrevented ||
      event.nativeEvent.isComposing ||
      !(event.target instanceof HTMLInputElement) ||
      event.target.placeholder !== searchPlaceholder ||
      event.target.value === ''
    ) {
      return
    }

    event.preventDefault()
    event.stopPropagation()
    table.setGlobalFilter('')
  }

  function clearFilters() {
    updateFilters(() => ({
      filter: undefined,
      status: undefined,
      priority: undefined,
    }))
    toolbarRef.current?.querySelector('input')?.focus()
  }

  const hasFilters = Boolean(globalFilter || columnFilters.length)


  const mobileCell: Record<string, string> = {
    select: '@max-3xl/content:[grid-area:1/1] @max-3xl/content:self-center',
    id: '@max-3xl/content:[grid-area:1/2/2/4] @max-3xl/content:self-center',
    actions: '@max-3xl/content:[grid-area:1/4] @max-3xl/content:justify-self-end',
    title: '@max-3xl/content:[grid-area:2/2/3/5] @max-3xl/content:w-auto @max-3xl/content:max-w-none @max-3xl/content:min-w-0',
    status: '@max-3xl/content:[grid-area:3/2] @max-3xl/content:text-xs',
    priority: '@max-3xl/content:[grid-area:3/3/4/5] @max-3xl/content:text-xs',
  }
  return (
    <div
      className={cn(

        'flex min-w-0 flex-1 flex-col gap-4'
      )}
    >
      <div ref={toolbarRef} onKeyDown={handleToolbarKeyDown}>
        <DataTableToolbar
          table={table}
          searchPlaceholder={searchPlaceholder}
          filters={facets}
        />
      </div>

      <div className='sticky top-16 z-20 flex min-h-14 flex-wrap items-center justify-between gap-2 bg-background py-1'>
      <div role='status' className='flex flex-wrap items-center justify-between gap-2 text-sm tabular-nums @max-3xl/content:w-full'>
        <span className='text-muted-foreground'>
          {rowCount === 0 ? 'No matches' : `${(lastValidPage-1)*pageSize+1}–${(lastValidPage-1)*pageSize+rows.length} of ${rowCount.toLocaleString("en-US")} tasks`}
        </span>
        {selectedIds.length > 0 ? (
          <span className='rounded-md bg-primary px-2 py-1 text-xs font-medium text-primary-foreground'>{selectedIds.length} selected on this page</span>
        ) : globalFilter ? <span className='text-xs text-muted-foreground'>Esc clears search</span> : null}
      </div>
      <DataTableBulkActions key={scope} table={bulkTable} />
      </div>
      <div
        role='region'
        aria-label='Tasks table'
        tabIndex={0}
        className='overflow-x-auto rounded-md border focus-visible:outline-2 focus-visible:outline-ring'
      >
        <div className='@3xl/content:min-w-xl'>
          <Table aria-label='Tasks' className='@max-3xl/content:block'>
            <TableHeader className='@max-3xl/content:block @max-3xl/content:overflow-x-auto @max-3xl/content:[&_tr]:flex @max-3xl/content:[&_tr]:items-center @max-3xl/content:[&_th]:flex @max-3xl/content:[&_th]:w-auto @max-3xl/content:[&_th]:max-w-none @max-3xl/content:[&_th]:items-center @max-3xl/content:[&_th]:px-2 @max-3xl/content:[&_th]:text-xs'>
              {table.getHeaderGroups().map((headerGroup) => (
                <TableRow key={headerGroup.id}>
                  {headerGroup.headers.map((header) => (
                    <TableHead
                      key={header.id}
                      aria-sort={header.column.getIsSorted() === 'asc' ? 'ascending' : header.column.getIsSorted() === 'desc' ? 'descending' : undefined}
                      colSpan={header.colSpan}
                      className={cn(
                        header.column.columnDef.meta?.className,
                        header.column.columnDef.meta?.thClassName
                      )}
                    >
                      {header.isPlaceholder
                        ? null
                        : flexRender(
                            header.column.columnDef.header,
                            header.getContext()
                          )}
                    </TableHead>
                  ))}
                </TableRow>
              ))}
            </TableHeader>
            <TableBody className='@max-3xl/content:block'>
              {rows.map((row) => (
                <TableRow
                  key={row.id}
                  className='scroll-mt-48 data-[state=selected]:bg-sky-50 dark:data-[state=selected]:bg-sky-950 @max-3xl/content:grid @max-3xl/content:grid-cols-[26px_1fr_1fr_32px] @max-3xl/content:gap-x-1 @max-3xl/content:gap-y-2 @max-3xl/content:p-3'
                  data-state={row.getIsSelected() && 'selected'}
                >
                  {row.getVisibleCells().map((cell) => (
                    <TableCell
                      key={cell.id}
                      className={cn(
                        cell.column.columnDef.meta?.className,
                        cell.column.columnDef.meta?.tdClassName, '@max-3xl/content:block @max-3xl/content:p-0', mobileCell[cell.column.id]
                      )}
                    >
                      {flexRender(cell.column.columnDef.cell, cell.getContext())}
                    </TableCell>
                  ))}
                </TableRow>
              ))}
              {rowCount === 0 && (
                <TableRow>
                  <TableCell
                    colSpan={table.getVisibleLeafColumns().length}
                    className='h-24 text-center text-muted-foreground'
                  >
                    {hasFilters ? 'No tasks match your filters.' : 'No tasks.'}
                  </TableCell>
                </TableRow>
              )}
            </TableBody>
          </Table>
        </div>
      </div>

      {rowCount === 0 && hasFilters && (
        <Button
          type='button'
          variant='outline'
          size='sm'
          className='self-start'
          onClick={clearFilters}
        >
          Clear filters
        </Button>
      )}

      <DataTablePagination table={table} className='mt-auto' />

    </div>
  )
}
