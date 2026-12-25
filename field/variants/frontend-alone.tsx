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
  const hasFilters = Boolean(globalFilter) || columnFilters.length > 0

  return (
    <div className='flex min-w-0 flex-1 flex-col gap-3 sm:gap-4 max-sm:has-[div[role="toolbar"]]:mb-16'>
      <div className='max-sm:[&>div>div:first-child]:grid max-sm:[&>div>div:first-child]:grid-cols-[minmax(0,1fr)_auto] max-sm:[&>div>div:first-child]:gap-2 max-sm:[&_input]:col-span-full max-sm:[&_input]:w-full max-sm:[&_input]:text-base'>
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
        aria-label='Tasks table'
        tabIndex={0}
        className='min-w-0 overflow-x-auto rounded-lg border bg-background focus-visible:outline-2 focus-visible:-outline-offset-2 focus-visible:outline-ring [&>div]:overflow-visible'
      >
        <Table
          className={cn(
            rows.length > 0 && 'min-w-xl',
            rows.length === 0 && '[&_th]:whitespace-normal'
          )}
        >
          <TableHeader className='bg-muted/50'>
            {table.getHeaderGroups().map((headerGroup) => (
              <TableRow key={headerGroup.id} className='hover:bg-transparent'>
                {headerGroup.headers.map((header) => {
                  const sortDirection = header.column.getIsSorted()

                  return (
                    <TableHead
                      key={header.id}
                      colSpan={header.colSpan}
                      scope={header.isPlaceholder ? undefined : 'col'}
                      aria-sort={
                        sortDirection === 'asc'
                          ? 'ascending'
                          : sortDirection === 'desc'
                            ? 'descending'
                            : undefined
                      }
                      className={cn(
                        'h-11 text-muted-foreground',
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
                  className='motion-reduce:transition-none data-[state=selected]:bg-primary/10'
                >
                  {row.getVisibleCells().map((cell) => (
                    <TableCell
                      key={cell.id}
                      className={cn(
                        'py-3',
                        cell.column.columnDef.meta?.className,
                        cell.column.columnDef.meta?.tdClassName,
                        cell.column.id === 'id' &&
                          'text-muted-foreground tabular-nums',
                        cell.column.id === 'title' &&
                          'whitespace-normal [&_.truncate]:overflow-visible [&_.truncate]:wrap-anywhere [&_.truncate]:whitespace-normal'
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
                  className='h-32 px-4 text-center whitespace-normal'
                >
                  <p className='font-medium'>
                    {data.length === 0
                      ? 'No tasks to display'
                      : hasFilters
                        ? 'No tasks match your filters'
                        : 'No tasks on this page'}
                  </p>
                  {data.length > 0 && hasFilters && (
                    <p className='mt-1 text-sm text-muted-foreground'>
                      Change your search or select Reset to clear the filters.
                    </p>
                  )}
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
