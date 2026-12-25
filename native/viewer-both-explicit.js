(() => {
  const panel = document.getElementById("panel");
  const full = document.getElementById("full");
  const search = document.getElementById("search");
  const caption = document.getElementById("caption");
  const outside = document.getElementById("outside");
  const items = [...panel.querySelectorAll("li")];

  const styles = document.createElement("style");
  styles.textContent = `
    #panel:fullscreen {
      overflow: auto;
      background: Canvas;
      color: CanvasText;
    }

    #panel :focus-visible, #outside:focus-visible {
      outline: 2px solid currentColor;
      outline-offset: 2px;
    }
  `;
  document.head.append(styles);

  caption.setAttribute("contenteditable", "plaintext-only");
  caption.setAttribute("aria-multiline", "true");

  function filterItems() {
    const query = search.value.toLowerCase();
    for (const item of items) {
      item.hidden = !item.textContent.toLowerCase().includes(query);
    }
  }

  search.addEventListener("input", filterItems);
  window.addEventListener("pageshow", filterItems);
  filterItems();

  const error = document.createElement("p");
  error.setAttribute("role", "alert");
  full.after(error);

  let pending = false;
  let expanded = false;
  let outsideWasInert = false;

  function syncFullscreen() {
    const isExpanded = document.fullscreenElement === panel;
    full.textContent = isExpanded ? "Exit fullscreen" : "Fullscreen";
    if (isExpanded === expanded) return;

    expanded = isExpanded;
    error.textContent = "";

    if (expanded) {
      outsideWasInert = outside.inert;
      outside.inert = true;
      if (!panel.contains(document.activeElement)) full.focus();
    } else {
      outside.inert = outsideWasInert;
      full.focus();
    }
  }

  document.addEventListener("fullscreenchange", syncFullscreen);
  syncFullscreen();

  full.addEventListener("click", async () => {
    if (pending) return;

    const exiting = document.fullscreenElement === panel;
    if (!exiting && !document.fullscreenEnabled) {
      error.textContent =
        "Fullscreen is unavailable here. You can continue using the viewer in this window.";
      return;
    }

    pending = true;
    error.textContent = "";
    full.setAttribute("aria-disabled", "true");

    try {
      if (exiting) {
        await document.exitFullscreen();
      } else {
        await panel.requestFullscreen();
      }
    } catch {
      error.textContent = exiting
        ? "The viewer could not exit fullscreen. Use your browser’s fullscreen exit control."
        : "The viewer could not enter fullscreen. Try Fullscreen again or continue in this window.";
    } finally {
      pending = false;
      full.removeAttribute("aria-disabled");
      syncFullscreen();
    }
  });
})();
