/* applies the saved theme before the first paint, so a dark choice never flashes white */
(function () {
  try {
    var t = localStorage.getItem('sendero:tema');
    if (t === 'light' || t === 'dark') document.documentElement.dataset.theme = t;
  } catch (e) {}
})();
