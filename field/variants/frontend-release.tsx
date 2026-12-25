import { useEffect, useState } from 'react'
import { getRouteApi } from '@tanstack/react-router'
import {
  type ColumnFiltersState,
  type OnChangeFn,
  type PaginationState,
  type RowSelectionState,
  type SortingState,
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

type DataTableProps = {
  data: Task[]
}

type TasksSearch = ReturnType<typeof route.useSearch>

const DEFAULT_PAGE_SIZE = 10
const SEARCH_PLACEHOLDER = 'Filter by title or ID...'

function positiveInteger(value: number | undefined, fallback: number) {
  return value !== undefined && Number.isSafeInteger(value) && value > 0
    ? value
    : fallback
}

function getColumnFilters(search: TasksSearch): ColumnFiltersState {
  const filters: ColumnFiltersState = []

  if (search.status?.length) {
    filters.push({ id: 'status', value: search.status })
  }
  if (search.priority?.length) {
    filters.push({ id: 'priority', value: search.priority })
  }

  return filters
}

function getFacetValues<Value extends string>(
  filters: ColumnFiltersState,
  id: string,
  options: readonly { value: Value }[]
): Value[] | undefined {
  const value: unknown = filters.find((filter) => filter.id === id)?.value
  if (!Array.isArray(value)) return undefined

  const selected = options
    .filter((option) => value.includes(option.value))
    .map((option) => option.value)

  return selected.length ? selected : undefined
}

export function TasksTable({ data }: DataTableProps) {
  const search = route.useSearch()
  const navigate = route.useNavigate()
  const [sorting, setSorting] = useState<SortingState>([])
  const [columnVisibility, setColumnVisibility] = useState<VisibilityState>({})
  const [selection, setSelection] = useState<{
    scope: string
    rows: RowSelectionState
  }>({ scope: '', rows: {} })

  const globalFilter = search.filter ?? ''
  const columnFilters = getColumnFilters(search)
  const pagination: PaginationState = {
    pageIndex: positiveInteger(search.page, 1) - 1,
    pageSize: positiveInteger(search.pageSize, DEFAULT_PAGE_SIZE),
  }

  function clearFilters() {
    void navigate({
      search: (previous) =>
        Object.assign({}, previous, {
          page: undefined,
          filter: undefined,
          status: undefined,
          priority: undefined,
        } satisfies Partial<TasksSearch>),
    })
  }

  const onGlobalFilterChange: OnChangeFn<string> = (updater) => {
    void navigate({
      replace: true,
      search: (previous) => {
        const current = previous.filter ?? ''
        const next = typeof updater === 'function' ? updater(current) : updater

        return Object.assign({}, previous, {
          filter: next || undefined,
          page: undefined,
        } satisfies Partial<TasksSearch>)
      },
    })
  }

  const onColumnFiltersChange: OnChangeFn<ColumnFiltersState> = (updater) => {
    void navigate({
      search: (previous) => {
        const current = getColumnFilters(previous)
        const next = typeof updater === 'function' ? updater(current) : updater

        return Object.assign({}, previous, {
          status: getFacetValues(next, 'status', statuses),
          priority: getFacetValues(next, 'priority', priorities),
          page: undefined,
        } satisfies Partial<TasksSearch>)
      },
    })
  }

  const onPaginationChange: OnChangeFn<PaginationState> = (updater) => {
    const rowCount = table.getPrePaginationRowModel().rows.length

    void navigate({
      search: (previous) => {
        const pageSize = positiveInteger(previous.pageSize, DEFAULT_PAGE_SIZE)
        const lastPageIndex = Math.max(0, Math.ceil(rowCount / pageSize) - 1)
        const current = {
          pageIndex: Math.min(
            positiveInteger(previous.page, 1) - 1,
            lastPageIndex
          ),
          pageSize,
        }
        const next = typeof updater === 'function' ? updater(current) : updater
        const nextSize = positiveInteger(next.pageSize, pageSize)
        const nextLastIndex = Math.max(0, Math.ceil(rowCount / nextSize) - 1)
        const nextIndex = Math.min(
          nextLastIndex,
          Math.max(0, Number.isSafeInteger(next.pageIndex) ? next.pageIndex : 0)
        )

        return Object.assign({}, previous, {
          page: nextIndex === 0 ? undefined : nextIndex + 1,
          pageSize: nextSize === DEFAULT_PAGE_SIZE ? undefined : nextSize,
        } satisfies Partial<TasksSearch>)
      },
    })
  }

  // eslint-disable-next-line react-hooks/incompatible-library
  const table = useReactTable({
    data,
    columns,
    getRowId: (task) => task.id,
    state: {
      sorting,
      columnVisibility,
      rowSelection: selection.rows,
      columnFilters,
      globalFilter,
      pagination,
    },
    autoResetPageIndex: false,
    enableRowSelection: true,
    onRowSelectionChange: (updater) => {
      setSelection((current) => {
        if (current.scope !== selection.scope) return current

        const next =
          typeof updater === 'function' ? updater(current.rows) : updater
        const rows = Object.fromEntries(
          pageRows.filter((row) => next[row.id]).map((row) => [row.id, true])
        )

        return { scope: current.scope, rows }
      })
    },
    onSortingChange: setSorting,
    onColumnVisibilityChange: setColumnVisibility,
    globalFilterFn: (row, _columnId, value: string) => {
      const query = value.trim().toLowerCase()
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
    onPaginationChange,
    onGlobalFilterChange,
    onColumnFiltersChange,
  })

  const pageCount = Math.max(1, table.getPageCount())
  const page = Math.min(pagination.pageIndex + 1, pageCount)
  const pageRows = table.getRowModel().rows
  const scope = JSON.stringify([
    globalFilter,
    search.status ?? [],
    search.priority ?? [],
    pagination,
    sorting,
    pageRows.map((row) => row.id),
  ])

  if (selection.scope !== scope) {
    setSelection({ scope, rows: {} })
  }

  useEffect(() => {
    if (
      (search.page === undefined || search.page === page) &&
      (search.pageSize === undefined || search.pageSize === pagination.pageSize)
    ) {
      return
    }

    void navigate({
      replace: true,
      search: (previous) => {
        if (previous.page !== search.page || previous.pageSize !== search.pageSize) {
          return previous
        }

        return Object.assign({}, previous, {
          page: page === 1 ? undefined : page,
          pageSize:
            pagination.pageSize === DEFAULT_PAGE_SIZE
              ? undefined
              : pagination.pageSize,
        } satisfies Partial<TasksSearch>)
      },
    })
  }, [navigate, page, pagination.pageSize, search.page, search.pageSize])

  const hasFilters = Boolean(globalFilter || columnFilters.length)
  const selectedCount = pageRows.filter((row) => row.getIsSelected()).length

  return (
    <div className='flex min-w-0 flex-1 flex-col gap-4 max-sm:has-[div[role="toolbar"]]:mb-16'>
      <div
        className='min-w-0 [&>div]:flex-wrap [&>div]:gap-2 [&>div>div:first-child]:min-w-0 [&>div>div:first-child]:flex-wrap [&>div>div:first-child]:gap-2'
        onKeyDown={(event) => {
          const target = event.target
          if (
            event.key === 'Escape' &&
            !event.defaultPrevented &&
            !event.nativeEvent.isComposing &&
            event.nativeEvent.keyCode !== 229 &&
            target instanceof HTMLInputElement &&
            target.placeholder === SEARCH_PLACEHOLDER &&
            globalFilter
          ) {
            event.preventDefault()
            event.stopPropagation()
            table.setGlobalFilter('')
          }
        }}
      >
        <DataTableToolbar
          table={table}
          searchPlaceholder={SEARCH_PLACEHOLDER}
          filters={[
            { columnId: 'status', title: 'Status', options: statuses },
            { columnId: 'priority', title: 'Priority', options: priorities },
          ]}
        />
      </div>

      <div
        role='region'
        aria-label='Tasks'
        tabIndex={0}
        className='min-w-0 overflow-x-auto rounded-md border focus-visible:outline-2 focus-visible:outline-ring'
      >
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
            {pageRows.map((row) => (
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
                    title={cell.column.id === 'title' ? row.original.title : undefined}
                  >
                    {flexRender(cell.column.columnDef.cell, cell.getContext())}
                  </TableCell>
                ))}
              </TableRow>
            ))}
            {pageRows.length === 0 && (
              <TableRow>
                <TableCell
                  colSpan={table.getVisibleLeafColumns().length}
                  className='h-24 text-center'
                >
                  {pagination.pageIndex + 1 !== page ? (
                    'Loading page…'
                  ) : hasFilters ? (
                    <div className='flex flex-col items-center gap-2'>
                      <span>No tasks match your filters.</span>
                      <Button variant='outline' size='sm' onClick={clearFilters}>
                        Clear filters
                      </Button>
                    </div>
                  ) : (
                    'No tasks.'
                  )}
                </TableCell>
              </TableRow>
            )}
          </TableBody>
        </Table>
      </div>

      <div className='min-w-0'>
        <p aria-live='polite' className='text-sm text-muted-foreground'>
          {selectedCount > 0 ? `${selectedCount} selected on this page` : ''}
        </p>
        <DataTablePagination table={table} className='mt-2 flex-wrap gap-y-2' />
      </div>
      <DataTableBulkActions key={scope} table={table} />
    </div>
  )
}
