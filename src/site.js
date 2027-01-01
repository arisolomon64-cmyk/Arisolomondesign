/* arisolomondesign.com — site behaviour. No dependencies, no tracking. */
(function () {
  'use strict';
  var $ = function (s, r) { return (r || document).querySelector(s); };
  var $$ = function (s, r) { return Array.prototype.slice.call((r || document).querySelectorAll(s)); };
  var esc = function (s) { return String(s == null ? '' : s).replace(/[&<>"]/g, function (c) { return { '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;' }[c]; }); };

  /* ---- phone menu ---- */
  var mb = $('.menu-btn'), menu = $('.menu');
  if (mb && menu) {
    mb.addEventListener('click', function () {
      var open = menu.classList.toggle('is-open');
      mb.setAttribute('aria-expanded', open ? 'true' : 'false');
      mb.textContent = open ? 'Close' : 'Menu';
    });
  }

  /* ---- press-to-play video (nothing loads from YouTube until pressed) ---- */
  document.addEventListener('click', function (e) {
    var b = e.target.closest && e.target.closest('.vplay');
    if (!b) return;
    var f = b.parentNode, el;
    if (b.dataset.yt) {
      el = document.createElement('iframe');
      el.src = 'https://www.youtube-nocookie.com/embed/' + b.dataset.yt + '?autoplay=1&rel=0';
      el.allow = 'autoplay; encrypted-media; picture-in-picture; fullscreen';
      el.allowFullscreen = true;
      el.title = b.dataset.title || 'Video';
    } else if (b.dataset.src) {
      el = document.createElement('video');
      el.src = b.dataset.src; el.controls = true; el.autoplay = true; el.playsInline = true;
      if (b.dataset.poster) el.poster = b.dataset.poster;
    }
    if (el) { f.innerHTML = ''; f.appendChild(el); el.focus && el.focus(); }
  });

  /* ---- copy the speaker introduction ---- */
  $$('[data-copy]').forEach(function (b) {
    b.addEventListener('click', function () {
      var t = $(b.dataset.copy);
      if (!t || !navigator.clipboard) return;
      navigator.clipboard.writeText(t.textContent.trim()).then(function () {
        var o = b.textContent; b.textContent = 'Copied'; setTimeout(function () { b.textContent = o; }, 1800);
      });
    });
  });

  /* ---- gallery detail view (lightbox) ---- */
  var lb, lbList = [], lbI = 0, lbFrom = null;
  function lbBuild() {
    lb = document.createElement('div');
    lb.className = 'lb'; lb.setAttribute('role', 'dialog'); lb.setAttribute('aria-modal', 'true'); lb.setAttribute('aria-label', 'Photo details');
    lb.innerHTML = '<div class="lb-stage"><button type="button" class="lb-nav lb-prev" aria-label="Previous photo">&larr;</button><div class="lb-media" style="display:contents"></div><button type="button" class="lb-nav lb-next" aria-label="Next photo">&rarr;</button></div>' +
      '<aside class="lb-side"><div class="eyebrow lb-meta"></div><h2 class="lb-title"></h2><p class="muted lb-desc"></p><p class="credit lb-credit"></p><p><a class="tlink lb-link" href="#"></a></p><p class="lb-count" aria-live="polite"></p></aside>' +
      '<button type="button" class="lb-x" aria-label="Close">&#10005;</button>';
    document.body.appendChild(lb);
    $('.lb-x', lb).addEventListener('click', lbClose);
    $('.lb-prev', lb).addEventListener('click', function () { lbGo(-1); });
    $('.lb-next', lb).addEventListener('click', function () { lbGo(1); });
    lb.addEventListener('click', function (e) { if (e.target === lb || e.target.classList.contains('lb-stage')) lbClose(); });
    lb.addEventListener('keydown', function (e) {
      if (e.key === 'Escape') { lbClose(); }
      else if (e.key === 'ArrowLeft') { lbGo(-1); }
      else if (e.key === 'ArrowRight') { lbGo(1); }
      else if (e.key === 'Tab') {
        var f = $$('button,a[href],video', lb).filter(function (x) { return x.offsetParent !== null; });
        if (!f.length) return;
        var first = f[0], last = f[f.length - 1];
        if (e.shiftKey && document.activeElement === first) { e.preventDefault(); last.focus(); }
        else if (!e.shiftKey && document.activeElement === last) { e.preventDefault(); first.focus(); }
      }
    });
    var x0 = null;
    lb.addEventListener('touchstart', function (e) { x0 = e.touches[0].clientX; }, { passive: true });
    lb.addEventListener('touchend', function (e) {
      if (x0 === null) return;
      var dx = e.changedTouches[0].clientX - x0; x0 = null;
      if (Math.abs(dx) > 50) lbGo(dx < 0 ? 1 : -1);
    }, { passive: true });
  }
  function lbShow() {
    var t = lbList[lbI], d = t.dataset, img = $('img', t), m = $('.lb-media', lb);
    if (d.v) { m.innerHTML = '<video controls playsinline preload="metadata" src="' + esc(d.v) + '"' + (img ? ' poster="' + esc(img.currentSrc || img.src) + '"' : '') + ' style="max-width:100%;max-height:100%"></video>'; }
    else { m.innerHTML = '<img src="' + esc(d.full || (img && (img.currentSrc || img.src)) || '') + '" alt="' + esc(img ? img.alt : '') + '">'; }
    var set = function (sel, v) { var el = $(sel, lb); el.textContent = v || ''; el.hidden = !v; };
    set('.lb-meta', d.m); set('.lb-title', d.t); set('.lb-desc', d.d || (!d.t && img ? img.alt : '')); set('.lb-credit', d.c);
    var a = $('.lb-link', lb); a.parentNode.hidden = !d.h; if (d.h) { a.href = d.h; a.textContent = (d.hl || 'See more') + ' \u2192'; }
    $('.lb-count', lb).textContent = (lbI + 1) + ' of ' + lbList.length;
    var one = lbList.length < 2; $('.lb-prev', lb).hidden = one; $('.lb-next', lb).hidden = one;
  }
  function lbGo(n) { lbI = (lbI + n + lbList.length) % lbList.length; lbShow(); }
  function lbOpen(tile) {
    if (!lb) lbBuild();
    var g = tile.closest('[data-lb]') || document;
    lbList = $$('.tile', g).filter(function (x) { return !x.hidden; });
    lbI = Math.max(0, lbList.indexOf(tile)); lbFrom = tile;
    lb.classList.add('is-open'); document.documentElement.style.overflow = 'hidden';
    lbShow(); $('.lb-x', lb).focus();
  }
  function lbClose() {
    lb.classList.remove('is-open'); $('.lb-media', lb).innerHTML = ''; document.documentElement.style.overflow = '';
    if (lbFrom && lbFrom.focus) lbFrom.focus();
  }
  document.addEventListener('click', function (e) {
    var t = e.target.closest && e.target.closest('.tile');
    if (t) { e.preventDefault(); lbOpen(t); }
  });

  /* ---- Work: project filters and the Projects / Gallery switch ---- */
  var work = $('[data-work]');
  if (work) {
    var cards = $$('[data-tags]', work), fTag = '', fLeague = '', cnt = $('[data-proj-count]', work);
    var apply = function () {
      var n = 0;
      cards.forEach(function (c) {
        var ok = (!fTag || c.dataset.tags.indexOf(fTag) > -1) && (!fLeague || c.dataset.league === fLeague);
        c.hidden = !ok; if (ok) n++;
      });
      if (cnt) cnt.textContent = n + (n === 1 ? ' project' : ' projects');
      $$('[data-pgrid]', work).forEach(function (g) { g.hidden = !$$('[data-tags]', g).some(function (c) { return !c.hidden; }); });
    };
    $$('[data-tag]', work).forEach(function (b) {
      b.addEventListener('click', function () {
        fTag = b.dataset.tag;
        $$('[data-tag]', work).forEach(function (x) { x.setAttribute('aria-pressed', x === b ? 'true' : 'false'); });
        apply();
      });
    });
    var ls = $('[data-league-sel]', work);
    if (ls) ls.addEventListener('change', function () { fLeague = ls.value; apply(); });
    var views = { projects: $('[data-view=projects]', work), gallery: $('[data-view=gallery]', work) };
    var setView = function (v, push) {
      Object.keys(views).forEach(function (k) { views[k].hidden = k !== v; });
      $$('[data-show]', work).forEach(function (b) { b.setAttribute('aria-pressed', b.dataset.show === v ? 'true' : 'false'); });
      if (v === 'gallery') { var g = $('[data-gallery]', views.gallery); if (g) { if (g._start) g._start(); else g.dataset.want = '1'; } }
      if (push) history.replaceState(null, '', v === 'gallery' ? '?view=gallery' : location.pathname);
    };
    $$('[data-show]', work).forEach(function (b) { b.addEventListener('click', function () { setView(b.dataset.show, true); }); });
    setView(/view=gallery/.test(location.search) ? 'gallery' : 'projects', false);
  }

  /* ---- big galleries: filters, search, progressive loading ---- */
  $$('[data-gallery]').forEach(function (root) {
    var grid = $('.mosaic', root), more = $('[data-more]', root), count = $('[data-count]', root);
    var BATCH = parseInt(root.dataset.batch || '48', 10);
    var all = null, list = [], shown = 0, f = { cat: root.dataset.cat || '', team: '', year: '', q: '' }, started = false;
    var qs = new URLSearchParams(location.search);
    ['cat', 'team', 'year'].forEach(function (k) { if (qs.get(k)) f[k] = qs.get(k); });
    function tile(it, i) {
      var b = document.createElement('button');
      b.type = 'button'; b.className = 'tile' + (i % 13 === 0 ? ' big' : '');
      b.setAttribute('aria-label', 'View details: ' + (it.a || it.t || 'photo'));
      if (it.t) b.dataset.t = it.t; if (it.m) b.dataset.m = it.m; if (it.c) b.dataset.c = it.c;
      if (it.d) b.dataset.d = it.d; if (it.h) { b.dataset.h = it.h; b.dataset.hl = it.hl || ''; }
      var im = document.createElement('img'); b.dataset.full = it.i; im.alt = it.a || ''; im.loading = 'lazy'; im.decoding = 'async';
      if (i % 13 !== 0) { im.onerror = function () { im.onerror = null; im.src = it.i; }; im.src = '/thumbs' + it.i; } else { im.src = it.i; }
      b.appendChild(im);
      var head = it.t || it.d || it.a;
      if (head) {
        var cap = document.createElement('span'); cap.className = 'cap'; cap.setAttribute('aria-hidden', 'true');
        cap.innerHTML = '<b>' + esc(head) + '</b>' + (it.m && it.t ? '<small>' + esc(it.m) + '</small>' : '') + (it.p ? '<i>See the full project \u2192</i>' : '');
        b.appendChild(cap);
      }
      return b;
    }
    function addBatch() {
      var end = Math.min(shown + BATCH, list.length), frag = document.createDocumentFragment();
      for (var i = shown; i < end; i++) frag.appendChild(tile(list[i], i));
      grid.appendChild(frag); shown = end;
      if (more) more.hidden = shown >= list.length;
      if (count) count.textContent = list.length ? 'Showing ' + shown + ' of ' + list.length + ' photos' : 'No photos match. Try another filter.';
    }
    function refresh() {
      var q = f.q.toLowerCase();
      list = all.filter(function (it) {
        return (!f.cat || it.cat === f.cat || it.g === f.cat) && (!f.team || it.team === f.team) && (!f.year || String(it.y) === f.year) && (!q || (it.q || '').indexOf(q) > -1);
      });
      grid.innerHTML = ''; shown = 0; addBatch();
      $$('[data-cat]', root).forEach(function (b) { b.setAttribute('aria-pressed', b.dataset.cat === f.cat ? 'true' : 'false'); });
      $$('[data-only]', root).forEach(function (el) { el.hidden = el.dataset.only !== f.cat; });
      $$('[data-key]', root).forEach(function (s) { if (s.value !== f[s.dataset.key]) s.value = f[s.dataset.key]; });
    }
    function start() {
      if (started) return; started = true;
      fetch(root.dataset.gallery).then(function (r) { return r.json(); }).then(function (d) {
        all = d; all.forEach(function (it) { it.q = [it.t, it.m, it.d, it.team, it.y].join(' ').toLowerCase(); });
        refresh();
      }).catch(function () { if (count) count.textContent = 'The gallery could not load. Please refresh the page.'; });
    }
    root._start = start;
    $$('[data-cat]', root).forEach(function (b) { b.addEventListener('click', function () { f.cat = b.dataset.cat; if (f.cat !== 'mcmc' && root.dataset.mixed) { f.team = ''; f.year = ''; } refresh(); }); });
    $$('[data-key]', root).forEach(function (s) { s.addEventListener('change', function () { f[s.dataset.key] = s.value; refresh(); }); });
    var si = $('[data-search]', root), timer;
    if (si) si.addEventListener('input', function () { clearTimeout(timer); timer = setTimeout(function () { f.q = si.value.trim(); if (all) refresh(); }, 180); });
    if (more) {
      more.addEventListener('click', addBatch);
      if ('IntersectionObserver' in window) new IntersectionObserver(function (en) { if (en[0].isIntersecting && all && shown < list.length) addBatch(); }, { rootMargin: '600px' }).observe(more);
    }
    if (!root.dataset.lazy || root.dataset.want) start();
  });

  /* ---- simple pill filters on static grids (team pages, archive) ---- */
  $$('[data-filter-group]').forEach(function (g) {
    var items = $$('[data-val]', g);
    $$('[data-pick]', g).forEach(function (b) {
      b.addEventListener('click', function () {
        $$('[data-pick]', g).forEach(function (x) { x.setAttribute('aria-pressed', x === b ? 'true' : 'false'); });
        items.forEach(function (it) { it.hidden = !!b.dataset.pick && it.dataset.val !== b.dataset.pick; });
      });
    });
  });
})();
