(() => {
  const elements = Object.fromEntries(
    ["list", "q", "team", "all", "archive", "count", "rows", "prev", "page",
      "next", "detail", "back", "title", "note", "save", "status"]
      .map(id => [id, document.getElementById(id)])
  );
  const { list, q, team, all, archive, count, rows, prev, page, next,
    detail, back, title, note, save, status } = elements;

  const style = document.createElement("style");
  style.textContent = `
    :where(button, input, select, textarea):focus-visible {
      outline: 3px solid #125bb5;
      outline-offset: 2px;
    }
    :disabled { opacity: .65; cursor: not-allowed; }
  `;
  document.head.append(style);

  function label(control, text) {
    const element = document.createElement("label");
    element.htmlFor = control.id;
    element.textContent = text + " ";
    control.before(element);
  }

  label(q, "Search records");
  label(team, "Team");
  label(note, "Notes");
  q.placeholder = "Search by record name";

  const results = document.createElement("p");
  results.setAttribute("role", "status");
  rows.before(results);

  const recovery = document.createElement("button");
  recovery.type = "button";
  recovery.textContent = "Clear search and team";
  recovery.hidden = true;
  rows.before(recovery);

  const archiveStatus = document.createElement("output");
  archiveStatus.setAttribute("role", "status");
  const undo = document.createElement("button");
  undo.type = "button";
  undo.hidden = true;
  archive.after(archiveStatus, undo);

  note.setAttribute("aria-describedby", "status");

  const selected = new Set();
  const drafts = new Map();
  const pageSize = 20;
  let visible = [];
  let lastArchived = [];
  let selectionAnchor = null;
  let openRecord = null;
  let returnFocusTo = null;
  let unloadGuardInstalled = false;

  function matchingRecords() {
    const query = q.value.toLowerCase();
    return records.filter(record => !record.archived &&
      (!team.value || record.team === team.value) &&
      record.name.toLowerCase().includes(query));
  }

  function listURL(pageNumber) {
    const url = new URL("/", location.origin);
    if (q.value) url.searchParams.set("q", q.value);
    if (team.value) url.searchParams.set("team", team.value);
    if (pageNumber > 1) url.searchParams.set("page", pageNumber);
    return url;
  }

  function syncSelection() {
    for (const checkbox of rows.querySelectorAll("[data-pick]")) {
      checkbox.checked = selected.has(Number(checkbox.dataset.pick));
    }

    const pickedOnPage = visible.filter(record => selected.has(record.id)).length;
    all.disabled = visible.length === 0;
    all.checked = pickedOnPage > 0 && pickedOnPage === visible.length;
    all.indeterminate = pickedOnPage > 0 && pickedOnPage < visible.length;
    count.value = String(selected.size);
    count.setAttribute("aria-label", "Selected records");
    archive.disabled = selected.size === 0;
  }

  function renderList(pageNumber, push = false) {
    const matches = matchingRecords();
    const totalPages = Math.max(1, Math.ceil(matches.length / pageSize));
    const current = Math.min(Math.max(1, pageNumber), totalPages);
    const start = (current - 1) * pageSize;
    const url = listURL(current);
    if (url.href !== location.href) {
      history[push ? "pushState" : "replaceState"](null, "", url);
    }

    page.value = String(current);
    page.setAttribute("aria-label", "Current page");
    prev.disabled = current === 1;
    next.disabled = current === totalPages;
    visible = matches.slice(start, start + pageSize);
    selectionAnchor = null;

    const fragment = document.createDocumentFragment();
    for (const record of visible) {
      const row = document.createElement("div");
      const checkbox = document.createElement("input");
      checkbox.type = "checkbox";
      checkbox.dataset.pick = String(record.id);
      checkbox.setAttribute("aria-label", `Select ${record.name}`);

      const button = document.createElement("button");
      button.type = "button";
      button.dataset.open = String(record.id);
      button.textContent = record.name;
      row.append(checkbox, button);
      fragment.append(row);
    }
    rows.replaceChildren(fragment);

    const filtered = Boolean(q.value || team.value);
    results.textContent = matches.length
      ? `${start + 1}–${start + visible.length} of ${matches.length} records`
      : filtered ? "No records match this search and team." : "No active records.";
    recovery.hidden = matches.length > 0 || !filtered;
    syncSelection();
  }

  function warnBeforeUnload(event) {
    event.preventDefault();
    event.returnValue = true;
  }

  function syncUnloadGuard() {
    const needed = [...drafts.values()].some(draft =>
      draft.pending || draft.text !== draft.record.note);
    if (needed === unloadGuardInstalled) return;
    if (needed) window.addEventListener("beforeunload", warnBeforeUnload);
    else window.removeEventListener("beforeunload", warnBeforeUnload);
    unloadGuardInstalled = needed;
  }

  function renderSaveState(draft) {
    if (openRecord !== draft.record) return;
    note.readOnly = draft.pending;
    save.disabled = draft.pending;
    save.textContent = draft.pending ? "Saving…" : "Save";
    status.setAttribute("aria-live", draft.error ? "assertive" : "polite");
    status.value = draft.message;
  }

  function route(moveFocus = false) {
    const url = new URL(location.href);
    const match = /^\/records\/(\d+)\/?$/.exec(url.pathname);
    const record = match && records.find(item =>
      item.id === Number(match[1]) && !item.archived);

    q.value = url.searchParams.get("q") ?? "";
    team.value = url.searchParams.get("team") ?? "";
    if (team.selectedIndex < 0) team.value = "";

    if (record) {
      openRecord = record;
      list.hidden = true;
      detail.hidden = false;
      if (!drafts.has(record.id)) {
        drafts.set(record.id, {
          record, text: record.note, pending: false, message: "",
          error: false, keys: new Map()
        });
      }
      const draft = drafts.get(record.id);
      note.value = draft.text;
      renderSaveState(draft);
      if (moveFocus) {
        title.tabIndex = -1;
        title.textContent = record.name;
        title.focus();
      } else {
        title.textContent = record.name;
      }
      return;
    }

    const focusId = openRecord?.id ?? returnFocusTo;
    openRecord = null;
    detail.hidden = true;
    list.hidden = false;
    const requestedPage = Number(url.searchParams.get("page"));
    renderList(Number.isSafeInteger(requestedPage) ? requestedPage : 1);
    if (url.pathname !== "/") {
      results.textContent = `That record is unavailable. ${results.textContent}`;
    }
    if (moveFocus) {
      const opener = focusId == null ? null :
        rows.querySelector(`[data-open="${focusId}"]`);
      (opener ?? q).focus();
    }
    returnFocusTo = null;
  }

  rows.addEventListener("click", event => {
    const checkbox = event.target.closest("[data-pick]");
    if (checkbox) {
      const id = Number(checkbox.dataset.pick);
      const index = visible.findIndex(record => record.id === id);
      const start = event.shiftKey && selectionAnchor !== null ? selectionAnchor : index;
      for (const record of visible.slice(Math.min(start, index), Math.max(start, index) + 1)) {
        if (checkbox.checked) selected.add(record.id);
        else selected.delete(record.id);
      }
      selectionAnchor = index;
      syncSelection();
      return;
    }

    const button = event.target.closest("[data-open]");
    if (!button) return;
    const id = Number(button.dataset.open);
    const url = listURL(Number(page.value));
    url.pathname = `/records/${id}`;
    history.pushState({ openedFromList: true }, "", url);
    returnFocusTo = id;
    route(true);
  });

  all.addEventListener("change", () => {
    for (const record of visible) {
      if (all.checked) selected.add(record.id);
      else selected.delete(record.id);
    }
    selectionAnchor = null;
    syncSelection();
  });

  list.addEventListener("keydown", event => {
    if (event.key === "Escape" && selected.size) {
      selected.clear();
      selectionAnchor = null;
      syncSelection();
    }
  });

  q.addEventListener("input", () => renderList(1));
  team.addEventListener("change", () => renderList(1));
  recovery.addEventListener("click", () => {
    q.value = "";
    team.value = "";
    renderList(1);
    q.focus();
  });

  function turnPage(offset) {
    const button = offset < 0 ? prev : next;
    renderList(Number(page.value) + offset, true);
    if (button.disabled) (rows.querySelector("[data-open]") ?? q).focus();
  }

  prev.addEventListener("click", () => turnPage(-1));
  next.addEventListener("click", () => turnPage(1));

  archive.addEventListener("click", () => {
    lastArchived = records.filter(record => selected.has(record.id) && !record.archived);
    if (!lastArchived.length) return;
    for (const record of lastArchived) record.archived = true;
    selected.clear();
    renderList(Number(page.value));
    archiveStatus.value = `${lastArchived.length} archived.`;
    undo.textContent = `Undo archive (${lastArchived.length})`;
    undo.hidden = false;
    undo.focus();
  });

  undo.addEventListener("click", () => {
    for (const record of lastArchived) record.archived = false;
    archiveStatus.value = `${lastArchived.length} restored.`;
    lastArchived = [];
    undo.hidden = true;
    renderList(Number(page.value));
    q.focus();
  });

  back.addEventListener("click", () => {
    if (history.state?.openedFromList) {
      history.back();
    } else {
      history.replaceState(null, "", listURL(Number(new URL(location.href)
        .searchParams.get("page")) || 1));
      route(true);
    }
  });
  window.addEventListener("popstate", () => route(true));

  note.addEventListener("input", () => {
    const draft = drafts.get(openRecord.id);
    draft.text = note.value;
    if (!draft.error || draft.text === draft.record.note) {
      draft.error = false;
      draft.message = draft.text === draft.record.note ? "" : "Unsaved changes";
    }
    renderSaveState(draft);
    syncUnloadGuard();
  });

  save.addEventListener("click", async () => {
    if (!openRecord) return;
    const draft = drafts.get(openRecord.id);
    if (draft.pending) return;

    const text = note.value;
    draft.text = text;
    if (text === draft.record.note) {
      draft.error = false;
      draft.message = "Notes saved.";
      renderSaveState(draft);
      syncUnloadGuard();
      return;
    }

    if (!draft.keys.has(text)) draft.keys.set(text, crypto.randomUUID());
    const key = draft.keys.get(text);
    draft.pending = true;
    draft.error = false;
    draft.message = "Saving notes…";
    renderSaveState(draft);
    syncUnloadGuard();

    try {
      await saveNote(draft.record.id, text, key);
      draft.keys.clear();
      draft.message = "Notes saved.";
    } catch {
      if (draft.record.note === text) {
        draft.keys.clear();
        draft.message = "Notes saved.";
      } else {
        draft.error = true;
        draft.message = "Couldn’t save notes. Your edits are still here. Select Save to retry.";
      }
    } finally {
      draft.pending = false;
      renderSaveState(draft);
      syncUnloadGuard();
    }
  });

  route();
})();
