(() => {
  "use strict";

  const elements = Object.fromEntries(
    ["list", "q", "team", "all", "archive", "count", "rows", "prev", "page",
      "next", "detail", "back", "title", "note", "save", "status"]
      .map(id => [id, document.getElementById(id)])
  );
  const { list, q, team, all, archive, count, rows, prev, page, next,
    detail, back, title, note, save, status } = elements;

  const pageSize = 20;
  const byId = new Map(records.map(record => [record.id, record]));
  const selected = new Set();
  const edits = new Map();
  const states = new Map();
  let route;
  let visible = [];
  let undoIds = [];
  let searchTimer;

  for (const [control, text] of [[q, "Search by name"], [team, "Team"], [note, "Notes"]]) {
    const label = document.createElement("label");
    label.htmlFor = control.id;
    label.textContent = text;
    control.before(label, " ");
    control.removeAttribute("aria-label");
  }

  q.placeholder = "Search records…";
  title.tabIndex = -1;
  count.setAttribute("aria-label", "Selected records");
  page.setAttribute("aria-label", "Current page");

  const results = document.createElement("p");
  results.setAttribute("role", "status");
  rows.before(results);

  const archiveStatus = document.createElement("p");
  archiveStatus.setAttribute("role", "status");
  const undo = document.createElement("button");
  undo.textContent = "Undo archive";
  undo.hidden = true;
  archive.after(" ", undo, archiveStatus);

  const empty = document.createElement("p");
  const clearFilters = document.createElement("button");
  clearFilters.textContent = "Clear filters";
  rows.after(empty, clearFilters);

  const listStatus = document.createElement("p");
  listStatus.setAttribute("role", "status");
  list.prepend(listStatus);

  const noteError = document.createElement("p");
  noteError.id = "note-save-error";
  noteError.setAttribute("role", "alert");
  status.after(noteError);
  note.setAttribute("aria-describedby", "note-save-error");

  if ("scrollRestoration" in history) history.scrollRestoration = "manual";

  function readRoute() {
    const url = new URL(location.href);
    const match = /^\/records\/(\d+)\/?$/.exec(url.pathname);
    const requestedPage = Number(url.searchParams.get("page"));
    const requestedTeam = url.searchParams.get("team") || "";
    return {
      id: match ? Number(match[1]) : null,
      query: url.searchParams.get("q") || "",
      team: Array.from(team.options).some(option => option.value === requestedTeam)
        ? requestedTeam : "",
      page: Number.isSafeInteger(requestedPage) && requestedPage > 0 ? requestedPage : 1
    };
  }

  function routeURL(view) {
    const url = new URL(view.id === null ? "/" : `/records/${view.id}`, location.origin);
    if (view.query) url.searchParams.set("q", view.query);
    if (view.team) url.searchParams.set("team", view.team);
    if (view.page > 1) url.searchParams.set("page", String(view.page));
    return url.pathname + url.search;
  }

  function replaceRoute() {
    history.replaceState(history.state, "", routeURL(route));
  }

  function updateSelection() {
    let visibleSelected = 0;
    for (const checkbox of rows.querySelectorAll("[data-pick]")) {
      checkbox.checked = selected.has(Number(checkbox.dataset.pick));
      if (checkbox.checked) visibleSelected++;
    }

    count.value = String(selected.size);
    all.checked = visible.length > 0 && visibleSelected === visible.length;
    all.indeterminate = visibleSelected > 0 && visibleSelected < visible.length;
    all.disabled = visible.length === 0;
    archive.disabled = selected.size === 0;
    const offPage = selected.size - visibleSelected;
    archive.textContent = offPage ? `Archive selected (${offPage} off this page)` : "Archive selected";
  }

  function renderList() {
    const query = route.query.toLowerCase();
    const matches = records.filter(record =>
      !record.archived && (!route.team || record.team === route.team) &&
      record.name.toLowerCase().includes(query)
    );
    const lastPage = Math.max(1, Math.ceil(matches.length / pageSize));
    route.page = Math.min(route.page, lastPage);
    const start = (route.page - 1) * pageSize;
    visible = matches.slice(start, start + pageSize);

    q.value = route.query;
    team.value = route.team;
    page.value = String(route.page);
    prev.disabled = route.page === 1;
    next.disabled = route.page === lastPage;
    results.textContent = `${matches.length} ${matches.length === 1 ? "result" : "results"}`;

    const fragment = document.createDocumentFragment();
    for (const record of visible) {
      const row = document.createElement("div");
      const checkbox = document.createElement("input");
      checkbox.type = "checkbox";
      checkbox.dataset.pick = record.id;
      checkbox.setAttribute("aria-label", `Select ${record.name}`);
      const open = document.createElement("button");
      open.dataset.open = record.id;
      open.textContent = record.name;
      row.append(checkbox, " ", open);
      fragment.append(row);
    }
    rows.replaceChildren(fragment);

    const filtered = Boolean(route.query || route.team);
    empty.hidden = matches.length > 0;
    empty.textContent = filtered ? "No records match these filters." : "No active records.";
    clearFilters.hidden = matches.length > 0 || !filtered;
    updateSelection();
  }

  function editFor(record) {
    if (!edits.has(record.id)) {
      const value = record.note ?? "";
      const edit = { draft: value, pending: null, retry: null, message: "", error: "" };
      try {
        const saved = sessionStorage.getItem(`operations:note:${record.id}`);
        if (saved !== null) edit.draft = saved;
      } catch {
        // Memory still preserves drafts during navigation.
      }
      edits.set(record.id, edit);
    }
    return edits.get(record.id);
  }

  function persistDraft(record, edit) {
    try {
      const key = `operations:note:${record.id}`;
      if (edit.draft === (record.note ?? "")) sessionStorage.removeItem(key);
      else sessionStorage.setItem(key, edit.draft);
    } catch {
      // The current tab can still keep editing.
    }
  }

  function showNoteStatus(edit) {
    save.disabled = Boolean(edit.pending);
    save.textContent = edit.pending ? "Saving…" : "Save";
    status.textContent = edit.pending ? "Saving notes…" : edit.message;
    noteError.textContent = edit.error;
  }

  function renderRoute({ focusDetail = false, restoreList = false } = {}) {
    const record = byId.get(route.id);
    const showDetail = Boolean(record && !record.archived);
    list.hidden = showDetail;
    detail.hidden = !showDetail;

    if (showDetail) {
      const edit = editFor(record);
      title.textContent = record.name;
      note.value = edit.draft;
      showNoteStatus(edit);
      if (focusDetail) {
        title.focus({ preventScroll: true });
        window.scrollTo(0, 0);
      }
    } else {
      listStatus.textContent = route.id === null
        ? "" : "This record is unavailable. Choose an active record below.";
      route.id = null;
      renderList();
      if (restoreList) {
        const position = states.get(history.state?.listEntry);
        const buttons = rows.querySelectorAll("[data-open]");
        const opener = Array.from(buttons).find(button => Number(button.dataset.open) === position?.id);
        const fallback = buttons[Math.min(position?.index ?? 0, buttons.length - 1)] || q;
        (opener || fallback).focus({ preventScroll: true });
        const top = opener
          ? window.scrollY + opener.getBoundingClientRect().top - position.top
          : position?.scroll ?? 0;
        window.scrollTo(0, top);
        const focused = document.activeElement.getBoundingClientRect();
        if (focused.bottom <= 0 || focused.top >= window.innerHeight) {
          document.activeElement.scrollIntoView({ block: "nearest" });
        }
      }
    }
    replaceRoute();
  }

  function applyFilters(query, teamValue) {
    clearTimeout(searchTimer);
    if (query === route.query && teamValue === route.team) return;
    selected.clear();
    route = { ...route, query, team: teamValue, page: 1 };
    renderList();
    replaceRoute();
  }

  function flushSearch() {
    applyFilters(q.value, team.value);
  }

  q.addEventListener("input", event => {
    clearTimeout(searchTimer);
    if (!event.isComposing) searchTimer = setTimeout(flushSearch, 180);
  });
  q.addEventListener("compositionend", () => {
    clearTimeout(searchTimer);
    searchTimer = setTimeout(flushSearch, 180);
  });
  team.addEventListener("change", flushSearch);
  clearFilters.addEventListener("click", () => {
    applyFilters("", "");
    q.focus();
  });

  function changePage(offset) {
    const previousPage = route.page;
    flushSearch();
    if (route.page !== previousPage || (offset < 0 ? prev.disabled : next.disabled)) return;
    route.page += offset;
    renderList();
    replaceRoute();
    if (document.activeElement === document.body || document.activeElement.disabled) {
      (rows.querySelector("[data-open]") || q).focus();
    }
  }

  prev.addEventListener("click", () => changePage(-1));
  next.addEventListener("click", () => changePage(1));

  rows.addEventListener("change", event => {
    const input = event.target.closest("input[data-pick]");
    if (!input) return;
    const id = Number(input.dataset.pick);
    if (input.checked) selected.add(id);
    else selected.delete(id);
    updateSelection();
  });

  all.addEventListener("change", () => {
    for (const record of visible) {
      if (all.checked) selected.add(record.id);
      else selected.delete(record.id);
    }
    updateSelection();
  });

  list.addEventListener("keydown", event => {
    if (event.key !== "Escape" || event.isComposing || !selected.size ||
        !event.target.closest("#rows, #all, #archive")) return;
    selected.clear();
    updateSelection();
    if (event.target === archive) (rows.querySelector("[data-open]") || q).focus();
  });

  archive.addEventListener("click", () => {
    flushSearch();
    undoIds = Array.from(selected).filter(id => !byId.get(id).archived);
    if (!undoIds.length) return;
    for (const id of undoIds) byId.get(id).archived = true;
    selected.clear();
    renderList();
    replaceRoute();
    undo.hidden = false;
    archiveStatus.textContent = `Archived ${undoIds.length} ${undoIds.length === 1 ? "record" : "records"}.`;
    undo.focus();
  });

  undo.addEventListener("click", () => {
    for (const id of undoIds) byId.get(id).archived = false;
    archiveStatus.textContent = `Restored ${undoIds.length} ${undoIds.length === 1 ? "record" : "records"}.`;
    undoIds = [];
    undo.hidden = true;
    renderList();
    replaceRoute();
    (rows.querySelector("[data-open]") || q).focus();
  });

  let entrySequence = 0;
  rows.addEventListener("click", event => {
    const opener = event.target.closest("button[data-open]");
    if (!opener) return;

    const id = Number(opener.dataset.open);
    flushSearch();
    const buttons = Array.from(rows.querySelectorAll("[data-open]"));
    const currentOpener = buttons.find(button => Number(button.dataset.open) === id);
    if (!currentOpener) {
      (buttons[0] || q).focus();
      return;
    }

    const listEntry = history.state?.listEntry ?? ++entrySequence;
    states.set(listEntry, {
      id,
      index: buttons.indexOf(currentOpener),
      top: currentOpener.getBoundingClientRect().top,
      scroll: window.scrollY
    });
    history.replaceState({ listEntry }, "", routeURL(route));
    route = { ...route, id };
    history.pushState({ fromList: true }, "", routeURL(route));
    renderRoute({ focusDetail: true });
  });

  back.addEventListener("click", () => {
    if (history.state?.fromList) {
      history.back();
      return;
    }
    route = { ...route, id: null };
    renderRoute({ restoreList: true });
  });

  window.addEventListener("popstate", () => {
    clearTimeout(searchTimer);
    const nextRoute = readRoute();
    if (route.query !== nextRoute.query || route.team !== nextRoute.team) selected.clear();
    route = nextRoute;
    renderRoute({ focusDetail: route.id !== null, restoreList: route.id === null });
  });

  note.addEventListener("input", () => {
    const record = byId.get(route.id);
    const edit = editFor(record);
    edit.draft = note.value;
    edit.message = "";
    if (edit.draft === (record.note ?? "")) edit.error = "";
    persistDraft(record, edit);
    showNoteStatus(edit);
  });

  let operationSequence = 0;
  const operationPrefix = globalThis.crypto?.randomUUID?.() ??
    `${Date.now()}-${Math.random().toString(36).slice(2)}`;

  save.addEventListener("click", async () => {
    const record = byId.get(route.id);
    const edit = editFor(record);
    if (edit.pending) return;

    edit.draft = note.value;
    const text = edit.draft;
    if (text === (record.note ?? "")) {
      edit.message = "Notes are already saved.";
      edit.error = "";
      edit.retry = null;
      persistDraft(record, edit);
      showNoteStatus(edit);
      return;
    }

    const operation = edit.retry?.text === text ? edit.retry : {
      text,
      key: `${operationPrefix}-${++operationSequence}`
    };
    edit.pending = operation;
    edit.message = "";
    edit.error = "";
    const restoreSaveFocus = document.activeElement === save;
    showNoteStatus(edit);

    let committed;
    try {
      await saveNote(record.id, operation.text, operation.key);
      committed = (record.note ?? "") === operation.text;
    } catch {
      committed = (record.note ?? "") === operation.text;
    }

    edit.pending = null;
    edit.retry = committed ? null : operation;
    if (committed) {
      edit.message = edit.draft === operation.text
        ? "Notes saved."
        : "Earlier notes saved. You have unsaved changes.";
    } else {
      edit.error = "Couldn’t confirm the notes were saved. Your edits are still here. Select Save to try again.";
    }
    persistDraft(record, edit);

    if (route.id === record.id && !detail.hidden) {
      showNoteStatus(edit);
      if (restoreSaveFocus && document.activeElement === document.body) {
        save.focus({ preventScroll: true });
      }
    }
  });

  window.addEventListener("beforeunload", event => {
    const dirty = Array.from(edits).some(([id, edit]) =>
      edit.draft !== (byId.get(id).note ?? "")
    );
    if (dirty) {
      event.preventDefault();
      event.returnValue = "";
    }
  });

  route = readRoute();
  renderRoute({ focusDetail: route.id !== null });
})();
