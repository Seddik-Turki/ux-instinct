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

const taskRoute = '/_authenticated/tasks/'
const route = getRouteApi(taskRoute)

type TaskSearch = ReturnType<typeof route.useSearch>

type DataTableProps = {
  data: Task[]
}

type PageSelection = {
  scope: string
  rows: RowSelectionState
}

const emptySelection: RowSelectionState = {}

const filters = [
  { columnId: 'status', title: 'Status', options: statuses },
  { columnId: 'priority', title: 'Priority', options: priorities },
]

function positiveInteger(value: number | undefined, fallback: number) {
  return value !== undefined && Number.isSafeInteger(value) && value > 0
    ? value
    : fallback
}

function getPagination(search: TaskSearch): PaginationState {
  return {
    pageIndex: positiveInteger(search.page, 1) - 1,
    pageSize: positiveInteger(search.pageSize, 10),
  }
}

function getColumnFilters(search: TaskSearch): ColumnFiltersState {
  const result: ColumnFiltersState = []
  if (search.status?.length) {
    result.push({ id: 'status', value: search.status })
  }
  if (search.priority?.length) {
    result.push({ id: 'priority', value: search.priority })
  }
  return result
}

function getFacetValues<T extends string>(
  columnFilters: ColumnFiltersState,
  columnId: string,
  options: readonly { value: T }[]
): T[] | undefined {
  const value = columnFilters.find((filter) => filter.id === columnId)?.value
  if (!Array.isArray(value)) return undefined

  const values = options
    .filter((option) => value.includes(option.value))
    .map((option) => option.value)

  return values.length ? values : undefined
}

function keepVisibleSelection(
  selection: RowSelectionState,
  visibleIds: ReadonlySet<string>
): RowSelectionState {
  const ids = Object.keys(selection)
  const selectedIds = ids.filter((id) => selection[id] && visibleIds.has(id))
  if (selectedIds.length === ids.length) return selection

  return Object.fromEntries(selectedIds.map((id) => [id, true]))
}

export function TasksTable({ data }: DataTableProps) {
  const search = route.useSearch()
  const navigate = route.useNavigate()
  const [selection, setSelection] = useState<PageSelection>({
    scope: '',
    rows: emptySelection,
  })
  const [sorting, setSorting] = useState<SortingState>([])
  const [columnVisibility, setColumnVisibility] = useState<VisibilityState>({})

  const globalFilter = search.filter ?? ''
  const columnFilters = getColumnFilters(search)
  const pagination = getPagination(search)
  const scope = JSON.stringify([
    globalFilter,
    search.status ?? [],
    search.priority ?? [],
    pagination.pageIndex,
    pagination.pageSize,
  ])
  const rowSelection = selection.scope === scope ? selection.rows : emptySelection

  const onGlobalFilterChange: OnChangeFn<string> = (updater) => {
    void navigate({
      to: taskRoute,
      search: (previous: TaskSearch) => {
        const filter = functionalUpdate(updater, previous.filter ?? '')
        return {
          ...previous,
          filter: filter || undefined,
          page: undefined,
        }
      },
    })
  }

  const onColumnFiltersChange: OnChangeFn<ColumnFiltersState> = (updater) => {
    void navigate({
      to: taskRoute,
      search: (previous: TaskSearch) => {
        const next = functionalUpdate(updater, getColumnFilters(previous))
        return {
          ...previous,
          status: getFacetValues(next, 'status', statuses),
          priority: getFacetValues(next, 'priority', priorities),
          page: undefined,
        }
      },
    })
  }

  const clearFilters = () => {
    void navigate({
      to: taskRoute,
      search: (previous: TaskSearch) => ({
        ...previous,
        filter: undefined,
        status: undefined,
        priority: undefined,
        page: undefined,
      }),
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
      rowSelection,
      columnFilters,
      globalFilter,
      pagination,
    },
    autoResetPageIndex: false,
    enableRowSelection: true,
    onRowSelectionChange: (updater) => {
      const visibleIds = new Set(table.getRowModel().rows.map((row) => row.id))
      setSelection((current) => {
        const rows = current.scope === scope ? current.rows : emptySelection
        return {
          scope,
          rows: keepVisibleSelection(functionalUpdate(updater, rows), visibleIds),
        }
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
    onGlobalFilterChange,
    onColumnFiltersChange,
    onPaginationChange: (updater) => {
      const rowCount = table.getPrePaginationRowModel().rows.length
      void navigate({
        to: taskRoute,
        search: (previous: TaskSearch) => {
          const current = getPagination(previous)
          const next = functionalUpdate(updater, current)
          const pageSize = positiveInteger(next.pageSize, current.pageSize)
          const lastPage = Math.max(1, Math.ceil(rowCount / pageSize))
          const page = Math.min(
            positiveInteger(next.pageIndex + 1, 1),
            lastPage
          )

          return {
            ...previous,
            page: page === 1 ? undefined : page,
            pageSize: pageSize === 10 ? undefined : pageSize,
          }
        },
      })
    },
  })

  const pageCount = table.getPageCount()
  const lastPage = Math.max(1, pageCount)
  const visibleRows = table.getRowModel().rows
  const visibleSelection = keepVisibleSelection(
    rowSelection,
    new Set(visibleRows.map((row) => row.id))
  )

  if (selection.scope !== scope || visibleSelection !== rowSelection) {
    setSelection({ scope, rows: visibleSelection })
  }

  useEffect(() => {
    const invalidPage =
      search.page !== undefined && search.page !== pagination.pageIndex + 1
    const invalidPageSize =
      search.pageSize !== undefined && search.pageSize !== pagination.pageSize
    if (!invalidPage && !invalidPageSize && pagination.pageIndex < lastPage) {
      return
    }

    void navigate({
      to: taskRoute,
      replace: true,
      search: (previous: TaskSearch) => {
        const current = getPagination(previous)
        const page = Math.min(current.pageIndex + 1, lastPage)
        return {
          ...previous,
          page: page === 1 ? undefined : page,
          pageSize: current.pageSize === 10 ? undefined : current.pageSize,
        }
      },
    })
  }, [
    lastPage,
    navigate,
    pagination.pageIndex,
    pagination.pageSize,
    search.page,
    search.pageSize,
  ])

  const selectedCount = Object.keys(visibleSelection).length
  const hasFilters = Boolean(globalFilter || columnFilters.length)
  const pageOutOfRange = pagination.pageIndex >= lastPage

  return (
    <div
      className={cn(
        'max-sm:has-[div[role="toolbar"]]:mb-16',
        'flex min-w-0 flex-1 flex-col gap-4'
      )}
    >
      <div
        className='min-w-0 [&>div]:flex-wrap [&>div]:gap-2 [&>div>div:first-child]:flex-wrap [&>div>div:first-child]:gap-y-2'
        onKeyDown={(event) => {
          if (
            event.key === 'Escape' &&
            !event.defaultPrevented &&
            !event.nativeEvent.isComposing &&
            event.target instanceof HTMLInputElement &&
            event.target.placeholder === 'Filter by title or ID...' &&
            globalFilter
          ) {
            event.preventDefault()
            table.setGlobalFilter('')
          }
        }}
      >
        <DataTableToolbar
          table={table}
          searchPlaceholder='Filter by title or ID...'
          filters={filters}
        />
      </div>

      <div
        role='status'
        aria-live='polite'
        className='text-sm text-muted-foreground tabular-nums'
      >
        {selectedCount > 0
          ? `${selectedCount} of ${visibleRows.length} tasks selected on this page`
          : pageCount === 0
            ? '0 matching tasks'
            : `Page ${Math.min(pagination.pageIndex + 1, lastPage)} of ${pageCount}`}
      </div>

      <div className='min-w-0 max-w-full overflow-hidden rounded-md border'>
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
            {visibleRows.length ? (
              visibleRows.map((row) => (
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
                  className='h-24 p-0'
                >
                  <div className='sticky start-0 flex w-56 flex-col items-center gap-2 px-4 py-4 text-center sm:w-full'>
                    <p className='text-sm text-muted-foreground'>
                      {pageOutOfRange
                        ? 'Returning to an available page…'
                        : hasFilters
                          ? 'No tasks match your filters.'
                          : 'No tasks to display.'}
                    </p>
                    {hasFilters && !pageOutOfRange && (
                      <Button variant='outline' size='sm' onClick={clearFilters}>
                        Clear Filters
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
        className='mt-auto min-w-0 flex-wrap gap-y-2 [&>div]:flex-wrap [&>div]:gap-y-2'
      />
      <DataTableBulkActions table={table} />
    </div>
  )
}
