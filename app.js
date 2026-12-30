(function () {
  var chips = Array.prototype.slice.call(document.querySelectorAll('.chip'));
  var cards = Array.prototype.slice.call(document.querySelectorAll('.card'));
  var bankSel = document.getElementById('bankFilter');
  var resultsEl = document.getElementById('results');
  var total = cards.length;

  var reduceMotion = window.matchMedia && window.matchMedia('(prefers-reduced-motion: reduce)');
  var smoothOk = 'scrollBehavior' in document.documentElement.style;
  var scrollBehavior = function () { return reduceMotion && reduceMotion.matches ? 'auto' : 'smooth'; };
  function scrollToY(top) {
    if (smoothOk) window.scrollTo({ top: top, behavior: scrollBehavior() });
    else window.scrollTo(0, top);
  }

  var state = { tag: 'all', bank: 'all' };

  function applyFilters() {
    chips.forEach(function (chip) {
      var isMatch = chip.getAttribute('data-filter') === state.tag;
      chip.classList.toggle('active', isMatch);
      chip.setAttribute('aria-selected', isMatch ? 'true' : 'false');
    });
    var shown = 0;
    cards.forEach(function (card) {
      var tags = (card.getAttribute('data-tag') || '').split(/\s+/);
      var bank = card.getAttribute('data-bank') || '';
      var visible = (state.tag === 'all' || tags.indexOf(state.tag) !== -1) &&
                    (state.bank === 'all' || bank === state.bank);
      card.style.display = visible ? '' : 'none';
      if (visible) shown++;
    });
    if (resultsEl) {
      resultsEl.textContent = shown === total
        ? 'Показано: все ' + total
        : 'Показано: ' + shown + ' из ' + total;
    }
    if (bankSel) bankSel.value = state.bank;
  }

  function syncUrl() {
    if (!window.history || !history.replaceState) return;
    try {
      var p = new URLSearchParams(location.search);
      if (state.tag === 'all') p.delete('tag'); else p.set('tag', state.tag);
      if (state.bank === 'all') p.delete('bank'); else p.set('bank', state.bank);
      var q = p.toString();
      history.replaceState(null, '', location.pathname + (q ? '?' + q : '') + location.hash);
    } catch (e) { /* file:// и старые браузеры — не критично */ }
  }

  // после смены фильтра возвращаемся к началу каталога, если пользователь уже ниже
  function scrollToCardsIfNeeded() {
    var grid = document.getElementById('grid');
    if (!grid) return;
    var top = grid.getBoundingClientRect().top + window.scrollY - 130;
    if (window.scrollY > top) scrollToY(top);
  }

  chips.forEach(function (chip) {
    chip.addEventListener('click', function () {
      state.tag = chip.getAttribute('data-filter') || 'all';
      applyFilters();
      syncUrl();
      scrollToCardsIfNeeded();
    });
  });

  if (bankSel) {
    bankSel.addEventListener('change', function () {
      state.bank = bankSel.value || 'all';
      applyFilters();
      syncUrl();
      scrollToCardsIfNeeded();
    });
  }

  // начальное состояние из адреса: ?tag=вклады&bank=vtb
  var params = new URLSearchParams(location.search);
  var tagParam = params.get('tag');
  if (tagParam && chips.some(function (c) { return c.getAttribute('data-filter') === tagParam; })) {
    state.tag = tagParam;
  }
  var bankParam = params.get('bank');
  if (bankParam && bankSel && Array.prototype.some.call(bankSel.options, function (o) { return o.value === bankParam; })) {
    state.bank = bankParam;
  }
  applyFilters();

  // в мобильной ленте фильтров подсвечиваем активную категорию
  var bar = document.querySelector('.chips');
  if (bar) {
    var activeChip = chips.filter(function (c) { return c.classList.contains('active'); })[0];
    if (activeChip) bar.scrollLeft = Math.max(0, activeChip.offsetLeft - 16);
  }

  // подстановка субметки канала
  var src = params.get('src') || 'seo';
  document.querySelectorAll('a.cta').forEach(function (a) {
    if (a.href.indexOf('sub4=seo') !== -1) {
      a.href = a.href.replace('sub4=seo', 'sub4=' + encodeURIComponent(src));
    }
    a.addEventListener('click', function () {
      if (window.ncTrack) {
        window.ncTrack(a.getAttribute('data-oid'), src);
      }
    });
  });

  // кнопка «наверх»
  var toTop = document.querySelector('.to-top');
  if (toTop) {
    var toggleTop = function () {
      toTop.classList.toggle('visible', window.scrollY > 700);
    };
    window.addEventListener('scroll', toggleTop, { passive: true });
    toggleTop();
    toTop.addEventListener('click', function () {
      scrollToY(0);
      var first = document.querySelector('.chip.active');
      if (first && first.focus) first.focus({ preventScroll: true });
    });
  }
})();
