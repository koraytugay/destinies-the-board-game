// "Keşfettiklerimiz": search the page's cards (JSON in #cards), keep the chosen ones on this phone.
(() => {
  const cards = JSON.parse(document.getElementById('cards').textContent);
  const box = document.getElementById('kesfet');
  const key = 'kesfet:' + location.pathname.split('/').pop().replace('.html', '');
  const fold = s => s.toLocaleLowerCase('tr').normalize('NFD').replace(/[\u0300-\u036f]/g, '').replace(/ı/g, 'i').replace(/[’']/g, "'").trim();
  const el = (tag, props, ...kids) => { const e = Object.assign(document.createElement(tag), props); e.append(...kids); return e; };
  let list = [];
  try { list = JSON.parse(localStorage.getItem(key)) || []; } catch {}
  list = list.filter(n => cards.some(c => c.tr === n));
  const save = () => { try { localStorage.setItem(key, JSON.stringify(list)); } catch {} };

  const input = el('input', { type: 'search', autocomplete: 'off', placeholder: 'En az 3 harf yazın' });
  input.setAttribute('aria-label', 'Yer veya karakter ara');
  input.setAttribute('autocorrect', 'off');
  const found = el('div', { className: 'found' });
  found.setAttribute('aria-live', 'polite');
  const shown = el('div');
  const reset = el('button', { type: 'button', className: 'plain' });
  box.append(input, found, shown, reset);

  const matches = () => {
    const q = fold(input.value);
    if (q.length < 3) return null;
    // A hidden card's name is a spoiler in itself: only its full name finds it.
    return cards.filter(c => [c.tr, c.en].map(fold).some(n => c.hidden ? n === q : n.startsWith(q) || n.includes(' ' + q))).slice(0, 5);
  };
  const add = c => { list = [c.tr, ...list.filter(n => n !== c.tr)]; save(); input.value = ''; search(); draw(); };
  const search = () => {
    const m = matches();
    found.replaceChildren(...(!m ? [] : m.length ? m.map(c => el('button', { type: 'button', onclick: () => add(c) },
      el('b', { textContent: c.tr }), ' ', el('i', { lang: 'en', textContent: c.en }), list.includes(c.tr) ? ' ✓' : ''))
      : [el('p', { textContent: 'Bulunamadı. Adını oyundaki gibi yazmayı deneyin.' })]));
  };
  const draw = () => {
    shown.replaceChildren(...list.map(n => {
      const c = cards.find(x => x.tr === n);
      const text = el('div', {}, el('h3', {}, c.tr, ' ', el('i', { lang: 'en', textContent: c.en })));
      if (c.at) text.append(el('p', { className: 'at', textContent: c.at }));
      text.append(el('p', { textContent: c.text }), el('button', { type: 'button', className: 'plain', textContent: 'Kaldır', onclick: () => { list = list.filter(x => x !== n); save(); search(); draw(); } }));
      return el('div', { className: 'card' }, ...(c.mini ? [el('img', { src: `minis/${c.mini}.jpg`, width: 480, height: 480, alt: '' })] : []), text);
    }));
    reset.hidden = !list.length;
    reset.textContent = 'Yeni oyun';
  };
  // Two taps, so one slip does not clear the list.
  reset.onclick = () => {
    if (reset.textContent === 'Yeni oyun') { reset.textContent = 'Bütün liste silinsin mi? Silmek için yeniden dokunun'; return; }
    list = []; save(); draw();
  };
  input.oninput = search;
  input.onkeydown = e => { const m = matches(); if (e.key === 'Enter' && m && m.length === 1) add(m[0]); };
  draw();
})();
