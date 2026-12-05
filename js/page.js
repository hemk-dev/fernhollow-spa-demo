/*
  page.js: the Fernhollow page's own behaviour (about 1 KB gzip).
  - Treatment tabs (WAI-ARIA tabs pattern: arrows, Home, End). Without JS every price list shows.
  - Header hairline once the page scrolls.
  - Demo booking form: validates, then says plainly that nothing was sent.
    To go live, give the form a real endpoint and swap data-demo-form for data-form (site.js sends it).
  - A photograph that fails to load hides itself and leaves its tinted frame.
  - Video hero: sets --g (0..1) from the scroll so the card grows to full width; loads the clips after the
    page has loaded, never under reduced motion or Data Saver; pauses them off screen; a pause button stops both.
*/
(function () {
  'use strict';

  // ------------------------------------------------------------ tabs
  Array.prototype.forEach.call(document.querySelectorAll('[data-tabs]'), function (box) {
    var tabs = Array.prototype.slice.call(box.querySelectorAll('[role="tab"]'));
    var panels = tabs.map(function (t) { return document.getElementById(t.getAttribute('aria-controls')); });
    function select(i, focus) {
      tabs.forEach(function (t, j) {
        var on = i === j;
        t.setAttribute('aria-selected', on ? 'true' : 'false');
        t.tabIndex = on ? 0 : -1;
        panels[j].hidden = !on;
        panels[j].classList.toggle('is-entering', on);
      });
      if (focus) tabs[i].focus();
      tabs[i].scrollIntoView({ block: 'nearest', inline: 'nearest' });
    }
    tabs.forEach(function (t, i) {
      t.addEventListener('click', function () { select(i, false); });
      t.addEventListener('keydown', function (e) {
        var n = tabs.length, k = e.key, to = null;
        if (k === 'ArrowRight') to = (i + 1) % n;
        else if (k === 'ArrowLeft') to = (i - 1 + n) % n;
        else if (k === 'Home') to = 0;
        else if (k === 'End') to = n - 1;
        if (to !== null) { e.preventDefault(); select(to, true); }
      });
    });
    panels.forEach(function (p, j) { p.hidden = j !== 0; });
    box.classList.add('tabs--ready');
  });

  // ------------------------------------------------------------ header state
  var header = document.querySelector('[data-header]');
  if (header) {
    var ticking = false;
    var update = function () { header.classList.toggle('is-scrolled', window.scrollY > 8); ticking = false; };
    window.addEventListener('scroll', function () { if (!ticking) { ticking = true; requestAnimationFrame(update); } }, { passive: true });
    update();
  }

  // ------------------------------------------------------------ demo form
  Array.prototype.forEach.call(document.querySelectorAll('form[data-demo-form]'), function (form) {
    var status = form.querySelector('.form__status');
    form.addEventListener('invalid', function (e) {
      var f = e.target;
      f.setAttribute('aria-invalid', 'true');
      var err = document.getElementById(f.id + '-error');
      if (err) err.textContent = f.dataset.error || f.validationMessage;
    }, true);
    form.addEventListener('input', function (e) {
      var f = e.target;
      if (f.getAttribute('aria-invalid') === 'true' && f.checkValidity()) {
        f.removeAttribute('aria-invalid');
        var err = document.getElementById(f.id + '-error');
        if (err) err.textContent = '';
      }
    });
    form.addEventListener('submit', function (e) {
      e.preventDefault();
      if (!form.checkValidity()) {
        var first = form.querySelector(':invalid');
        if (first) first.focus();
        return;
      }
      status.dataset.state = 'ok';
      status.textContent = 'Thanks. This is a demo site, so nothing was sent. On a live site this request goes straight to the front desk.';
      form.reset();
    });
  });


  // ------------------------------------------------------------ video hero
  var vh = document.querySelector('[data-vhero]');
  if (vh) {
    var reduceMotion = matchMedia('(prefers-reduced-motion: reduce)').matches;
    var frame = vh.querySelector('.vhero__frame');
    if (!reduceMotion) {
      var gTick = false;
      var setG = function () {
        var top = frame.getBoundingClientRect().top + window.scrollY;
        var span = Math.max(1, top - window.innerHeight * 0.1);
        var g = Math.min(1, Math.max(0, window.scrollY / span));
        vh.style.setProperty('--g', g.toFixed(3));
        gTick = false;
      };
      window.addEventListener('scroll', function () { if (!gTick) { gTick = true; requestAnimationFrame(setG); } }, { passive: true });
      window.addEventListener('resize', setG);
      setG();
    } else {
      vh.style.setProperty('--g', '1');
    }

    var conn = navigator.connection || {};
    var clips = [
      { el: vh.querySelector('.vhero__video'), host: vh },
      { el: vh.querySelector('.pill video'), host: vh.querySelector('.pill') }
    ].filter(function (c) { return c.el; });
    var toggle = vh.querySelector('.vhero__toggle');
    var userPaused = false, inView = true;

    if (!reduceMotion && !conn.saveData && clips.length) {
      var phone = matchMedia('(max-width: 47.99em)').matches;
      var playAll = function () { clips.forEach(function (c) { var p = c.el.play(); if (p && p.catch) p.catch(function () {}); }); };
      var pauseAll = function () { clips.forEach(function (c) { c.el.pause(); }); };
      var start = function () {
        clips.forEach(function (c) {
          c.el.addEventListener('playing', function () { c.host.classList.add('is-playing'); }, { once: true });
          c.el.src = (phone && c.el.dataset.srcMobile) || c.el.dataset.src;
        });
        if (inView && !userPaused) playAll();
        if (toggle) toggle.hidden = false;
      };
      if (toggle) {
        toggle.addEventListener('click', function () {
          userPaused = !userPaused;
          toggle.setAttribute('aria-pressed', userPaused ? 'true' : 'false');
          toggle.querySelector('.vhero__toggle-label').textContent = userPaused ? 'Play video' : 'Pause video';
          if (userPaused) pauseAll(); else playAll();
        });
      }
      if ('IntersectionObserver' in window) {
        new IntersectionObserver(function (es) {
          inView = es[0].isIntersecting;
          if (!clips[0].el.src) return;
          if (inView && !userPaused) playAll(); else pauseAll();
        }).observe(vh);
      }
      var later = function () { (window.requestIdleCallback || setTimeout)(start, { timeout: 1500 }); };
      if (document.readyState === 'complete') later(); else window.addEventListener('load', later, { once: true });
    }
  }

  // ------------------------------------------------------------ missing photographs
  Array.prototype.forEach.call(document.images, function (img) {
    var miss = function () { img.classList.add('is-missing'); };
    if (img.complete && img.naturalWidth === 0 && img.getAttribute('src')) miss();
    else img.addEventListener('error', miss, { once: true });
  });
})();
