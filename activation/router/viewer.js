(() => {
  // The local interaction skill could not be read because command approval failed.
  const panel = document.getElementById('panel');
  const full = document.getElementById('full');
  const search = document.getElementById('search');
  const caption = document.getElementById('caption');
  const outside = document.getElementById('outside');
  const items = Array.from(panel.querySelectorAll('li'));

  const fullscreenError = document.createElement('p');
  fullscreenError.setAttribute('role', 'alert');
  full.after(fullscreenError);

  let pending = false;
  let expanded = false;
  let outsideWasInert = false;

  function syncFullscreen() {
    const isFullscreen = document.fullscreenElement === panel;
    full.textContent = isFullscreen ? 'Exit fullscreen' : 'Fullscreen';

    if (isFullscreen === expanded) return;
    expanded = isFullscreen;
    fullscreenError.textContent = '';

    if (expanded) {
      outsideWasInert = outside.inert;
      outside.inert = true;
      if (!panel.contains(document.activeElement)) full.focus();
    } else {
      outside.inert = outsideWasInert;
      full.focus({ preventScroll: true });
    }
  }

  document.addEventListener('fullscreenchange', syncFullscreen);

  full.addEventListener('click', async () => {
    if (pending) return;
    const exiting = document.fullscreenElement === panel;
    pending = true;
    full.setAttribute('aria-disabled', 'true');
    full.setAttribute('aria-busy', 'true');
    fullscreenError.textContent = '';

    try {
      if (exiting) {
        await document.exitFullscreen();
      } else {
        await panel.requestFullscreen();
      }
    } catch {
      fullscreenError.textContent = exiting
        ? 'Could not exit fullscreen. Try pressing Escape or use your browser’s fullscreen control.'
        : 'Could not open fullscreen. Try again or continue viewing in this window.';
    } finally {
      pending = false;
      full.removeAttribute('aria-disabled');
      full.removeAttribute('aria-busy');
      syncFullscreen();
    }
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

  caption.setAttribute('aria-multiline', 'true');
  syncFullscreen();
})();
