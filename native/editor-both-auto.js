(() => {
  const panel = document.getElementById('panel');
  const fullscreenButton = document.getElementById('full');
  const search = document.getElementById('search');
  const items = [...panel.querySelectorAll('ul > li')];
  const caption = document.getElementById('caption');

  const fullscreenError = document.createElement('div');
  fullscreenError.setAttribute('role', 'alert');
  fullscreenButton.after(fullscreenError);

  let fullscreenPending = false;

  function syncFullscreenButton() {
    fullscreenButton.textContent = document.fullscreenElement === panel
      ? 'Exit fullscreen'
      : 'Fullscreen';
  }

  fullscreenButton.addEventListener('click', async () => {
    if (fullscreenPending) return;

    fullscreenPending = true;
    fullscreenError.textContent = '';
    const exiting = document.fullscreenElement === panel;

    try {
      if (exiting) {
        await document.exitFullscreen();
      } else if (document.fullscreenEnabled && typeof panel.requestFullscreen === 'function') {
        await panel.requestFullscreen();
      } else {
        fullscreenError.textContent =
          'Fullscreen is unavailable here. Open the editor in a browser tab that allows fullscreen.';
      }
    } catch {
      fullscreenError.textContent = exiting
        ? 'Could not exit fullscreen. Try again or use your browser’s fullscreen exit control.'
        : 'Could not enter fullscreen. Check that your browser allows fullscreen for this page and try again.';
    } finally {
      fullscreenPending = false;
      syncFullscreenButton();
    }
  });

  document.addEventListener('fullscreenchange', syncFullscreenButton);
  syncFullscreenButton();

  function filterItems() {
    const query = search.value.toLowerCase();
    for (const item of items) {
      item.hidden = !item.textContent.toLowerCase().includes(query);
    }
  }

  search.addEventListener('input', filterItems);
  filterItems();

  caption.contentEditable = 'plaintext-only';
  caption.setAttribute('aria-multiline', 'true');
})();
