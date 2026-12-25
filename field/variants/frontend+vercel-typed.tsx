import {
  useEffect,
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
  const columnFilters = readFacets(search)
  const page = positiveInteger(search.page, 1)
  const pageSize = positiveInteger(search.pageSize, defaultPageSize)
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
    globalFilterFn: (row, _columnId, filterValue: unknown) => {
      const query = String(filterValue).trim().toLowerCase()
      return (
        row.original.id.toLowerCase().includes(query) ||
        row.original.title.toLowerCase().includes(query)
      )
    },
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
  const pageCount = Math.max(1, table.getPageCount())

  return (
    <div
      className={cn(
        'max-sm:has-[div[role="toolbar"]]:mb-16',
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

      <div
        role='region'
        aria-label='Tasks table'
        tabIndex={0}
        className='overflow-x-auto rounded-md border focus-visible:outline-2 focus-visible:outline-ring'
      >
        <div className='min-w-xl'>
          <Table aria-label='Tasks'>
            <TableHeader>
              {table.getHeaderGroups().map((headerGroup) => (
                <TableRow key={headerGroup.id}>
                  {headerGroup.headers.map((header) => (
                    <TableHead
                      key={header.id}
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
            <TableBody>
              {rows.map((row) => (
                <TableRow
                  key={row.id}
                  data-state={row.getIsSelected() && 'selected'}
                >
                  {row.getVisibleCells().map((cell) => (
                    <TableCell
                      key={cell.id}
                      className={cn(
                        cell.column.columnDef.meta?.className,
                        cell.column.columnDef.meta?.tdClassName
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

      <p role='status' className='text-sm text-muted-foreground tabular-nums'>
        {selectedIds.length > 0
          ? `${selectedIds.length} selected on this page`
          : `${rowCount} ${rowCount === 1 ? 'task' : 'tasks'}`}
        {` · Page ${lastValidPage} of ${pageCount}`}
      </p>
      <DataTablePagination table={table} className='mt-auto' />
      <DataTableBulkActions key={scope} table={bulkTable} />
    </div>
  )
}
