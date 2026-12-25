import { useEffect, useState } from 'react'
import { getRouteApi } from '@tanstack/react-router'
import {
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

type DataTableProps = {
  data: Task[]
}

export function TasksTable({ data }: DataTableProps) {
  const [rowSelection, setRowSelection] = useState({})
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
  const hasFilters = Boolean(globalFilter || columnFilters.length)

  return (
    <div className='flex min-w-0 flex-1 flex-col gap-4 max-sm:has-[div[role="toolbar"]]:mb-16'>
      <div className='min-w-0 max-sm:[&>div]:items-start max-sm:[&>div]:gap-2 max-sm:[&_input]:w-52 max-sm:[&_input]:max-w-full'>
        <DataTableToolbar
          table={table}
          searchPlaceholder='Filter by title or ID...'
          filters={[
            { columnId: 'status', title: 'Status', options: statuses },
            { columnId: 'priority', title: 'Priority', options: priorities },
          ]}
        />
      </div>

      <div
        role='region'
        aria-label='Task list'
        tabIndex={0}
        className='min-w-0 overflow-x-auto rounded-lg border border-border bg-background focus-visible:outline-2 focus-visible:outline-offset-2 focus-visible:outline-ring [&>div]:overflow-visible'
      >
        <Table className='min-w-xl'>
          <caption className='sr-only'>Tasks</caption>
          <TableHeader className='bg-muted/60'>
            {table.getHeaderGroups().map((headerGroup) => (
              <TableRow key={headerGroup.id} className='hover:bg-transparent'>
                {headerGroup.headers.map((header) => {
                  const sortDirection = header.column.getIsSorted()
                  const isPrimarySort = sorting[0]?.id === header.column.id

                  return (
                    <TableHead
                      key={header.id}
                      scope={header.colSpan > 1 ? 'colgroup' : 'col'}
                      colSpan={header.colSpan}
                      aria-sort={
                        !header.isPlaceholder && isPrimarySort && sortDirection
                          ? sortDirection === 'asc'
                            ? 'ascending'
                            : 'descending'
                          : undefined
                      }
                      className={cn(
                        'h-11 text-foreground',
                        header.column.id === 'select' && 'w-11 ps-3',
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
                  data-state={row.getIsSelected() && 'selected'}
                  className='focus-within:bg-muted/50 data-[state=selected]:bg-accent data-[state=selected]:text-accent-foreground'
                >
                  {row.getVisibleCells().map((cell) => (
                    <TableCell
                      key={cell.id}
                      className={cn(
                        'h-12 align-middle',
                        cell.column.id === 'select' && 'ps-3',
                        cell.column.id === 'id' &&
                          'tabular-nums text-muted-foreground',
                        cell.column.id === 'title' &&
                          '[&_.truncate]:min-w-0 sm:[&_.truncate]:whitespace-normal sm:[&_.truncate]:break-words',
                        cell.column.id === 'priority' &&
                          'whitespace-nowrap',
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
                  className='h-28 px-4 text-start sm:text-center'
                >
                  <div role='status' className='max-w-64 whitespace-normal sm:mx-auto'>
                    {hasFilters ? (
                      <>
                        <p className='font-medium'>No matching tasks</p>
                        <p className='mt-1 text-sm text-muted-foreground'>
                          Try another search or use Reset to clear the filters.
                        </p>
                      </>
                    ) : (
                      <p className='font-medium'>No tasks to display</p>
                    )}
                  </div>
                </TableCell>
              </TableRow>
            )}
          </TableBody>
        </Table>
      </div>

      <DataTablePagination table={table} className='mt-auto' />
      <DataTableBulkActions table={table} />
    </div>
  )
}
