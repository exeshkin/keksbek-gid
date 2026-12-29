(function () {
  var chips = Array.prototype.slice.call(document.querySelectorAll('.chip'));
  var cards = Array.prototype.slice.call(document.querySelectorAll('.card'));
  var reduceMotion = window.matchMedia && window.matchMedia('(prefers-reduced-motion: reduce)');
  var smoothOk = 'scrollBehavior' in document.documentElement.style;
  var scrollBehavior = function () { return reduceMotion && reduceMotion.matches ? 'auto' : 'smooth'; };
  function scrollToY(top) {
    if (smoothOk) window.scrollTo({ top: top, behavior: scrollBehavior() });
    else window.scrollTo(0, top);
  }

  function applyFilter(filterValue) {
    var activeFilter = filterValue || 'all';
    chips.forEach(function (chip) {
      var isMatch = chip.getAttribute('data-filter') === activeFilter;
      chip.classList.toggle('active', isMatch);
      chip.setAttribute('aria-selected', isMatch ? 'true' : 'false');
    });
    cards.forEach(function (card) {
      var tags = (card.getAttribute('data-tag') || '').split(/\s+/);
      var visible = activeFilter === 'all' || tags.indexOf(activeFilter) !== -1;
      card.style.display = visible ? '' : 'none';
    });
  }

  // после смены фильтра возвращаемся к началу каталога, если пользователь уже ниже
  function scrollToCardsIfNeeded() {
    var grid = document.getElementById('grid');
    if (!grid) return;
    var top = grid.getBoundingClientRect().top + window.scrollY - 120;
    if (window.scrollY > top) {
      scrollToY(top);
    }
  }

  chips.forEach(function (chip) {
    chip.addEventListener('click', function () {
      applyFilter(chip.getAttribute('data-filter'));
      scrollToCardsIfNeeded();
    });
  });

  var params = new URLSearchParams(location.search);
  var tagParam = params.get('tag');
  if (tagParam && chips.some(function (c) { return c.getAttribute('data-filter') === tagParam; })) {
    applyFilter(tagParam);
  }

  // в мобильной ленте фильтров подсвечиваем активную категорию
  if (chips.length && chips[0].scrollIntoView) {
    var bar = document.querySelector('.chips');
    if (bar) {
      var el = [].filter.call(chips, function (c) { return c.classList.contains('active'); })[0];
      if (el) bar.scrollLeft = Math.max(0, el.offsetLeft - 16);
    }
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
