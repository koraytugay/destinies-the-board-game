// "Keşfettiklerimiz": search the page's cards (JSON in #cards), keep the chosen ones on this phone.
(() => {
  const cards = JSON.parse(document.getElementById('cards').textContent);
  const box = document.getElementById('kesfet');
  const key = 'kesfet:' + location.pathname.split('/').pop().replace('.html', '');
  const fold = s => s.toLocaleLowerCase('tr').normalize('NFD').replace(/[\u0300-\u036f]/g, '').replace(/ı/g, 'i').replace(/[’']/g, "'").trim();
  const el = (tag, props, ...kids) => { const e = Object.assign(document.createElement(tag), props); e.append(...kids); return e; };
  const title = c => c.who ? `${c.tr} · ${c.who}` : c.tr;
  const titleEn = c => c.whoEn ? `${c.en} · ${c.whoEn}` : c.en;
  let list = [];
  try { list = JSON.parse(localStorage.getItem(key)) || []; } catch {}
  // A card is saved by its title; a name that is now the second name of a card still finds it.
  list = [...new Set(list.map(n => cards.find(c => c.tr === n || c.who === n)?.tr).filter(Boolean))];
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
    return cards.filter(c => [c.tr, c.en, c.who, c.whoEn].filter(Boolean).map(fold).some(n => n.startsWith(q) || n.includes(' ' + q))).slice(0, 5);
  };
  const add = c => { list = [c.tr, ...list.filter(n => n !== c.tr)]; save(); input.value = ''; search(); draw(); };
  const search = () => {
    const m = matches();
    found.replaceChildren(...(!m ? [] : m.length ? m.map(c => el('button', { type: 'button', onclick: () => add(c) },
      el('b', { textContent: title(c) }), ' ', el('i', { lang: 'en', textContent: titleEn(c) }), list.includes(c.tr) ? ' ✓' : ''))
      : [el('p', { textContent: 'Bulunamadı. Adını oyundaki gibi yazmayı deneyin.' })]));
  };
  const draw = () => {
    shown.replaceChildren(...list.map(n => {
      const c = cards.find(x => x.tr === n);
      const text = el('div', {}, el('h3', {}, title(c), ' ', el('i', { lang: 'en', textContent: titleEn(c) })));
      if (c.at) text.append(el('p', { className: 'at', textContent: c.at }));
      text.append(el('p', { textContent: c.text }));
      if (c.wants) text.append(el('p', {}, el('b', { textContent: 'İstediği: ' }), c.wants));
      if (c.here) text.append(el('p', {}, el('b', { textContent: 'Yapabilecekleriniz: ' }), c.here));
      text.append(el('button', { type: 'button', className: 'plain', textContent: 'Kaldır', onclick: () => { list = list.filter(x => x !== n); save(); search(); draw(); } }));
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
