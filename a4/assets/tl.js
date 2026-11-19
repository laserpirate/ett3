/* ett3 A4 timeline v01: enhances a plain ordered list (works without JS) into a horizontal, filterable, draggable timeline */
(function () {
  var reduce = window.matchMedia && matchMedia('(prefers-reduced-motion: reduce)').matches;
  [].forEach.call(document.querySelectorAll('.tl'), function (tl) {
    var list = tl.querySelector('.tl-list'); if (!list) return;
    var cats = {}; try { cats = JSON.parse(tl.getAttribute('data-cats') || '{}'); } catch (e) {}
    tl.classList.add('tl-on');
    // filter row: square toggles by category
    var row = document.createElement('div'); row.className = 'tl-filters'; row.setAttribute('role', 'group'); row.setAttribute('aria-label', 'Filter events');
    var off = {};
    Object.keys(cats).forEach(function (k) {
      var b = document.createElement('button'); b.type = 'button'; b.className = 'tl-f cat-' + k; b.textContent = cats[k]; b.setAttribute('aria-pressed', 'true');
      b.addEventListener('click', function () {
        off[k] = !off[k]; b.setAttribute('aria-pressed', off[k] ? 'false' : 'true');
        [].forEach.call(list.querySelectorAll('.tl-ev'), function (li) { li.hidden = !!off[li.getAttribute('data-cat')]; });
      });
      row.appendChild(b);
    });
    var nav = document.createElement('div'); nav.className = 'tl-nav';
    [['Earlier', -1], ['Later', 1]].forEach(function (a) {
      var b = document.createElement('button'); b.type = 'button'; b.textContent = a[0];
      b.addEventListener('click', function () { step(a[1]); }); nav.appendChild(b);
    });
    row.appendChild(nav);
    tl.insertBefore(row, list);
    function step(d) { list.scrollBy({ left: d * Math.max(260, list.clientWidth * 0.8), behavior: reduce ? 'auto' : 'smooth' }); }
    // keyboard
    list.setAttribute('tabindex', '0');
    list.addEventListener('keydown', function (e) { if (e.key === 'ArrowRight') { step(1); e.preventDefault(); } else if (e.key === 'ArrowLeft') { step(-1); e.preventDefault(); } });
    // drag to scroll (mouse / pen; touch scrolls natively)
    var down = false, sx = 0, sl = 0, moved = false;
    list.addEventListener('pointerdown', function (e) { if (e.pointerType === 'touch') return; down = true; moved = false; sx = e.clientX; sl = list.scrollLeft; });
    window.addEventListener('pointermove', function (e) { if (!down) return; var dx = e.clientX - sx; if (Math.abs(dx) > 4) { moved = true; list.classList.add('drag'); } list.scrollLeft = sl - dx; });
    window.addEventListener('pointerup', function () { down = false; list.classList.remove('drag'); });
    list.addEventListener('click', function (e) { if (moved) { e.preventDefault(); e.stopPropagation(); moved = false; } }, true);
  });
  // deep link to an event by #id
  function jump() {
    var id = decodeURIComponent((location.hash || '').slice(1)); if (!id) return;
    var el = document.getElementById(id); if (!el || !el.classList.contains('tl-ev')) return;
    [].forEach.call(document.querySelectorAll('.tl-ev.hit'), function (x) { x.classList.remove('hit'); });
    el.classList.add('hit'); el.hidden = false;
    el.scrollIntoView({ behavior: 'auto', block: 'center', inline: 'center' });
  }
  window.addEventListener('hashchange', jump); jump();
})();
