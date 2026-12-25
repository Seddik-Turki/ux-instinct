import { useEffect, useLayoutEffect, useRef, useState } from 'react'
import { getRouteApi, useLocation } from '@tanstack/react-router'
import {
  type ColumnFiltersState,
  type PaginationState,
  type RowSelectionState,
  type SortingState,
  type Table as TaskTable,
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
const DEFAULT_PAGE_SIZE = 10
const SEARCH_PLACEHOLDER = 'Filter by title or ID...'

const filters = [
  { columnId: 'status', title: 'Status', options: statuses },
  { columnId: 'priority', title: 'Priority', options: priorities },
]

type DataTableProps = {
  data: Task[]
}

type Selection = {
  scope: string
  entries: Map<string, symbol>
}

function resolveUpdate<T>(update: Updater<T>, current: T): T {
  return typeof update === 'function'
    ? (update as (value: T) => T)(current)
    : update
}

function positiveInteger(value: number | undefined, fallback: number) {
  return value !== undefined && Number.isSafeInteger(value) && value > 0
    ? value
    : fallback
}

function facetValues<T extends string>(
  columnFilters: ColumnFiltersState,
  id: string,
  options: readonly { value: T }[]
) {
  const value: unknown = columnFilters.find((filter) => filter.id === id)?.value
  if (!Array.isArray(value)) return undefined

  const selected = options
    .map((option) => option.value)
    .filter((option) => value.includes(option))

  return selected.length > 0 ? selected : undefined
}

function PageBulkActions({ table }: { table: TaskTable<Task> }) {
  const [dialogVersion, setDialogVersion] = useState(0)
  const container = useRef<HTMLDivElement>(null)
  const restoreDeleteFocus = useRef(false)

  useLayoutEffect(() => {
    if (!restoreDeleteFocus.current) return
    restoreDeleteFocus.current = false
    container.current
      ?.querySelector<HTMLButtonElement>('button[aria-label="Delete selected tasks"]')
      ?.focus()
  }, [dialogVersion])

  useEffect(() => {
    // The existing confirmation keeps its input state while closed. Remount
    // its owner after a populated confirmation has finished closing.
    let confirmation: Element | null = document.getElementById('tasks-multi-delete-form')
    const observer = new MutationObserver((records) => {
      const openForm = document.getElementById('tasks-multi-delete-form')
      if (openForm) {
        confirmation = openForm
        return
      }

      if (!confirmation) {
        // The form can open and close between two observer deliveries.
        for (const record of records) {
          for (const node of record.removedNodes) {
            if (!(node instanceof Element)) continue
            confirmation = node.id === 'tasks-multi-delete-form'
              ? node
              : node.querySelector('#tasks-multi-delete-form')
            if (confirmation) break
          }
          if (confirmation) break
        }
      }

      const hadInput = Boolean(
        confirmation?.querySelector<HTMLInputElement>('input')?.value
      )
      confirmation = null
      if (!hadInput) return

      const active = document.activeElement
      restoreDeleteFocus.current =
        active === document.body ||
        Boolean(
          active?.matches('button[aria-label="Delete selected tasks"]') &&
          container.current?.contains(active)
        )
      setDialogVersion((version) => version + 1)
    })

    observer.observe(document.body, { childList: true, subtree: true })
    return () => observer.disconnect()
  }, [])

  return (
    <div ref={container} className='contents'>
      <DataTableBulkActions key={dialogVersion} table={table} />
    </div>
  )
}

export function TasksTable({ data }: DataTableProps) {
  const search = route.useSearch()
  const navigate = route.useNavigate()
  const locationSearch: Record<string, unknown> = useLocation({ select: (location) => location.search })
  const [sorting, setSorting] = useState<SortingState>([])
  const [columnVisibility, setColumnVisibility] = useState<VisibilityState>({})
  const [selection, setSelection] = useState<Selection>(() => ({
    scope: '',
    entries: new Map(),
  }))

  type SearchPatch = Partial<
    Pick<typeof search, 'filter' | 'status' | 'priority' | 'page' | 'pageSize'>
  >

  const pendingSearch = useRef<SearchPatch | null>(null)

  function updateSearch(patch: SearchPatch) {
    if (pendingSearch.current) {
      pendingSearch.current = { ...pendingSearch.current, ...patch }
      return
    }

    pendingSearch.current = patch
    // The shared Reset button updates facets and text in one activation.
    queueMicrotask(() => {
      const next = pendingSearch.current
      pendingSearch.current = null
      if (!next) return

      void navigate({
        search: (previous) => ({ ...locationSearch, ...previous, ...next }),
      })
    })
  }

  const globalFilter = search.filter ?? ''
  const columnFilters: ColumnFiltersState = []
  if (search.status?.length) {
    columnFilters.push({ id: 'status', value: search.status })
  }
  if (search.priority?.length) {
    columnFilters.push({ id: 'priority', value: search.priority })
  }

  const pageSize = positiveInteger(search.pageSize, DEFAULT_PAGE_SIZE)
  const requestedPage = positiveInteger(search.page, 1)
  const requestedPagination = { pageIndex: requestedPage - 1, pageSize }

  // eslint-disable-next-line react-hooks/incompatible-library
  const table = useReactTable({
    data,
    columns,
    getRowId: (task) => task.id,
    state: {
      sorting,
      columnVisibility,
      columnFilters,
      globalFilter,
      pagination: requestedPagination,
    },
    enableRowSelection: true,
    autoResetPageIndex: false,
    onSortingChange: setSorting,
    onColumnVisibilityChange: setColumnVisibility,
    onGlobalFilterChange: (update: Updater<string>) => {
      const next = resolveUpdate(update, globalFilter)
      if (next !== globalFilter) {
        updateSearch({ filter: next || undefined, page: undefined })
      }
    },
    onColumnFiltersChange: (update) => {
      const next = resolveUpdate(update, columnFilters)
      updateSearch({
        status: facetValues(next, 'status', statuses),
        priority: facetValues(next, 'priority', priorities),
        page: undefined,
      })
    },
    globalFilterFn: (row, _columnId, value: unknown) => {
      const query = String(value).trim().toLowerCase()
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
  })

  const resultCount = table.getPrePaginationRowModel().rows.length
  const pageCount = Math.max(1, Math.ceil(resultCount / pageSize))
  const currentPage = Math.min(requestedPage, pageCount)
  const pagination = { pageIndex: currentPage - 1, pageSize }

  table.setOptions((options) => ({
    ...options,
    pageCount,
    state: { ...options.state, pagination },
    onPaginationChange: (update: Updater<PaginationState>) => {
      const next = resolveUpdate(update, pagination)
      const nextSize = positiveInteger(next.pageSize, pageSize)
      const nextPageCount = Math.max(1, Math.ceil(resultCount / nextSize))
      const nextIndex = Number.isSafeInteger(next.pageIndex)
        ? Math.max(0, Math.min(next.pageIndex, nextPageCount - 1))
        : pagination.pageIndex

      if (nextIndex !== pagination.pageIndex || nextSize !== pageSize) {
        updateSearch({
          page: nextIndex === 0 ? undefined : nextIndex + 1,
          pageSize: nextSize === DEFAULT_PAGE_SIZE ? undefined : nextSize,
        })
      }
    },
  }))

  const rows = table.getRowModel().rows
  const visibleIds = new Set(rows.map((row) => row.id))
  const scope = JSON.stringify([
    globalFilter,
    search.status ?? [],
    search.priority ?? [],
    currentPage,
    pageSize,
  ])
  const entries = new Map<string, symbol>()
  if (selection.scope === scope) {
    for (const [id, revision] of selection.entries) {
      if (visibleIds.has(id)) entries.set(id, revision)
    }
  }

  if (selection.scope !== scope || entries.size !== selection.entries.size) {
    setSelection({ scope, entries })
  }

  const rowSelection: RowSelectionState = Object.fromEntries(
    Array.from(entries.keys(), (id) => [id, true])
  )

  table.setOptions((options) => ({
    ...options,
    state: { ...options.state, rowSelection },
    onRowSelectionChange: (update) => {
      setSelection((current) => {
        if (current.scope !== scope) return current

        const previous = Object.fromEntries(
          Array.from(current.entries.keys(), (id) => [id, true])
        )
        const next = resolveUpdate(update, previous)
        const selected = new Map<string, symbol>()
        for (const id of visibleIds) {
          if (Object.prototype.hasOwnProperty.call(next, id) && next[id]) {
            selected.set(id, current.entries.get(id) ?? Symbol())
          }
        }
        return { scope, entries: selected }
      })
    },
  }))

  // Each action's callbacks retain the selection from the render that
  // supplied them. A later check of the same task has a different revision.
  const bulkTable: TaskTable<Task> = {
    ...table,
    resetRowSelection: () => {
      setSelection((current) => {
        if (current.scope !== scope) return current

        const remaining = new Map(current.entries)
        for (const [id, revision] of entries) {
          if (remaining.get(id) === revision) remaining.delete(id)
        }
        return remaining.size === current.entries.size
          ? current
          : { scope, entries: remaining }
      })
    },
  }

  const invalidPage = search.page !== undefined && search.page !== currentPage
  const invalidPageSize = search.pageSize !== undefined && search.pageSize !== pageSize

  useEffect(() => {
    if (!invalidPage && !invalidPageSize) return

    void navigate({
      replace: true,
      search: (previous) => ({
        ...locationSearch,
        ...previous,
        ...(invalidPage ? { page: currentPage === 1 ? undefined : currentPage } : {}),
        ...(invalidPageSize ? { pageSize: undefined } : {}),
      }),
    })
  }, [currentPage, invalidPage, invalidPageSize, locationSearch, navigate])

  const hasFilters = Boolean(globalFilter || columnFilters.length)

  return (
    <div
      className={cn(
        'max-sm:has-[div[role="toolbar"]]:mb-16',
        'flex min-w-0 flex-1 flex-col gap-4'
      )}
    >
      <div
        onKeyDown={(event) => {
          if (
            event.defaultPrevented ||
            event.key !== 'Escape' ||
            event.nativeEvent.isComposing ||
            !(event.target instanceof HTMLInputElement) ||
            event.target.placeholder !== SEARCH_PLACEHOLDER ||
            !event.target.value
          ) {
            return
          }

          event.preventDefault()
          table.setGlobalFilter('')
        }}
      >
        <DataTableToolbar
          table={table}
          searchPlaceholder={SEARCH_PLACEHOLDER}
          filters={filters}
        />
      </div>

      <div className='overflow-hidden rounded-md border'>
        <Table className='min-w-xl'>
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
            {rows.length > 0 ? (
              rows.map((row) => (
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
              ))
            ) : (
              <TableRow>
                <TableCell
                  colSpan={table.getVisibleLeafColumns().length}
                  className='h-24 text-center'
                >
                  <p>{hasFilters ? 'No tasks match your filters.' : 'No tasks to show.'}</p>
                  {hasFilters && (
                    <Button
                      type='button'
                      variant='outline'
                      size='sm'
                      className='mt-2'
                      onClick={() =>
                        updateSearch({
                          filter: undefined,
                          status: undefined,
                          priority: undefined,
                          page: undefined,
                        })
                      }
                    >
                      Clear Filters
                    </Button>
                  )}
                </TableCell>
              </TableRow>
            )}
          </TableBody>
        </Table>
      </div>

      <div className='mt-auto flex flex-col gap-2'>
        <div role='status' className='text-sm text-muted-foreground'>
          {entries.size > 0 && `${entries.size} selected on this page`}
        </div>
        <DataTablePagination table={table} />
      </div>
      {entries.size > 0 && <PageBulkActions table={bulkTable} />}
    </div>
  )
}
