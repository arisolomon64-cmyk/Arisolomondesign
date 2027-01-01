/* My Story: scroll story. Optional enhancement only: on phones, moments after the
   first four become tap-to-open. Without this script everything is simply open. */
(function () {
  var root = document.querySelector('.ssx');
  if (!root) return;
  root.classList.add('ssx-js');
  var items = Array.prototype.slice.call(root.querySelectorAll('.ssx-item'));
  var phone = window.matchMedia('(max-width: 760px)');
  function setOpen(item, open) {
    item.classList.toggle('is-closed', !open);
    var b = item.querySelector('.ssx-toggle');
    if (b) b.setAttribute('aria-expanded', String(open));
  }
  function apply() {
    items.forEach(function (it, i) { setOpen(it, !phone.matches || i < 4 || ('#' + it.id) === location.hash); });
  }
  apply();
  if (phone.addEventListener) phone.addEventListener('change', apply);
  root.addEventListener('click', function (e) {
    var b = e.target.closest('.ssx-toggle');
    if (!b || !phone.matches) return;
    var it = b.closest('.ssx-item');
    setOpen(it, it.classList.contains('is-closed'));
  });
})();
