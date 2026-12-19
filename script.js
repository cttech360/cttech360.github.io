// Fade sections in as they scroll into view. Without JS or with reduced motion, everything just shows.
(function () {
  var els = document.querySelectorAll('.reveal');
  if (!('IntersectionObserver' in window) || window.matchMedia('(prefers-reduced-motion: reduce)').matches) {
    els.forEach(function (e) { e.classList.add('visible'); });
    return;
  }
  var io = new IntersectionObserver(function (entries) {
    entries.forEach(function (en) {
      if (en.isIntersecting) { en.target.classList.add('visible'); io.unobserve(en.target); }
    });
  }, { threshold: 0.12 });
  els.forEach(function (e) { io.observe(e); });
  setTimeout(function () { els.forEach(function (e) { e.classList.add('visible'); }); }, 2500);
})();

// Build activity from stats.json (aggregate numbers written by scripts/update_stats.py). Hidden if it can't load.
(function () {
  var box = document.getElementById('build-stats');
  if (!box || !window.fetch) return;
  fetch('stats.json', { cache: 'no-cache' }).then(function (r) { return r.json(); }).then(function (s) {
    document.getElementById('st-commits').textContent = s.commits;
    document.getElementById('st-days').textContent = s.activeDays;
    document.getElementById('st-since').textContent = new Date(s.firstCommit + 'T00:00:00').toLocaleDateString(undefined, { month: 'short', year: 'numeric' });
    var max = Math.max.apply(null, s.weeklyCommits.concat([1]));
    var bars = document.getElementById('st-bars');
    s.weeklyCommits.forEach(function (n) {
      var i = document.createElement('i');
      i.style.height = (n ? Math.max(6, Math.round(n / max * 100)) : 4) + '%';
      if (!n) i.className = 'zero';
      i.title = n + ' commits';
      bars.appendChild(i);
    });
    var langs = s.languages.map(function (l) { return l.name; }).join(', ');
    document.getElementById('st-note').textContent = 'Private repository. Last ' + s.weeksShown + ' weeks, one bar per week. ' + langs + '. Updated ' + s.updated + '.';
    box.hidden = false;
  }).catch(function () {});
})();
