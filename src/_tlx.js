/* My Story: interactive timeline. No dependencies.
   Reads the moments from <script type="application/json" id="tlx-data">.
   Each moment: { year, big, date, type, title, text, linkLabel, href, img?, alt?, credit?, fit?, video? } */
(function () {
  var root = document.querySelector('.tlx');
  var dataEl = document.getElementById('tlx-data');
  if (!root || !dataEl) return;
  var all = JSON.parse(dataEl.textContent || '[]');
  if (!all.length) return;

  var $ = function (s) { return root.querySelector(s); };
  var range = $('.tlx-range'), fill = $('.tlx-fill'), chip = $('.tlx-chip');
  var yearsEl = $('.tlx-years'), track = $('.tlx-track'), filmRow = $('.tlx-film-row');
  var stage = $('.tlx-stage'), ghost = $('.tlx-ghost');
  var elType = $('.tlx-type'), elCount = $('.tlx-count'), elTitle = $('.tlx-title'), elText = $('.tlx-text');
  var elLink = $('.tlx-link'), elMedia = $('.tlx-media'), elCredit = $('.tlx-credit');
  var prev = $('.tlx-step-prev'), next = $('.tlx-step-next'), play = $('.tlx-playbtn');
  var pills = Array.prototype.slice.call(root.querySelectorAll('.tlx-pill'));

  var list = all.map(function (_, i) { return i; }); // indexes into `all` that pass the filter
  var pos = 0;                                       // position inside `list`
  var timer = null;
  var esc = function (s) { return String(s == null ? '' : s).replace(/[&<>"]/g, function (c) { return { '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;' }[c]; }); };
  var pct = function (i) { return all.length > 1 ? (i / (all.length - 1)) * 100 : 0; };
  var pad = function (n) { return (n < 10 ? '0' : '') + n; };

  /* build the fixed parts once: year labels, dots, filmstrip */
  var seen = {};
  all.forEach(function (m, i) {
    if (!seen[m.year]) {
      seen[m.year] = true;
      var y = document.createElement('span');
      y.className = 'tlx-year'; y.textContent = /^\d{4}$/.test(m.year) ? m.year : m.big; y.style.left = pct(i) + '%'; y.dataset.year = m.year;
      yearsEl.appendChild(y);
    }
    var d = document.createElement('button');
    d.type = 'button'; d.className = 'tlx-dot'; d.style.left = pct(i) + '%';
    d.setAttribute('aria-label', m.date + ': ' + m.title); d.dataset.i = i;
    track.insertBefore(d, range);
    var t = document.createElement('button');
    t.type = 'button'; t.className = 'tlx-th'; t.dataset.i = i; t.setAttribute('aria-label', m.title);
    t.innerHTML = m.img ? '<img src="' + esc(m.img) + '" alt="" loading="lazy"' + (m.fit === 'contain' ? ' class="is-contain"' : '') + '>' : esc(m.big);
    filmRow.appendChild(t);
  });
  var dots = Array.prototype.slice.call(root.querySelectorAll('.tlx-dot'));
  var thumbs = Array.prototype.slice.call(root.querySelectorAll('.tlx-th'));
  var years = Array.prototype.slice.call(root.querySelectorAll('.tlx-year'));

  function show(p, animate) {
    pos = Math.max(0, Math.min(list.length - 1, p));
    var i = list[pos], m = all[i];
    range.max = String(list.length - 1); range.value = String(pos);
    range.setAttribute('aria-valuetext', m.date + ': ' + m.title);
    /* the thumb sits at pos/(n-1) of the range; move the fill, dots and chip to match */
    var thumbPct = list.length > 1 ? (pos / (list.length - 1)) * 100 : 0;
    fill.style.width = thumbPct + '%';
    chip.style.left = Math.max(8, Math.min(92, thumbPct)) + '%'; chip.textContent = m.date;
    dots.forEach(function (d) {
      var di = +d.dataset.i, li = list.indexOf(di);
      d.classList.toggle('is-dim', li < 0);
      d.classList.toggle('is-past', li >= 0 && li <= pos);
      d.style.left = (li >= 0 && list.length > 1 ? (li / (list.length - 1)) * 100 : pct(di)) + '%';
      d.style.display = li < 0 && list.length !== all.length ? 'none' : '';
    });
    years.forEach(function (y) {
      var first = -1;
      for (var k = 0; k < list.length; k++) { if (all[list[k]].year === y.dataset.year) { first = k; break; } }
      y.style.display = first < 0 ? 'none' : '';
      if (first >= 0) y.style.left = (list.length > 1 ? (first / (list.length - 1)) * 100 : 0) + '%';
      y.classList.toggle('is-on', y.dataset.year === m.year);
    });
    /* hide any year label that would collide with the one before it */
    var lastRight = -1e9;
    years.forEach(function (y) {
      if (y.style.display === 'none') return;
      var r = y.getBoundingClientRect();
      if (r.left < lastRight + 10) y.style.display = 'none'; else lastRight = r.right;
    });
    var visible = 0, at = 0;
    thumbs.forEach(function (t) {
      var li = list.indexOf(+t.dataset.i);
      t.classList.toggle('is-hidden', li < 0);
      t.classList.toggle('is-on', li === pos);
      if (li >= 0) { if (li === pos) at = visible; visible++; }
    });
    filmRow.style.transform = 'translateX(calc(var(--tw) / -2 - (var(--tw) + 10px) * ' + at + '))';

    ghost.textContent = /^\d{4}$/.test(m.big) ? m.big.slice(2) : '';
    elType.textContent = m.type;
    elCount.textContent = pad(pos + 1) + ' / ' + pad(list.length);
    elTitle.textContent = m.title;
    elText.textContent = m.text;
    elLink.textContent = m.linkLabel + ' \u2192'; elLink.href = m.href;
    elMedia.innerHTML = m.img
      ? '<img src="' + esc(m.img) + '" alt="' + esc(m.alt || m.title) + '"' + (m.fit === 'contain' ? ' class="is-contain"' : '') + '>' +
        (m.video ? '<a class="tlx-play" href="' + esc(m.href) + '" aria-label="Watch: ' + esc(m.title) + '">\u25B6</a>' : '')
      : '<span class="tlx-big">' + esc(m.big) + '</span>';
    elCredit.textContent = m.credit || '';

    var p = pos > 0 ? all[list[pos - 1]] : null, n = pos < list.length - 1 ? all[list[pos + 1]] : null;
    prev.disabled = !p; next.disabled = !n;
    prev.querySelector('small').textContent = p ? 'Back \u00B7 ' + p.date : 'Start of the story';
    prev.querySelector('b').textContent = p ? p.title : '';
    next.querySelector('small').textContent = n ? 'Next \u00B7 ' + n.date : 'You are up to date';
    next.querySelector('b').textContent = n ? n.title : '';

    if (animate !== false) {
      [$('.tlx-copy'), $('.tlx-fig')].forEach(function (el) { el.classList.remove('tlx-swap'); void el.offsetWidth; el.classList.add('tlx-swap'); });
    }
  }

  function stop() { if (timer) { clearInterval(timer); timer = null; } play.setAttribute('aria-pressed', 'false'); play.querySelector('span').textContent = 'Play the story'; play.querySelector('i').textContent = '\u25B6'; }
  function start() {
    if (pos >= list.length - 1) show(0);
    play.setAttribute('aria-pressed', 'true'); play.querySelector('span').textContent = 'Pause'; play.querySelector('i').textContent = '\u275A\u275A';
    timer = setInterval(function () { if (pos >= list.length - 1) { stop(); return; } show(pos + 1); }, 3400);
  }

  range.addEventListener('input', function () { stop(); show(+range.value); });
  prev.addEventListener('click', function () { stop(); show(pos - 1); });
  next.addEventListener('click', function () { stop(); show(pos + 1); });
  play.addEventListener('click', function () { timer ? stop() : start(); });
  root.addEventListener('click', function (e) {
    var b = e.target.closest('.tlx-dot, .tlx-th');
    if (!b) return;
    var li = list.indexOf(+b.dataset.i);
    if (li >= 0) { stop(); show(li); }
  });
  root.addEventListener('keydown', function (e) {
    if (e.target === range || /^(INPUT|SELECT|TEXTAREA)$/.test(e.target.tagName)) return;
    if (e.key === 'ArrowRight') { stop(); show(pos + 1); } else if (e.key === 'ArrowLeft') { stop(); show(pos - 1); }
  });
  pills.forEach(function (b) {
    b.addEventListener('click', function () {
      var f = b.dataset.type || '';
      var keep = all[list[pos]];
      list = [];
      all.forEach(function (m, i) { if (!f || m.type === f) list.push(i); });
      if (!list.length) list = all.map(function (_, i) { return i; });
      pills.forEach(function (x) { x.setAttribute('aria-pressed', String(x === b)); });
      stop();
      var at = list.indexOf(all.indexOf(keep));
      show(at >= 0 ? at : 0);
    });
  });
  document.addEventListener('visibilitychange', function () { if (document.hidden) stop(); });

  /* open on a specific moment with #m=5 (1-based), otherwise on the first */
  var h = /[#&]m=(\d+)/.exec(location.hash);
  show(h ? Math.min(all.length, Math.max(1, +h[1])) - 1 : 0, false);
})();
