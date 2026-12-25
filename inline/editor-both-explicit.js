(() => {
  const panel = document.getElementById('panel');
  const fullscreenButton = document.getElementById('full');
  const search = document.getElementById('search');
  const items = Array.from(panel.querySelectorAll('ul > li'));
  const outside = document.getElementById('outside');

  const fullscreenError = document.createElement('p');
  fullscreenError.setAttribute('role', 'alert');
  fullscreenButton.after(fullscreenError);
  fullscreenError.hidden = true;

  let fullscreenPending = false;
  let previousOutsideInert;

  function syncFullscreen() {
    const expanded = document.fullscreenElement === panel;
    fullscreenButton.textContent = expanded ? 'Exit fullscreen' : 'Fullscreen';

    if (expanded && previousOutsideInert === undefined) {
      previousOutsideInert = outside.inert;
      if (!panel.contains(document.activeElement)) {
        fullscreenButton.focus({ preventScroll: true });
      }
      outside.inert = true;
    } else if (!expanded && previousOutsideInert !== undefined) {
      outside.inert = previousOutsideInert;
      previousOutsideInert = undefined;
    }
  }

  fullscreenButton.addEventListener('click', async () => {
    if (fullscreenPending) return;

    const exiting = document.fullscreenElement === panel;
    fullscreenPending = true;
    fullscreenButton.setAttribute('aria-disabled', 'true');
    fullscreenError.hidden = true;
    fullscreenError.textContent = '';

    try {
      if (exiting) {
        await document.exitFullscreen();
      } else {
        await panel.requestFullscreen();
      }
    } catch {
      fullscreenError.hidden = false;
      fullscreenError.textContent = exiting
        ? 'Could not exit fullscreen. Try pressing Escape or selecting Exit fullscreen again.'
        : 'Could not enter fullscreen. Try again or continue editing in this window.';
    } finally {
      fullscreenPending = false;
      fullscreenButton.removeAttribute('aria-disabled');
      syncFullscreen();
    }
  });

  document.addEventListener('fullscreenchange', () => {
    fullscreenError.hidden = true;
    fullscreenError.textContent = '';
    syncFullscreen();
  });

  function filterItems() {
    const query = search.value.toLowerCase();
    for (const item of items) {
      item.hidden = !item.textContent.toLowerCase().includes(query);
    }
  }

  search.addEventListener('input', filterItems);
  window.addEventListener('pageshow', filterItems);
  filterItems();
  syncFullscreen();
})();
