(function () {
  var chips = Array.prototype.slice.call(document.querySelectorAll('.chip'));
  var cards = Array.prototype.slice.call(document.querySelectorAll('.card'));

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

  chips.forEach(function (chip) {
    chip.addEventListener('click', function () {
      applyFilter(chip.getAttribute('data-filter'));
    });
  });

  var params = new URLSearchParams(location.search);
  var tagParam = params.get('tag');
  if (tagParam && chips.some(function (c) { return c.getAttribute('data-filter') === tagParam; })) {
    applyFilter(tagParam);
  }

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
})();