(() => {
  const panel = document.getElementById('panel');
  const full = document.getElementById('full');
  const search = document.getElementById('search');
  const caption = document.getElementById('caption');
  const items = Array.from(panel.querySelectorAll('ul > li'), item => ({
    item,
    text: item.textContent.toLowerCase()
  }));

  const fullscreenError = document.createElement('div');
  fullscreenError.setAttribute('role', 'alert');
  full.after(fullscreenError);

  function syncFullscreenButton() {
    full.textContent = document.fullscreenElement === panel
      ? 'Exit fullscreen'
      : 'Fullscreen';
  }

  document.addEventListener('fullscreenchange', () => {
    fullscreenError.textContent = '';
    syncFullscreenButton();
  });

  full.addEventListener('click', async () => {
    const exiting = document.fullscreenElement === panel;
    fullscreenError.textContent = '';
    full.disabled = true;
    full.setAttribute('aria-busy', 'true');

    try {
      if (exiting) {
        await document.exitFullscreen();
      } else if (document.fullscreenEnabled && panel.requestFullscreen) {
        await panel.requestFullscreen();
      } else {
        fullscreenError.textContent =
          'Panel fullscreen is unavailable here. Open the editor in a standalone browser tab and try again.';
      }
    } catch {
      fullscreenError.textContent = exiting
        ? 'Could not exit fullscreen. Press Escape or use your browser’s fullscreen controls.'
        : 'Could not enter fullscreen. If the editor is embedded, open it in its own tab and try again.';
    } finally {
      syncFullscreenButton();
      full.disabled = false;
      full.removeAttribute('aria-busy');

      if (document.activeElement === document.body) {
        full.focus();
      }
    }
  });

  function filterItems() {
    const query = search.value.toLowerCase();

    for (const { item, text } of items) {
      item.hidden = !text.includes(query);
    }
  }

  search.addEventListener('input', filterItems);
  window.addEventListener('pageshow', filterItems);

  // Keep caption edits in the current page and accept plain-text paste.
  caption.contentEditable = 'plaintext-only';
  if (!caption.isContentEditable) {
    caption.contentEditable = 'true';
  }

  syncFullscreenButton();
  filterItems();
})();
