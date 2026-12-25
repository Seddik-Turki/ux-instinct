(() => {
  const panel = document.getElementById("panel");
  const full = document.getElementById("full");
  const search = document.getElementById("search");
  const caption = document.getElementById("caption");
  const items = Array.from(panel.querySelectorAll("ul > li"), (item) => ({
    item,
    text: item.textContent.toLowerCase(),
  }));

  const status = document.createElement("div");
  status.setAttribute("aria-live", "polite");
  panel.append(status);

  function syncFullscreen() {
    full.textContent =
      document.fullscreenElement === panel ? "Exit fullscreen" : "Fullscreen";
  }

  let fullscreenPending = false;
  full.addEventListener("click", async () => {
    if (fullscreenPending) return;
    fullscreenPending = true;
    status.textContent = "";

    const exiting = document.fullscreenElement === panel;
    try {
      if (exiting) {
        await document.exitFullscreen();
      } else {
        await panel.requestFullscreen();
      }
    } catch {
      status.textContent = exiting
        ? "Couldn’t exit fullscreen. Try pressing Esc."
        : "Couldn’t enter fullscreen. You can keep using the viewer in this window.";
    } finally {
      fullscreenPending = false;
      syncFullscreen();
    }
  });

  document.addEventListener("fullscreenchange", syncFullscreen);
  syncFullscreen();

  function filterItems() {
    const query = search.value.toLowerCase();
    for (const { item, text } of items) {
      item.hidden = !text.includes(query);
    }
  }

  search.name = "search";
  search.autocomplete = "off";
  search.addEventListener("input", filterItems);
  filterItems();

  caption.setAttribute("contenteditable", "plaintext-only");
  if (caption.contentEditable !== "plaintext-only") {
    caption.contentEditable = "true";
  }
  caption.setAttribute("aria-multiline", "true");
})();
