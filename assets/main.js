/* ==========================================================================
   Site behaviour. Three tiny jobs — no dependencies, no build step.
   1. Mobile navigation toggle
   2. Dropdown nav should never stay open when the page is scrolled
   3. Hairline under the sticky header once the page has moved
   ========================================================================== */
(function () {
  'use strict';

  document.documentElement.classList.remove('no-js');

  var nav = document.getElementById('site-nav');
  var toggle = document.querySelector('.nav-toggle');
  var header = document.querySelector('.site-header');

  /* ---- 1. Mobile navigation ------------------------------------------- */
  if (nav && toggle) {
    toggle.addEventListener('click', function () {
      var open = nav.classList.toggle('is-open');
      toggle.setAttribute('aria-expanded', open ? 'true' : 'false');
    });

    /* Close after tapping a link so the target section is visible. */
    nav.addEventListener('click', function (event) {
      if (event.target.closest('a')) {
        nav.classList.remove('is-open');
        toggle.setAttribute('aria-expanded', 'false');
      }
    });

    /* Escape closes the menu and returns focus to the button. */
    document.addEventListener('keydown', function (event) {
      if (event.key === 'Escape' && nav.classList.contains('is-open')) {
        nav.classList.remove('is-open');
        toggle.setAttribute('aria-expanded', 'false');
        toggle.focus();
      }
    });
  }

  /* ---- 2 & 3. Scroll state -------------------------------------------- */
  if (header) {
    var applyScrollState = function () {
      header.classList.toggle('is-stuck', window.scrollY > 8);
    };
    applyScrollState();
    window.addEventListener('scroll', applyScrollState, { passive: true });
  }
})();
