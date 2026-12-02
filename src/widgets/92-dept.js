/* Auswahl der Abteilung: zeigt in den Übungen nur die Beispiele der gewählten Abteilung ([data-dept]). */
App.widget('dept', function (root) {
  var KEY = 'k5-abteilung', art = root.closest('article') || document;
  var btns = root.querySelectorAll('button[data-value]');
  function stored() { try { return localStorage.getItem(KEY); } catch (e) { return null; } }
  function apply(v) {
    var ok = false, i;
    for (i = 0; i < btns.length; i++) if (btns[i].getAttribute('data-value') === v) ok = true;
    if (!ok) v = btns[0].getAttribute('data-value');
    for (i = 0; i < btns.length; i++) btns[i].setAttribute('aria-pressed', String(btns[i].getAttribute('data-value') === v));
    var vars = art.querySelectorAll('[data-dept]');
    for (i = 0; i < vars.length; i++) vars[i].hidden = vars[i].getAttribute('data-dept') !== v;
  }
  for (var k = 0; k < btns.length; k++) (function (b) {
    b.addEventListener('click', function () {
      var v = b.getAttribute('data-value');
      try { localStorage.setItem(KEY, v); } catch (e) {}
      apply(v);
    });
  })(btns[k]);
  apply(App.mode === 'print' ? null : stored()); // im PDF immer «Allgemein»
});
