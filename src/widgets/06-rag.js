App.widget('rag', function (root, ctx) {
  var el = App.el, svg = App.svg;
  var FLOWS = {
    plain: {
      boxes: [
        { id: 'q', t: 'Deine Frage', sub: '«Kurzzeitvermietung: ab wann Bewilligung?»' },
        { id: 'm', t: 'Modell', sub: 'nur Trainingsdaten', cls: 'model' },
        { id: 'a', t: 'Antwort', sub: 'aus dem Gedächtnis' }
      ],
      edges: [['q', 'm'], ['m', 'a']],
      note: 'Die Frage geht direkt ans Modell. Das Wohnbaureglement ist nirgends im Prompt, die Antwort klingt sicher und ist ungesichert.',
      answer: { weak: true, tag: 'unsicher', txt: 'Das ist je nach Gemeinde unterschiedlich geregelt. Viele Gemeinden kennen keine besondere Bewilligung, andere setzen eine Obergrenze. Bitte prüfen Sie das Reglement Ihrer Gemeinde.' }
    },
    rag: {
      boxes: [
        { id: 'q', t: 'Deine Frage', sub: '«Kurzzeitvermietung: ab wann Bewilligung?»' },
        { id: 's', t: 'Suche', sub: 'in deinen Dokumenten', cls: 'tool' },
        { id: 'p', t: '3 Textstellen', sub: 'Wohnbaureglement, …' },
        { id: 'm', t: 'Modell', sub: 'Frage + Textstellen', cls: 'model' },
        { id: 'a', t: 'Antwort', sub: 'mit Quelle' }
      ],
      edges: [['q', 's'], ['s', 'p'], ['p', 'm'], ['m', 'a']],
      note: 'Die Software sucht zuerst die passenden Textstellen und legt sie dem Modell zur Frage. Das Modell hat nichts gelernt; es hat gelesen.',
      answer: { weak: false, tag: 'mit Quelle', txt: 'Wer Räumlichkeiten für mehr als 90 Nächte pro Kalenderjahr kurzzeitig vermietet oder dafür anbietet, braucht eine Bewilligung (Art. 10 Abs. 1 Wohnbaureglement der Stadt Kriens).' }
    }
  };
  var LAYOUT = {
    plain: {
      h: { W: 900, H: 250, boxes: { q: [60, 95, 220, 60], m: [340, 95, 220, 60], a: [620, 95, 220, 60] } },
      v: { W: 520, H: 250, boxes: { q: [130, 10, 260, 60], m: [130, 95, 260, 60], a: [130, 180, 260, 60] } }
    },
    rag: {
      h: { W: 900, H: 250, boxes: { q: [20, 95, 150, 60], s: [205, 95, 150, 60], p: [390, 95, 150, 60], m: [575, 95, 150, 60], a: [760, 95, 120, 60] } },
      v: { W: 520, H: 430, boxes: { q: [130, 10, 260, 60], s: [130, 100, 260, 60], p: [130, 190, 260, 60], m: [130, 280, 260, 60], a: [130, 370, 260, 60] } }
    }
  };
  var state = { mode: 'plain' };
  root.classList.add('w');
  var ctl = el('div', { class: 'ctl' }, root);
  var seg = el('div', { class: 'seg', role: 'group', 'aria-label': 'Modus' }, ctl);
  var bP = el('button', { type: 'button', 'aria-pressed': 'true', text: 'Ohne Dokumente' }, seg);
  var bR = el('button', { type: 'button', 'aria-pressed': 'false', text: 'Mit Dokumenten (RAG)' }, seg);
  var s = svg('svg', { class: 'rg-svg', viewBox: '0 0 900 250', role: 'img', 'aria-label': 'Ablauf' }, root);
  var defs = svg('defs', {}, s); var mk = svg('marker', { id: 'rg-head', markerWidth: 8, markerHeight: 8, refX: 7, refY: 4, orient: 'auto' }, defs); svg('path', { d: 'M0 0 L8 4 L0 8 Z', fill: 'var(--ink-3)' }, mk);
  var gE = svg('g', {}, s), gB = svg('g', {}, s);
  var cap = el('div', { class: 'rg-cap', 'aria-live': 'polite' }, root);
  var ans = el('div', { class: 'rg-ans', 'aria-live': 'polite' }, root);
  function build() {
    var f = FLOWS[state.mode], narrow = root.clientWidth < 700, L = LAYOUT[state.mode][narrow ? 'v' : 'h'], boxes = {};
    s.setAttribute('viewBox', '0 0 ' + L.W + ' ' + L.H);
    gE.innerHTML = ''; gB.innerHTML = '';
    f.boxes.forEach(function (bd) {
      var g0 = L.boxes[bd.id], b = { x: g0[0], y: g0[1], w: g0[2], h: g0[3] };
      var g = svg('g', {}, gB);
      svg('rect', { class: 'rg-box' + (bd.cls ? ' ' + bd.cls : ''), x: b.x, y: b.y, width: b.w, height: b.h }, g);
      svg('text', { class: 'rg-t', x: b.x + b.w / 2, y: b.y + 26 }, g).textContent = bd.t;
      svg('text', { class: 'rg-t sub', x: b.x + b.w / 2, y: b.y + 44 }, g).textContent = bd.sub;
      boxes[bd.id] = b;
    });
    f.edges.forEach(function (e) {
      var a = boxes[e[0]], b = boxes[e[1]], d;
      if (b.y >= a.y + a.h) d = 'M' + (a.x + a.w / 2) + ' ' + (a.y + a.h) + ' L' + (b.x + b.w / 2) + ' ' + b.y;
      else d = 'M' + (a.x + a.w) + ' ' + (a.y + a.h / 2) + ' L' + b.x + ' ' + (b.y + b.h / 2);
      svg('path', { class: 'rg-edge', d: d, 'marker-end': 'url(#rg-head)' }, gE);
    });
    cap.textContent = f.note;
    ans.innerHTML = ''; ans.classList.toggle('weak', f.answer.weak);
    var k = el('span', { class: 'k', text: 'Antwort' }, ans);
    el('span', { class: 'tag' + (f.answer.weak ? '' : ' ok'), text: f.answer.tag }, k);
    ans.appendChild(document.createTextNode(f.answer.txt));
  }
  function setMode(m) { state.mode = m; bP.setAttribute('aria-pressed', String(m === 'plain')); bR.setAttribute('aria-pressed', String(m === 'rag')); build(); }
  bP.addEventListener('click', function () { setMode('plain'); }); bR.addEventListener('click', function () { setMode('rag'); });
  build();
  var rt = null; window.addEventListener('resize', function () { clearTimeout(rt); rt = setTimeout(function () { if (ctx.active()) build(); }, 150); });
});
