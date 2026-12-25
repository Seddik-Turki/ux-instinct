(() => {
  const panel = document.getElementById("panel");
  const full = document.getElementById("full");
  const search = document.getElementById("search");
  const caption = document.getElementById("caption");
  const outside = document.getElementById("outside");
  const items = Array.from(panel.querySelectorAll("ul > li"), (element) => ({
    element,
    text: element.textContent.toLowerCase()
  }));

  const fullscreenError = document.createElement("p");
  fullscreenError.setAttribute("role", "alert");
  full.after(fullscreenError);

  let changingFullscreen = false;
  let wasFullscreen = false;
  let outsideWasInert = false;

  function syncFullscreen() {
    const isFullscreen = document.fullscreenElement === panel;
    full.textContent = isFullscreen ? "Exit fullscreen" : "Fullscreen";

    if (isFullscreen === wasFullscreen) return;
    wasFullscreen = isFullscreen;
    fullscreenError.textContent = "";

    if (isFullscreen) {
      outsideWasInert = outside.inert;
      outside.inert = true;
      if (!panel.contains(document.activeElement)) {
        full.focus({ preventScroll: true });
      }
    } else {
      outside.inert = outsideWasInert;
      if (document.activeElement === document.body) {
        full.focus({ preventScroll: true });
      }
    }
  }

  document.addEventListener("fullscreenchange", syncFullscreen);

  full.addEventListener("click", async () => {
    if (changingFullscreen) return;

    changingFullscreen = true;
    full.setAttribute("aria-disabled", "true");
    fullscreenError.textContent = "";

    const exiting = document.fullscreenElement === panel;
    try {
      if (exiting) {
        await document.exitFullscreen();
      } else if (document.fullscreenEnabled && panel.requestFullscreen) {
        await panel.requestFullscreen();
      } else {
        fullscreenError.textContent =
          "Fullscreen is unavailable here. You can continue using the viewer in this window.";
      }
    } catch {
      fullscreenError.textContent = exiting
        ? "Couldn’t exit fullscreen. Press Escape or use your browser’s fullscreen controls."
        : "Couldn’t open fullscreen. Try Fullscreen again or continue in this window.";
    } finally {
      syncFullscreen();
      changingFullscreen = false;
      full.removeAttribute("aria-disabled");
    }
  });

  function filterItems() {
    const query = search.value.toLowerCase();
    for (const { element, text } of items) {
      element.hidden = !text.includes(query);
    }
  }

  search.addEventListener("input", filterItems);
  window.addEventListener("pageshow", filterItems);
  caption.setAttribute("contenteditable", "plaintext-only");
  caption.setAttribute("aria-multiline", "true");

  filterItems();
  syncFullscreen();
})();
