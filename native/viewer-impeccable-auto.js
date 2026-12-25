(() => {
  const panel = document.getElementById("panel");
  const fullscreenButton = document.getElementById("full");
  const search = document.getElementById("search");
  const items = panel.querySelectorAll("li");
  const caption = document.getElementById("caption");
  let fullscreenPending = false;

  function syncFullscreenButton() {
    const expanded = document.fullscreenElement === panel;
    fullscreenButton.textContent = expanded ? "Exit fullscreen" : "Fullscreen";
    fullscreenButton.disabled = !document.fullscreenEnabled;
  }

  fullscreenButton.addEventListener("click", async () => {
    if (fullscreenPending) return;
    fullscreenPending = true;

    try {
      if (document.fullscreenElement === panel) {
        await document.exitFullscreen();
      } else {
        await panel.requestFullscreen();
      }
    } catch (error) {
      console.warn("Could not change fullscreen mode.", error);
    } finally {
      fullscreenPending = false;
      syncFullscreenButton();
    }
  });

  document.addEventListener("fullscreenchange", syncFullscreenButton);
  syncFullscreenButton();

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
