(() => {
  const panel = document.getElementById("panel");
  const view = document.getElementById("view");
  const full = document.getElementById("full");
  const search = document.getElementById("search");
  const caption = document.getElementById("caption");
  const items = Array.from(panel.querySelectorAll("ul > li"));

  const fullscreenError = document.createElement("p");
  fullscreenError.setAttribute("role", "alert");
  full.after(fullscreenError);

  let fullscreenPending = false;

  function syncFullscreen() {
    const expanded = document.fullscreenElement === panel;
    full.textContent = expanded ? "Exit fullscreen" : "Fullscreen";
    fullscreenError.textContent = "";
  }

  async function toggleFullscreen() {
    if (fullscreenPending) return;

    const expanded = document.fullscreenElement === panel;
    if (!expanded && (!document.fullscreenEnabled || !panel.requestFullscreen)) {
      fullscreenError.textContent =
        "Fullscreen is unavailable here. You can still use the viewer in this window.";
      return;
    }

    fullscreenPending = true;
    full.setAttribute("aria-disabled", "true");
    fullscreenError.textContent = "";

    try {
      if (expanded) {
        await document.exitFullscreen();
      } else {
        await panel.requestFullscreen();
      }
      syncFullscreen();
    } catch {
      fullscreenError.textContent = expanded
        ? "Couldn’t exit fullscreen. Try again or use your browser’s fullscreen exit control."
        : "Couldn’t open fullscreen. Try the Fullscreen button again.";
    } finally {
      fullscreenPending = false;
      full.removeAttribute("aria-disabled");
    }
  }

  full.addEventListener("click", toggleFullscreen);
  document.addEventListener("fullscreenchange", syncFullscreen);
  syncFullscreen();

  view.setAttribute("aria-keyshortcuts", "F");
  view.title = "Press F to toggle fullscreen when the viewport has focus.";
  view.addEventListener("keydown", (event) => {
    if (
      event.target !== view ||
      document.activeElement !== view ||
      event.defaultPrevented ||
      event.isComposing ||
      event.keyCode === 229 ||
      event.repeat ||
      event.altKey ||
      event.ctrlKey ||
      event.metaKey ||
      event.shiftKey ||
      event.key.toLowerCase() !== "f"
    ) {
      return;
    }

    event.preventDefault();
    toggleFullscreen();
  });

  function filterItems() {
    const query = search.value.toLowerCase();
    for (const item of items) {
      item.hidden = !item.textContent.toLowerCase().includes(query);
    }
  }

  search.addEventListener("input", filterItems);
  filterItems();

  caption.setAttribute("aria-multiline", "true");
  caption.setAttribute("contenteditable", "plaintext-only");
  if (caption.contentEditable !== "plaintext-only") {
    caption.contentEditable = "true";
  }
})();
