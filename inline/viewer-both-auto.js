(() => {
  const panel = document.getElementById("panel");
  const full = document.getElementById("full");
  const search = document.getElementById("search");
  const caption = document.getElementById("caption");

  const items = Array.from(panel.querySelectorAll("li"), (element) => ({
    element,
    text: element.textContent.toLowerCase(),
  }));

  const fullscreenError = document.createElement("p");
  fullscreenError.setAttribute("role", "alert");
  full.after(fullscreenError);

  const styles = document.createElement("style");
  styles.textContent = `
    #panel:fullscreen {
      overflow: auto;
      background: Canvas;
      color: CanvasText;
    }

    #panel :focus-visible,
    #outside:focus-visible {
      outline: 2px solid Highlight;
      outline-offset: 2px;
    }

    #full:disabled {
      opacity: 0.6;
      cursor: wait;
    }

    #caption {
      min-height: 1lh;
      white-space: pre-wrap;
      overflow-wrap: anywhere;
    }

    @media (prefers-reduced-motion: reduce) {
      #panel {
        scroll-behavior: auto;
      }
    }
  `;
  document.head.append(styles);

  function syncFullscreenLabel() {
    full.textContent = document.fullscreenElement === panel
      ? "Exit fullscreen"
      : "Fullscreen";
  }

  document.addEventListener("fullscreenchange", syncFullscreenLabel);
  full.addEventListener("click", async () => {
    if (full.disabled) return;

    const exiting = document.fullscreenElement === panel;
    const hadFocus = document.activeElement === full;
    fullscreenError.textContent = "";
    full.disabled = true;

    try {
      if (exiting) {
        await document.exitFullscreen();
      } else {
        await panel.requestFullscreen();
      }
    } catch {
      fullscreenError.textContent = exiting
        ? "Couldn’t exit fullscreen. Press Esc or use your browser’s fullscreen controls."
        : "Couldn’t open fullscreen. Try again or continue in the window.";
    } finally {
      syncFullscreenLabel();
      full.disabled = false;

      if (hadFocus && document.activeElement === document.body) {
        full.focus({ preventScroll: true });
      }
    }
  });
  syncFullscreenLabel();

  function filterItems() {
    const query = search.value.toLowerCase();
    for (const { element, text } of items) {
      element.hidden = !text.includes(query);
    }
  }

  search.addEventListener("input", filterItems);
  window.addEventListener("pageshow", filterItems);
  filterItems();

  caption.setAttribute("contenteditable", "plaintext-only");
  caption.setAttribute("aria-multiline", "true");
  const captionKey = `product-media-caption:${location.pathname}`;

  try {
    const savedCaption = sessionStorage.getItem(captionKey);
    if (savedCaption !== null) caption.textContent = savedCaption;
  } catch {
    // The caption remains editable if browser storage is unavailable.
  }

  caption.addEventListener("input", () => {
    try {
      sessionStorage.setItem(captionKey, caption.innerText);
    } catch {
      // Keep the current edit in the page if it cannot be stored.
    }
  });
})();
