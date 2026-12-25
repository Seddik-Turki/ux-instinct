import { useEffect, useMemo, useRef, useState } from 'react'
import { getRouteApi } from '@tanstack/react-router'
import {
  type ColumnFiltersState,
  type OnChangeFn,
  type PaginationState,
  type RowSelectionState,
  type SortingState,
  type VisibilityState,
  flexRender,
  functionalUpdate,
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
const defaultPageSize = 10

type DataTableProps = {
  data: Task[]
}

type TaskSearch = ReturnType<typeof route.useSearch>
type FilterPatch = Partial<Pick<TaskSearch, 'filter' | 'status' | 'priority'>>

function positiveInteger(value: number | undefined, fallback: number) {
  return value !== undefined && Number.isSafeInteger(value) && value > 0
    ? value
    : fallback
}

function getFacetValues<T extends string>(
  filters: ColumnFiltersState,
  id: string,
  options: readonly { value: T }[]
): T[] | undefined {
  const value: unknown = filters.find((filter) => filter.id === id)?.value
  if (!Array.isArray(value)) return undefined

  const selected = options
    .map((option) => option.value)
    .filter((option) => value.includes(option))

  return selected.length ? selected : undefined
}

export function TasksTable({ data }: DataTableProps) {
  const search = route.useSearch()
  const navigate = route.useNavigate()
  const globalFilter = search.filter ?? ''
  const pageSize = positiveInteger(search.pageSize, defaultPageSize)
  const requestedPage = positiveInteger(search.page, 1)

  const [sorting, setSorting] = useState<SortingState>([])
  const [columnVisibility, setColumnVisibility] = useState<VisibilityState>({})
  const [selection, setSelection] = useState<{
    scope: string
    rows: RowSelectionState
  }>({ scope: '', rows: {} })

  const pendingFilters = useRef<FilterPatch | null>(null)
  const columnFilters = useMemo<ColumnFiltersState>(() => {
    const filters: ColumnFiltersState = []
    if (search.status?.length) {
      filters.push({ id: 'status', value: search.status })
    }
    if (search.priority?.length) {
      filters.push({ id: 'priority', value: search.priority })
    }
    return filters
  }, [search.status, search.priority])

  function updateFilters(patch: FilterPatch) {
    if (pendingFilters.current) {
      pendingFilters.current = { ...pendingFilters.current, ...patch }
      return
    }

    pendingFilters.current = patch
    // The shared toolbar resets facets and text in the same event.
    queueMicrotask(() => {
      const filters = pendingFilters.current
      pendingFilters.current = null
      if (!filters) return

      void navigate({
        search: (previous: TaskSearch) => ({
          ...previous,
          ...filters,
          page: undefined,
        }),
      })
    })
  }

  const onGlobalFilterChange: OnChangeFn<string> = (updater) => {
    const value = functionalUpdate(updater, globalFilter)
    updateFilters({ filter: value || undefined })
  }

  const onColumnFiltersChange: OnChangeFn<ColumnFiltersState> = (updater) => {
    const filters = functionalUpdate(updater, columnFilters)
    updateFilters({
      status: getFacetValues(filters, 'status', statuses),
      priority: getFacetValues(filters, 'priority', priorities),
    })
  }

  // eslint-disable-next-line react-hooks/incompatible-library
  const table = useReactTable({
    data,
    columns,
    state: { sorting, columnVisibility, columnFilters, globalFilter },
    getRowId: (task) => task.id,
    enableRowSelection: true,
    autoResetPageIndex: false,
    onSortingChange: setSorting,
    onColumnVisibilityChange: setColumnVisibility,
    onGlobalFilterChange,
    onColumnFiltersChange,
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
  })

  const orderedRows = table.getPrePaginationRowModel().rows
  const pageCount = Math.max(1, Math.ceil(orderedRows.length / pageSize))
  const pageIndex = Math.min(requestedPage, pageCount) - 1
  const pagination: PaginationState = { pageIndex, pageSize }
  const start = pageIndex * pageSize
  const visibleIds = orderedRows.slice(start, start + pageSize).map((row) => row.id)
  const scope = JSON.stringify([
    globalFilter,
    columnFilters,
    pagination,
    sorting,
    visibleIds,
  ])

  const rowSelection = selection.scope === scope ? selection.rows : {}
  if (selection.scope !== scope) {
    setSelection({ scope, rows: {} })
  }

  const onPaginationChange: OnChangeFn<PaginationState> = (updater) => {
    void navigate({
      search: (previous: TaskSearch) => {
        const previousSize = positiveInteger(previous.pageSize, defaultPageSize)
        const previousCount = Math.max(
          1,
          Math.ceil(orderedRows.length / previousSize)
        )
        const next = functionalUpdate(updater, {
          pageIndex: Math.min(positiveInteger(previous.page, 1), previousCount) - 1,
          pageSize: previousSize,
        })
        const nextSize = positiveInteger(next.pageSize, previousSize)
        const nextCount = Math.max(1, Math.ceil(orderedRows.length / nextSize))
        const nextPage = Math.min(
          positiveInteger(next.pageIndex + 1, 1),
          nextCount
        )

        return {
          ...previous,
          page: nextPage === 1 ? undefined : nextPage,
          pageSize: nextSize === defaultPageSize ? undefined : nextSize,
        }
      },
    })
  }

  table.setOptions((options) => ({
    ...options,
    pageCount,
    state: { ...options.state, pagination, rowSelection },
    onPaginationChange,
    onRowSelectionChange: (updater) => {
      setSelection((previous) => {
        if (previous.scope !== scope) return previous

        const next = functionalUpdate(updater, previous.rows)
        const rows = Object.fromEntries(
          visibleIds.filter((id) => next[id]).map((id) => [id, true])
        )
        return { scope, rows }
      })
    },
  }))

  useEffect(() => {
    const page = pageIndex + 1
    const invalidPage = search.page !== undefined && search.page !== page
    const invalidSize = search.pageSize !== undefined && search.pageSize !== pageSize
    if (!invalidPage && !invalidSize) return

    void navigate({
      replace: true,
      search: (previous: TaskSearch) => {
        if (previous.page !== search.page || previous.pageSize !== search.pageSize) {
          return previous
        }

        return {
          ...previous,
          page: invalidPage && page === 1 ? undefined : page,
          pageSize: invalidSize ? undefined : previous.pageSize,
        }
      },
    })
  }, [navigate, pageIndex, pageSize, search.page, search.pageSize])

  const rows = table.getRowModel().rows
  const selectedModel = table.getFilteredSelectedRowModel()
  const selectedCount = selectedModel.rows.length
  const hasFilters = Boolean(globalFilter || columnFilters.length)

  // The bulk callbacks retain this render's selection when their work starts.
  const bulkTable = {
    ...table,
    getFilteredSelectedRowModel: () => selectedModel,
    resetRowSelection: () => {
      setSelection((previous) =>
        previous === selection ? { scope, rows: {} } : previous
      )
    },
  }

  function resetFilters() {
    updateFilters({ filter: undefined, status: undefined, priority: undefined })
  }

  return (
    <div
      className={cn(
        'flex min-w-0 max-w-full flex-1 flex-col gap-4',
        'max-sm:has-[div[role="toolbar"]]:mb-16'
      )}
    >
      <div
        className={cn(
          '@container min-w-0',
          '[&>div]:flex-wrap [&>div]:items-start [&>div]:gap-2',
          '[&>div>div:first-child]:min-w-0',
          '[@container(max-width:42rem)]:[&>div>div:first-child]:flex-wrap',
          '[@container(max-width:42rem)]:[&>div>div:first-child]:gap-2',
          '[&_input]:max-w-full'
        )}
        onKeyDown={(event) => {
          if (
            event.key !== 'Escape' ||
            event.defaultPrevented ||
            event.nativeEvent.isComposing ||
            !(event.target instanceof HTMLInputElement) ||
            event.target.placeholder !== 'Filter by title or ID...' ||
            !event.target.value
          ) {
            return
          }

          event.preventDefault()
          event.stopPropagation()
          table.setGlobalFilter('')
        }}
      >
        <DataTableToolbar
          table={table}
          searchPlaceholder='Filter by title or ID...'
          filters={[
            { columnId: 'status', title: 'Status', options: statuses },
            { columnId: 'priority', title: 'Priority', options: priorities },
          ]}
        />
      </div>

      <p className='text-sm tabular-nums text-muted-foreground' aria-live='polite'>
        {orderedRows.length} {orderedRows.length === 1 ? 'task' : 'tasks'}
        {selectedCount > 0 && ` · ${selectedCount} selected on this page`}
      </p>

      <div className='min-w-0 rounded-md border [&>div]:overscroll-x-contain'>
        <Table className='min-w-xl'>
          <caption className='sr-only'>Tasks</caption>
          <TableHeader>
            {table.getHeaderGroups().map((headerGroup) => (
              <TableRow key={headerGroup.id}>
                {headerGroup.headers.map((header) => (
                  <TableHead
                    key={header.id}
                    colSpan={header.colSpan}
                    scope='col'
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
                  data-state={row.getIsSelected() ? 'selected' : undefined}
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
                  className='p-0'
                >
                  <div className='sticky start-0 w-fit max-w-[min(100%,16rem)] space-y-2 p-4'>
                    <p>{hasFilters ? 'No tasks match your filters.' : 'No tasks.'}</p>
                    {hasFilters && (
                      <Button
                        type='button'
                        variant='outline'
                        size='sm'
                        onClick={resetFilters}
                      >
                        Clear filters
                      </Button>
                    )}
                  </div>
                </TableCell>
              </TableRow>
            )}
          </TableBody>
        </Table>
      </div>
      <DataTablePagination
        table={table}
        className='mt-auto flex-wrap gap-2 tabular-nums'
      />
      <DataTableBulkActions table={bulkTable} />
    </div>
  )
}
