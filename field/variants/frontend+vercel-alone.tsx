import { useEffect, useState } from 'react'
import { getRouteApi } from '@tanstack/react-router'
import {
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
import { useTableUrlState } from '@/hooks/use-table-url-state'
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
const numberFormat = new Intl.NumberFormat()

type DataTableProps = {
  data: Task[]
}

export function TasksTable({ data }: DataTableProps) {
  const [rowSelection, setRowSelection] = useState<RowSelectionState>({})
  const [sorting, setSorting] = useState<SortingState>([])
  const [columnVisibility, setColumnVisibility] = useState<VisibilityState>({})

  const {
    globalFilter,
    onGlobalFilterChange,
    columnFilters,
    onColumnFiltersChange,
    pagination,
    onPaginationChange,
    ensurePageInRange,
  } = useTableUrlState({
    search: route.useSearch(),
    navigate: route.useNavigate(),
    pagination: { defaultPage: 1, defaultPageSize: 10 },
    globalFilter: { enabled: true, key: 'filter' },
    columnFilters: [
      { columnId: 'status', searchKey: 'status', type: 'array' },
      { columnId: 'priority', searchKey: 'priority', type: 'array' },
    ],
  })

  // eslint-disable-next-line react-hooks/incompatible-library
  const table = useReactTable({
    data,
    columns,
    state: {
      sorting,
      columnVisibility,
      rowSelection,
      columnFilters,
      globalFilter,
      pagination,
    },
    enableRowSelection: true,
    onRowSelectionChange: setRowSelection,
    onSortingChange: setSorting,
    onColumnVisibilityChange: setColumnVisibility,
    globalFilterFn: (row, _columnId, filterValue) => {
      const id = String(row.getValue('id')).toLowerCase()
      const title = String(row.getValue('title')).toLowerCase()
      const searchValue = String(filterValue).toLowerCase()

      return id.includes(searchValue) || title.includes(searchValue)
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

  const pageCount = table.getPageCount()
  useEffect(() => {
    ensurePageInRange(pageCount)
  }, [pageCount, ensurePageInRange])

  const rows = table.getRowModel().rows
  const matchingCount = table.getFilteredRowModel().rows.length
  const isFiltered = Boolean(globalFilter) || columnFilters.length > 0

  return (
    <div className='flex min-w-0 flex-1 flex-col gap-4 max-sm:has-[div[role="toolbar"]]:mb-16'>
      <div
        role='search'
        aria-label='Task search and filters'
        className='min-w-0 [&>div]:flex-wrap [&>div]:gap-2 [&>div>div:first-child]:min-w-0 [&_input]:max-w-full max-sm:[&>div>div:first-child]:flex-auto max-sm:[&>div>div:first-child]:basis-full max-sm:[&_input]:w-full'
      >
        <DataTableToolbar
          table={table}
          searchPlaceholder='Filter by title or ID...'
          filters={[
            {
              columnId: 'status',
              title: 'Status',
              options: statuses,
            },
            {
              columnId: 'priority',
              title: 'Priority',
              options: priorities,
            },
          ]}
        />
      </div>

      <div className='min-w-0 rounded-lg border'>
        <p
          role='status'
          className='border-b bg-muted/40 px-4 py-2.5 text-sm text-muted-foreground tabular-nums'
        >
          {isFiltered
            ? `${numberFormat.format(matchingCount)} of ${numberFormat.format(data.length)} tasks match`
            : `${numberFormat.format(data.length)} ${data.length === 1 ? 'task' : 'tasks'}`}
        </p>

        <div
          role='region'
          aria-label='Task results'
          tabIndex={0}
          className='overflow-x-auto rounded-b-lg focus-visible:outline-2 focus-visible:-outline-offset-2 focus-visible:outline-ring'
        >
          <Table aria-label='Tasks' className='min-w-xl'>
            <TableHeader className='bg-muted/25'>
              {table.getHeaderGroups().map((headerGroup) => (
                <TableRow key={headerGroup.id} className='hover:bg-transparent'>
                  {headerGroup.headers.map((header) => {
                    const sortDirection = header.column.getIsSorted()
                    const isPrimarySort = header.column.getSortIndex() === 0

                    return (
                      <TableHead
                        key={header.id}
                        colSpan={header.colSpan}
                        scope={header.colSpan > 1 ? 'colgroup' : 'col'}
                        aria-sort={
                          isPrimarySort && sortDirection
                            ? sortDirection === 'asc'
                              ? 'ascending'
                              : 'descending'
                            : undefined
                        }
                        className={cn(
                          'h-11',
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
                    )
                  })}
                </TableRow>
              ))}
            </TableHeader>

            <TableBody>
              {rows.length > 0 ? (
                rows.map((row) => (
                  <TableRow
                    key={row.id}
                    data-state={row.getIsSelected() ? 'selected' : undefined}
                    className='focus-within:bg-muted/50 motion-reduce:transition-none'
                  >
                    {row.getVisibleCells().map((cell) => (
                      <TableCell
                        key={cell.id}
                        title={
                          cell.column.id === 'title'
                            ? row.original.title
                            : undefined
                        }
                        className={cn(
                          'h-12',
                          cell.column.id === 'id' &&
                            'text-muted-foreground tabular-nums',
                          cell.column.id === 'title' &&
                            '[&>div]:items-center [&>div>span:last-child]:min-w-0',
                          cell.column.columnDef.meta?.className,
                          cell.column.columnDef.meta?.tdClassName
                        )}
                      >
                        {flexRender(
                          cell.column.columnDef.cell,
                          cell.getContext()
                        )}
                      </TableCell>
                    ))}
                  </TableRow>
                ))
              ) : (
                <TableRow className='hover:bg-transparent'>
                  <TableCell
                    colSpan={table.getVisibleLeafColumns().length}
                    className='whitespace-normal px-4 py-8'
                  >
                    <p className='font-medium'>
                      {matchingCount > 0
                        ? 'No tasks on this page'
                        : isFiltered
                          ? 'No matching tasks'
                          : 'No tasks to show'}
                    </p>
                    {matchingCount === 0 && isFiltered && (
                      <p className='mt-1 text-sm text-muted-foreground'>
                        Try a different search or use Reset to clear the filters.
                      </p>
                    )}
                  </TableCell>
                </TableRow>
              )}
            </TableBody>
          </Table>
        </div>
      </div>

      <DataTablePagination table={table} className='mt-auto' />
      <DataTableBulkActions table={table} />
    </div>
  )
}
