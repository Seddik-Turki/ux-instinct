import { useEffect, useLayoutEffect, useRef, useState } from 'react'
import { getRouteApi } from '@tanstack/react-router'
import {
  type ColumnFiltersState,
  type PaginationState,
  type RowSelectionState,
  type SortingState,
  type Updater,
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
const searchPlaceholder = 'Filter by title or ID...'
const defaultPageSize = 10
const deleteFormId = 'tasks-multi-delete-form'
const deleteTriggerSelector = 'button[aria-label="Delete selected tasks"]'

type DataTableProps = {
  data: Task[]
}

type TaskSearch = ReturnType<typeof route.useSearch>
type Selection = Map<string, symbol>

function positiveInteger(value: number | undefined, fallback: number) {
  return value !== undefined && Number.isSafeInteger(value) && value > 0
    ? value
    : fallback
}

function readPagination(search: TaskSearch): PaginationState {
  return {
    pageIndex: positiveInteger(search.page, 1) - 1,
    pageSize: positiveInteger(search.pageSize, defaultPageSize),
  }
}

function readColumnFilters(search: TaskSearch): ColumnFiltersState {
  const filters: ColumnFiltersState = []

  if (search.status?.length) {
    filters.push({ id: 'status', value: search.status })
  }

  if (search.priority?.length) {
    filters.push({ id: 'priority', value: search.priority })
  }

  return filters
}

function toRowSelection(selection: Selection): RowSelectionState {
  return Object.fromEntries([...selection.keys()].map((id) => [id, true]))
}

// The existing toolbar resets search and facets in two calls from one click.
function useTaskSearchUpdate(navigate: ReturnType<typeof route.useNavigate>) {
  const pending = useRef<Array<(search: TaskSearch) => TaskSearch>>([])

  return (update: (search: TaskSearch) => TaskSearch) => {
    pending.current.push(update)
    if (pending.current.length !== 1) return

    queueMicrotask(() => {
      const updates = pending.current
      pending.current = []
      void navigate({
        search: (previous) =>
          updates.reduce((search, apply) => apply(search), previous),
      })
    })
  }
}

export function TasksTable({ data }: DataTableProps) {
  const search = route.useSearch()
  const navigate = route.useNavigate()
  const updateSearch = useTaskSearchUpdate(navigate)
  const [sorting, setSorting] = useState<SortingState>([])
  const [columnVisibility, setColumnVisibility] = useState<VisibilityState>({})
  const [selection, setSelection] = useState<{
    scope: string
    entries: Selection
  }>({ scope: '', entries: new Map() })
  const [bulkDialogRevision, setBulkDialogRevision] = useState(0)
  const bulkContainer = useRef<HTMLDivElement>(null)
  const restoreDeleteFocus = useRef(false)

  const globalFilter = search.filter ?? ''
  const columnFilters = readColumnFilters(search)
  const requestedPagination = readPagination(search)
  const scope = JSON.stringify([
    globalFilter,
    [...(search.status ?? [])].sort(),
    [...(search.priority ?? [])].sort(),
    requestedPagination.pageIndex,
    requestedPagination.pageSize,
    sorting,
  ])
  const scopedSelection =
    selection.scope === scope ? selection.entries : new Map<string, symbol>()

  function clearFilters() {
    updateSearch((previous) => ({
      ...previous,
      filter: undefined,
      status: undefined,
      priority: undefined,
      page: undefined,
    }))
  }

  // eslint-disable-next-line react-hooks/incompatible-library
  const table = useReactTable({
    data,
    columns,
    getRowId: (task) => task.id,
    state: {
      sorting,
      columnVisibility,
      rowSelection: toRowSelection(scopedSelection),
      columnFilters,
      globalFilter,
      pagination: requestedPagination,
    },
    enableRowSelection: true,
    autoResetPageIndex: false,
    onRowSelectionChange: (updater: Updater<RowSelectionState>) => {
      const visibleIds = table.getRowModel().rows.map((row) => row.id)

      setSelection((current) => {
        const previous =
          current.scope === scope ? current.entries : new Map<string, symbol>()
        const next = functionalUpdate(updater, toRowSelection(previous))
        const entries = new Map<string, symbol>()

        for (const id of visibleIds) {
          if (Object.prototype.hasOwnProperty.call(next, id) && next[id]) {
            entries.set(id, previous.get(id) ?? Symbol(id))
          }
        }

        return { scope, entries }
      })
    },
    onSortingChange: setSorting,
    onColumnVisibilityChange: setColumnVisibility,
    onGlobalFilterChange: (updater: Updater<string>) => {
      updateSearch((previous) => {
        const filter = functionalUpdate(updater, previous.filter ?? '')
        if (filter === (previous.filter ?? '')) return previous

        return { ...previous, filter: filter || undefined, page: undefined }
      })
    },
    onColumnFiltersChange: (updater: Updater<ColumnFiltersState>) => {
      updateSearch((previous) => {
        const next = functionalUpdate(updater, readColumnFilters(previous))
        const status = next.find((filter) => filter.id === 'status')?.value
        const priority = next.find((filter) => filter.id === 'priority')?.value

        return {
          ...previous,
          status: Array.isArray(status)
            ? statuses
                .filter((option) => status.includes(option.value))
                .map((option) => option.value)
            : undefined,
          priority: Array.isArray(priority)
            ? priorities
                .filter((option) => priority.includes(option.value))
                .map((option) => option.value)
            : undefined,
          page: undefined,
        }
      })
    },
    onPaginationChange: (updater) => {
      const resultCount = table.getPrePaginationRowModel().rows.length

      updateSearch((previous) => {
        const current = readPagination(previous)
        const currentLastIndex = Math.max(
          0,
          Math.ceil(resultCount / current.pageSize) - 1
        )
        const next = functionalUpdate(updater, {
          ...current,
          pageIndex: Math.min(current.pageIndex, currentLastIndex),
        })
        const pageSize = positiveInteger(next.pageSize, current.pageSize)
        const lastIndex = Math.max(0, Math.ceil(resultCount / pageSize) - 1)
        const pageIndex = Math.min(
          lastIndex,
          Math.max(0, Math.trunc(next.pageIndex) || 0)
        )

        if (
          pageIndex === current.pageIndex &&
          pageSize === current.pageSize
        ) {
          return previous
        }

        return {
          ...previous,
          page: pageIndex > 0 ? pageIndex + 1 : undefined,
          pageSize: pageSize === defaultPageSize ? undefined : pageSize,
        }
      })
    },
    globalFilterFn: (row, _columnId, filterValue) => {
      const term = String(filterValue).trim().toLowerCase()
      return (
        row.original.id.toLowerCase().includes(term) ||
        row.original.title.toLowerCase().includes(term)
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
  const pageCount = Math.max(1, table.getPageCount())
  const pageIndex = Math.min(requestedPagination.pageIndex, pageCount - 1)
  const pageIsClamped = pageIndex !== requestedPagination.pageIndex
  const rows = table.getRowModel().rows
  const visibleIds = new Set(rows.map((row) => row.id))
  const visibleSelection = new Map(
    [...scopedSelection].filter(([id]) => visibleIds.has(id))
  )

  if (
    selection.scope !== scope ||
    visibleSelection.size !== scopedSelection.size
  ) {
    setSelection({ scope, entries: visibleSelection })
  }

  const rawPage = search.page
  const rawPageSize = search.pageSize
  const pageSize = requestedPagination.pageSize

  useEffect(() => {
    const invalidPage =
      rawPage !== undefined && positiveInteger(rawPage, 0) === 0
    const invalidPageSize =
      rawPageSize !== undefined && positiveInteger(rawPageSize, 0) === 0

    if (!pageIsClamped && !invalidPage && !invalidPageSize) return

    void navigate({
      replace: true,
      search: (previous) => {
        if (previous.page !== rawPage || previous.pageSize !== rawPageSize) {
          return previous
        }

        return {
          ...previous,
          page: pageIndex > 0 ? pageIndex + 1 : undefined,
          pageSize: pageSize === defaultPageSize ? undefined : pageSize,
        }
      },
    })
  }, [
    navigate,
    pageIndex,
    pageIsClamped,
    pageSize,
    rawPage,
    rawPageSize,
  ])

  const selectionKey = JSON.stringify([scope, [...visibleSelection.keys()].sort()])
  const selectedCount = visibleSelection.size

  useEffect(() => {
    if (!selectedCount) return

    let dialogWasOpen = false

    // The shared dialog keeps its input mounted in component state after close.
    // Its portal form identifies the dismissal without changing that component.
    const observer = new MutationObserver(() => {
      const form = document.getElementById(deleteFormId)

      if (form) {
        dialogWasOpen = true
      } else if (dialogWasOpen) {
        dialogWasOpen = false
        const active = document.activeElement
        restoreDeleteFocus.current =
          active === document.body ||
          Boolean(active?.matches(deleteTriggerSelector))
        setBulkDialogRevision((revision) => revision + 1)
      }
    })

    observer.observe(document.body, { childList: true, subtree: true })
    return () => observer.disconnect()
  }, [selectedCount, selectionKey])

  useLayoutEffect(() => {
    if (!restoreDeleteFocus.current) return

    restoreDeleteFocus.current = false
    bulkContainer.current
      ?.querySelector<HTMLButtonElement>(deleteTriggerSelector)
      ?.focus()
  }, [bulkDialogRevision])

  const paginationTable = { ...table, getPageCount: () => pageCount }
  const bulkTable = {
    ...table,
    // Each handler retains this render's selection. A later completion may
    // clear those entries only if they are still the same selection instance.
    resetRowSelection: () => {
      setSelection((current) => {
        if (current.scope !== scope) return current

        const entries = new Map(current.entries)

        for (const [id, revision] of visibleSelection) {
          if (entries.get(id) === revision) entries.delete(id)
        }

        return entries.size === current.entries.size
          ? current
          : { scope, entries }
      })
    },
  }

  const hasFilters = Boolean(globalFilter || columnFilters.length)
  const firstRow = requestedPagination.pageIndex * pageSize + 1

  return (
    <div
      className={cn(
        'max-sm:has-[div[role="toolbar"]]:mb-16',
        'flex min-w-0 flex-1 flex-col gap-4'
      )}
    >
      <div
        onKeyDown={(event) => {
          const target = event.target
          if (
            event.key === 'Escape' &&
            !event.defaultPrevented &&
            !event.nativeEvent.isComposing &&
            !(event.nativeEvent.keyCode === 229) &&
            globalFilter &&
            target instanceof HTMLInputElement &&
            target.placeholder === searchPlaceholder
          ) {
            event.preventDefault()
            event.stopPropagation()
            table.setGlobalFilter('')
          }
        }}
      >
        <DataTableToolbar
          table={table}
          searchPlaceholder={searchPlaceholder}
          filters={[
            { columnId: 'status', title: 'Status', options: statuses },
            { columnId: 'priority', title: 'Priority', options: priorities },
          ]}
        />
      </div>

      <div className='space-y-2'>
        <div
          role='status'
          className='flex flex-wrap items-baseline justify-between gap-x-4 gap-y-1 text-sm text-muted-foreground'
        >
          <span>
            {pageIsClamped || !rows.length
              ? `${resultCount} ${resultCount === 1 ? 'task' : 'tasks'}`
              : `${firstRow}–${firstRow + rows.length - 1} of ${resultCount} tasks`}
          </span>
          {selectedCount > 0 && (
            <span className='font-medium text-foreground'>
              {selectedCount} selected on this page
            </span>
          )}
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
              {rows.map((row) => (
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
                      {flexRender(
                        cell.column.columnDef.cell,
                        cell.getContext()
                      )}
                    </TableCell>
                  ))}
                </TableRow>
              ))}
              {!rows.length && (
                <TableRow>
                  <TableCell
                    colSpan={table.getVisibleLeafColumns().length}
                    className='h-24 text-start sm:text-center'
                  >
                    <div className='flex flex-wrap items-center gap-2 px-2 sm:justify-center'>
                      <span>
                        {pageIsClamped
                          ? 'Updating page…'
                          : hasFilters
                            ? 'No tasks match your filters.'
                            : 'No tasks.'}
                      </span>
                      {!pageIsClamped && hasFilters && (
                        <Button
                          variant='outline'
                          size='sm'
                          onClick={clearFilters}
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
      </div>

      {!pageIsClamped && (
        <DataTablePagination table={paginationTable} className='mt-auto' />
      )}
      <div ref={bulkContainer} className='contents'>
        <DataTableBulkActions
          key={`${selectionKey}:${bulkDialogRevision}`}
          table={bulkTable}
        />
      </div>
    </div>
  )
}
