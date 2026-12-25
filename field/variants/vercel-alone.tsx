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
const numberFormat = new Intl.NumberFormat()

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

  const { rows } = table.getRowModel()
  const matchingTaskCount = table.getFilteredRowModel().rows.length
  const pageStart = pagination.pageIndex * pagination.pageSize
  const visibleColumnCount = table.getVisibleLeafColumns().length
  const primarySort = sorting[0]

  let emptyMessage = 'No tasks on this page.'
  if (data.length === 0) {
    emptyMessage = 'No tasks to display.'
  } else if (matchingTaskCount === 0) {
    emptyMessage = 'No tasks match. Try a different search or reset the filters.'
  }

  return (
    <div
      className={cn(
        'max-sm:has-[div[role="toolbar"]]:mb-16',
        'flex min-w-0 flex-1 flex-col gap-4'
      )}
    >
      <div className='[&>div]:flex-wrap [&>div]:gap-2 [&>div>div:first-child]:min-w-0'>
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

      <p
        role='status'
        aria-atomic='true'
        className='text-sm text-muted-foreground tabular-nums'
      >
        {rows.length > 0
          ? `Showing ${numberFormat.format(pageStart + 1)}–${numberFormat.format(
              pageStart + rows.length
            )} of ${numberFormat.format(matchingTaskCount)} ${
              matchingTaskCount === 1 ? 'task' : 'tasks'
            }`
          : emptyMessage}
      </p>

      <div
        role='region'
        aria-label='Task results'
        tabIndex={0}
        className='min-w-0 overflow-x-auto rounded-md border focus-visible:ring-2 focus-visible:ring-ring focus-visible:ring-inset [&>div]:overflow-visible'
      >
        <Table className='min-w-xl'>
          <caption className='sr-only'>Tasks</caption>
          <TableHeader>
            {table.getHeaderGroups().map((headerGroup) => (
              <TableRow key={headerGroup.id}>
                {headerGroup.headers.map((header) => {
                  const { column } = header
                  const isPrimarySort =
                    !header.isPlaceholder && primarySort?.id === column.id

                  return (
                    <TableHead
                      key={header.id}
                      colSpan={header.colSpan}
                      scope={
                        header.isPlaceholder
                          ? undefined
                          : header.colSpan > 1
                            ? 'colgroup'
                            : 'col'
                      }
                      aria-sort={
                        isPrimarySort
                          ? primarySort.desc
                            ? 'descending'
                            : 'ascending'
                          : undefined
                      }
                      className={cn(
                        column.columnDef.meta?.className,
                        column.columnDef.meta?.thClassName
                      )}
                    >
                      {header.isPlaceholder ? null : column.id === 'actions' ? (
                        <span className='sr-only'>Actions</span>
                      ) : (
                        flexRender(column.columnDef.header, header.getContext())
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
                >
                  {row.getVisibleCells().map((cell) => (
                    <TableCell
                      key={cell.id}
                      translate={cell.column.id === 'id' ? 'no' : undefined}
                      className={cn(
                        cell.column.columnDef.meta?.className,
                        cell.column.columnDef.meta?.tdClassName,
                        cell.column.id === 'id' && 'tabular-nums',
                        cell.column.id === 'title' &&
                          '[&_.truncate]:min-w-0 [&_.truncate]:whitespace-normal [&_.truncate]:break-words'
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
              <TableRow>
                <TableCell
                  colSpan={visibleColumnCount}
                  className='h-24 whitespace-normal text-center text-muted-foreground'
                >
                  {matchingTaskCount === 0 ? 'No matching rows' : 'No rows on this page'}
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
