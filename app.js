(function () {
  // фильтр по категориям
  var chips = document.querySelectorAll('.chip');
  var cards = document.querySelectorAll('.card');
  chips.forEach(function (chip) {
    chip.addEventListener('click', function () {
      chips.forEach(function (c) { c.classList.remove('active'); });
      chip.classList.add('active');
      var f = chip.getAttribute('data-filter');
      cards.forEach(function (card) {
        var tags = (card.getAttribute('data-tag') || '');
        card.style.display = (f === 'all' || tags.indexOf(f) !== -1) ? '' : 'none';
      });
    });
  });

  // авто-фильтр по ?tag=вклады / кешбэк ... (для рекламных групп)
  var qs0 = new URLSearchParams(location.search);
  var tag0 = qs0.get('tag');
  if (tag0) {
    var target0 = Array.prototype.find.call(chips, function (c) { return c.getAttribute('data-filter') === tag0; });
    if (target0) { target0.click(); }
  }

  // канал трафика: подставляем sub4 (seo / direct / ...) из адреса страницы
  var params = new URLSearchParams(location.search);
  var src = params.get('src') || 'seo';
  document.querySelectorAll('a.cta').forEach(function (a) {
    a.href = a.href.replace('sub4=seo', 'sub4=' + encodeURIComponent(src));
    a.addEventListener('click', function () {
      // задел под собственную телеметрию (задача 2.3)
      if (window.ncTrack) { window.ncTrack(a.getAttribute('data-oid'), src); }
    });
  });
})();
