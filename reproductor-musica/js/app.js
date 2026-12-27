/* Surco: interfaz y reproducción. */
{
  const $ = id => document.getElementById(id);
  const tube = new YouTubePlayer($('tube')), players = [$('audio'), $('audio-web'), tube], view = $('view'), dialog = $('dialog');
  /* Tres reproductores: archivos locales (con ecualizador), canciones de Audius y vídeos de YouTube. */
  let audio = players[0];
  const listen = (type, fn) => players.forEach(p => p.addEventListener(type, () => { if (p === audio) fn(); }));
  const ICONS = {
    play: 'M7 4v16l13-8z', pause: 'M6 4h4v16H6zM14 4h4v16h-4z', prev: 'M5 5h3v14H5zM20 5v14L9 12z', next: 'M16 5h3v14h-3zM4 5v14l11-7z',
    shuffle: 'M16 3l5 4-5 4V8h-2.5l-8 10H2v-2h2.5l8-10H16zM2 6h3.5l2.5 3-1.3 1.6L4.5 8H2zM11 14.5l1.3-1.6L14.5 16H16v-3l5 4-5 4v-3h-2.5z',
    repeat: 'M7 5h10a4 4 0 0 1 4 4v3h-2V9a2 2 0 0 0-2-2H7v3L2 6l5-4zM17 19H7a4 4 0 0 1-4-4v-3h2v3a2 2 0 0 0 2 2h10v-3l5 4-5 4z',
    heart: 'M12 21C5 15.5 2 12 2 8.2A5.2 5.2 0 0 1 12 6a5.2 5.2 0 0 1 10 2.2C22 12 19 15.5 12 21z',
    vol: 'M3 9v6h4l6 5V4L7 9zM16 8a5 5 0 0 1 0 8zM16 4.5V2.4a10 10 0 0 1 0 19.2v-2.1a8 8 0 0 0 0-15z',
    muted: 'M3 9v6h4l6 5V4L7 9zM16.4 8.2 19 10.8l2.6-2.6 1.4 1.4L20.4 12l2.6 2.6-1.4 1.4L19 13.4 16.4 16 15 14.6l2.6-2.6L15 9.6z',
    tune: 'M5 3h2v8H5zM5 17h2v4H5zM3 12h6v4H3zM11 3h2v2h-2zM11 11h2v10h-2zM9 6h6v4H9zM17 3h2v10h-2zM17 19h2v2h-2zM15 14h6v4h-6z',
    more: 'M12 4a2 2 0 1 1 0 4 2 2 0 0 1 0-4zM12 10a2 2 0 1 1 0 4 2 2 0 0 1 0-4zM12 16a2 2 0 1 1 0 4 2 2 0 0 1 0-4z',
    film: 'M3 5h18v14H3zM10 8.5v7l6-3.5z',
    down: 'M4 8l8 8 8-8-2-2-6 6-6-6z', up: 'M12 6l8 8-2 2-6-6-6 6-2-2z', close: 'M6 4l6 6 6-6 2 2-6 6 6 6-2 2-6-6-6 6-2-2 6-6-6-6z',
  };
  const svg = name => `<svg viewBox="0 0 24 24" aria-hidden="true"><path d="${ICONS[name]}"/></svg>`;
  const setIcon = (el, name) => { if (el.dataset.i !== name || !el.firstChild) { el.dataset.i = name; el.innerHTML = svg(name); } };
  document.querySelectorAll('[data-i]').forEach(el => setIcon(el, el.dataset.i));

  /* Crea elementos; el texto entra siempre como texto, nunca como HTML. */
  function h(tag, props = {}, ...kids) {
    const el = document.createElement(tag);
    for (const [k, v] of Object.entries(props)) {
      if (k.startsWith('on')) el.addEventListener(k.slice(2), v);
      else if (k === 'class') el.className = v;
      else if (k === 'icon') setIcon(el, v);
      else if (v === true) el.setAttribute(k, '');
      else if (v !== false && v != null) el.setAttribute(k, v);
    }
    el.append(...kids.flat().filter(x => x != null && x !== false));
    return el;
  }
  const iconBtn = (icon, label, onclick, more = {}) => h('button', { class: 'ic', icon, 'aria-label': label, title: label, onclick, ...more });

  const fmt = s => {
    s = Math.max(0, Math.floor(s || 0));
    const m = Math.floor(s / 60), ss = String(s % 60).padStart(2, '0');
    return m < 60 ? `${m}:${ss}` : `${Math.floor(m / 60)}:${String(m % 60).padStart(2, '0')}:${ss}`;
  };
  const plural = (n, one, many) => `${n.toLocaleString('es')} ${n === 1 ? one : many}`;
  const songs = n => plural(n, 'canción', 'canciones');
  const norm = s => s.normalize('NFD').replace(/[\u0300-\u036f]/g, '').toLowerCase();
  const cmp = new Intl.Collator('es', { numeric: true, sensitivity: 'base' }).compare;
  const isTube = t => !!t && t.id.startsWith('it:');
  const artistOf = t => t.artist || 'Artista desconocido';
  const albumOf = t => t.album || 'Sin álbum';
  const fill = (el, frac) => el.style.setProperty('--p', `${Math.min(100, Math.max(0, frac * 100))}%`);

  /* ---------- Estado ---------- */
  const tracks = new Map(); // biblioteca
  const web = new Map(); // canciones en línea vistas en esta sesión
  const get = id => tracks.get(id) || web.get(id);
  const remember = list => list.map(t => { if (!web.has(t.id)) web.set(t.id, t); return get(t.id); });
  let lists = [];
  const S = {
    q: [], orig: null, pos: -1, time: 0, repeat: 'no', volume: 1, rate: 1, sort: 'recent', demoOff: false, demoFav: [], web: [], youtube: '',
    eq: { on: false, gains: [0, 0, 0, 0, 0] },
  };
  try { Object.assign(S, JSON.parse(localStorage.getItem('surco') || '{}')); } catch { /* sin guardado previo */ }
  const save = () => {
    S.web = [...new Set(S.q)].filter(i => !tracks.has(i) && web.has(i)).map(i => web.get(i));
    try { localStorage.setItem('surco', JSON.stringify(S)); } catch { /* sin permiso para guardar */ }
  };
  const current = () => get(S.q[S.pos]);
  const saveTrack = t => {
    if (!tracks.has(t.id)) return;
    if (t.demo) { S.demoFav = [...tracks.values()].filter(x => x.demo && x.fav).map(x => x.id); save(); }
    else DB.put('tracks', t).catch(() => toast('No se ha podido guardar el cambio'));
  };
  const saveList = l => DB.put('lists', l).catch(() => toast('No se ha podido guardar la lista'));

  /* ---------- Avisos ---------- */
  let toastTimer;
  function toast(text, action, fn) {
    const box = $('toast'), [span, btn] = box.children;
    span.textContent = text;
    btn.hidden = !action;
    btn.textContent = action || '';
    btn.onclick = () => { box.hidden = true; fn(); };
    box.hidden = false;
    clearTimeout(toastTimer);
    toastTimer = setTimeout(() => { box.hidden = true; }, action ? 7000 : 3500);
  }

  /* ---------- Carátulas ---------- */
  const covers = new Map();
  const coverUrl = t => {
    if (t?.art) return t.art;
    if (!t?.cover) return null;
    if (!covers.has(t.id)) covers.set(t.id, URL.createObjectURL(t.cover));
    return covers.get(t.id);
  };
  const COLORS = ['#e02440', '#f2a900', '#1f6f8b', '#f26b3a', '#7a3b69', '#2b4c9b'];
  function dress(el, t, seed = t ? albumOf(t) + artistOf(t) : '') {
    const url = coverUrl(t);
    el.classList.toggle('art', !!url);
    el.style.backgroundImage = url ? `url("${url}")` : '';
    let n = 0;
    for (const c of seed) n = (n * 31 + c.charCodeAt(0)) >>> 0;
    el.style.setProperty('--c', COLORS[n % COLORS.length]);
    return el;
  }
  const thumb = (t, seed) => dress(h('span', { class: 'thumb' }), t, seed);

  /* ---------- Reproducción ---------- */
  let resume = false; // hay un vídeo esperando a que vuelvas a la app
  let autoplayed = false; // la canción actual ha empezado sola, no la has elegido
  let loadToken = 0, objectUrl = null, loadedId = null, counted = false, wantPlay = false;
  const demoCache = new Map();
  async function getFile(t) {
    if (!t.demo) return DB.file(t.id);
    if (!demoCache.has(t.id)) demoCache.set(t.id, Demo.render(t.id));
    return demoCache.get(t.id);
  }

  let skipped = 0;
  /* Sin vídeo que reproducir: en la cola se salta; si la has elegido tú, se ofrecen alternativas. */
  function missing(t, skip, why) {
    if (skip && S.q.length > 1 && skipped++ < 8) { toast(`«${t.title}» no está disponible: paso a la siguiente`); go(1, true); }
    else { skipped = 0; openMissing(t, why); }
  }
  async function load(play, at = 0, skip = false) {
    const t = current(), token = ++loadToken;
    wantPlay = play;
    autoplayed = skip;
    showTrack();
    if (!t) { audio.pause(); audio.removeAttribute('src'); audio.load(); loadedId = null; save(); return; }
    let file = null;
    if (isTube(t)) {
      audio.pause();
      loadedId = null;
      S.time = at;
      save();
      if (!play) return; // YouTube solo se carga cuando se va a reproducir
      $('artist').textContent = `${artistOf(t)}: buscando…`;
      try { file = await findVideo(t); } catch { if (token === loadToken) { showTrack(); toast('No se ha podido conectar. Comprueba tu conexión'); } return; }
      if (token !== loadToken) return;
      showTrack();
      if (!file) return missing(t, skip);
    } else if (t.online) file = t.src;
    else try { file = await getFile(t); } catch { /* se avisa abajo */ }
    if (token !== loadToken) return;
    if (!file) { audio.pause(); toast(`No se encuentra el archivo de «${t.title}»`); return; }
    const old = objectUrl;
    const next = players[isTube(t) ? 2 : t.online ? 1 : 0];
    if (next !== audio) { const prev = audio; audio = next; prev.pause(); prev.removeAttribute('src'); prev.load(); audio.muted = prev.muted; audio.volume = S.volume; }
    document.body.classList.toggle('tube', audio === tube);
    if (audio === tube && play && small.matches) document.body.classList.add('open');
    placeTube();
    objectUrl = t.online ? null : URL.createObjectURL(file);
    loadedId = t.id;
    counted = false;
    audio.src = objectUrl || file;
    if (old) URL.revokeObjectURL(old);
    audio.defaultPlaybackRate = audio.playbackRate = S.rate;
    if (at) audio.addEventListener('loadedmetadata', () => { if (token === loadToken) audio.currentTime = at; }, { once: true });
    S.time = at;
    save();
    if (wantPlay) start();
  }
  async function findVideo(t) {
    if (t.yt) return t.yt;
    const id = await Online.video(t, S.youtube);
    if (id) { t.yt = id; saveTrack(t); }
    return id;
  }
  function start() {
    if (audio === tube && document.hidden) { resume = true; return; }
    if (S.eq.on && audio === players[0]) wireEq();
    ctx?.resume();
    audio.play().catch(e => { if (e.name === 'NotAllowedError') toast('Pulsa reproducir para empezar'); });
  }
  function toggle() {
    if (!current()) {
      const all = visible.length ? visible : sorted([...tracks.values()]);
      if (all.length) playFrom(all.map(t => t.id), 0); else openAdd();
    } else if (loadedId !== current().id) { wantPlay = true; load(true, S.time); }
    else if (audio.paused) start();
    else audio.pause();
  }
  const mix = a => { for (let i = a.length - 1; i > 0; i--) { const j = Math.floor(Math.random() * (i + 1)); [a[i], a[j]] = [a[j], a[i]]; } return a; };
  function playFrom(ids, i) {
    if (S.orig) { S.orig = ids.slice(); const first = ids[i]; S.q = [first, ...mix(ids.filter((_, k) => k !== i))]; S.pos = 0; }
    else { S.q = ids.slice(); S.pos = i; }
    load(true);
    if (V.tab === 'cola') render(true);
  }
  function shuffleAll(ids) {
    S.orig = ids.slice();
    S.q = mix(ids.slice());
    S.pos = 0;
    load(true);
    showModes();
  }
  function go(step, auto) {
    if (!S.q.length) return;
    const playing = auto || !audio.paused;
    if (step < 0 && audio.currentTime > 3) { audio.currentTime = 0; return; }
    let p = S.pos + step;
    if (p >= S.q.length) {
      if (S.repeat === 'no' && auto) { S.pos = 0; load(false); return; }
      p = 0;
    }
    if (p < 0) p = S.repeat === 'todo' ? S.q.length - 1 : 0;
    S.pos = p;
    load(playing, 0, step > 0);
  }
  function toggleShuffle() {
    const id = S.q[S.pos];
    if (S.orig) { S.q = S.orig; S.orig = null; S.pos = S.q.indexOf(id); }
    else { S.orig = S.q.slice(); S.q = mix(S.q.filter((_, i) => i !== S.pos)); if (id) S.q.unshift(id); S.pos = id ? 0 : -1; }
    save(); showModes();
    if (V.tab === 'cola') render(true);
  }
  function enqueue(ids, next) {
    const at = next ? S.pos + 1 : S.q.length;
    S.q.splice(at, 0, ...ids);
    if (S.orig) S.orig.push(...ids);
    if (S.pos < 0) { S.pos = 0; load(false); }
    save();
    toast(next ? 'Sonará a continuación' : 'Añadida a la cola');
    if (V.tab === 'cola') render(true);
  }

  listen('ended', () => {
    if (sleep === 'song') { setSleep(null); audio.currentTime = 0; return; }
    if (S.repeat === 'una') { audio.currentTime = 0; counted = false; start(); } else go(1, true);
  });
  tube.addEventListener('blocked', () => { if (audio === tube) toast('Toca el vídeo para empezar'); });
  listen('error', () => {
    const t = current();
    if (audio === tube && t) {
      if (tube.code === 'red') return toast('No se ha podido conectar con YouTube');
      t.yt = null;
      loadedId = null;
      return missing(t, skipped > 0 || autoplayed, 'YouTube no permite reproducir este vídeo fuera de su web.');
    }
    if (audio.getAttribute('src') && t) toast(t.online ? `No se puede reproducir «${t.title}». Comprueba la conexión` : `Tu navegador no puede reproducir «${t.title}»`);
  });
  for (const e of ['play', 'pause', 'emptied']) listen(e, showPlaying);
  tube.addEventListener('play', () => { skipped = 0; });
  let lastSave = 0;
  listen('timeupdate', () => {
    const t = current();
    if (!t || loadedId !== t.id) return;
    S.time = audio.currentTime;
    if (Math.abs(S.time - lastSave) > 5) { lastSave = S.time; save(); }
    if (!counted && S.time > 20) { counted = true; t.plays = (t.plays || 0) + 1; if (!t.demo) saveTrack(t); }
    if (typeof sleep === 'number' && Date.now() >= sleep) { audio.pause(); setSleep(null); toast('Temporizador: música en pausa'); }
    showTime();
  });
  listen('loadedmetadata', () => {
    const t = current();
    if (t && loadedId === t.id && isFinite(audio.duration) && Math.abs(audio.duration - (t.dur || 0)) > 1) { t.dur = audio.duration; if (t.online) saveTrack(t); }
    showTime(); position();
  });
  /* YouTube no permite sonar en segundo plano: se pausa al salir y sigue al volver. */
  document.addEventListener('visibilitychange', () => {
    if (document.hidden) { resume = audio === tube && !tube.paused; if (resume) tube.pause(); }
    else if (resume) { resume = false; if (audio === tube) start(); }
  });
  /* El vídeo es un elemento fijo que se coloca sobre el tocadiscos, o flota si el panel está cerrado:
     moverlo de sitio en la página reiniciaría la reproducción. */
  const small = matchMedia('(max-width:639px)');
  function placeTube() {
    if (audio !== tube) return;
    const box = $('tube'), floating = small.matches && !document.body.classList.contains('open');
    box.classList.toggle('floating', floating);
    if (floating) { box.style.cssText = ''; return; }
    const r = $('deck').getBoundingClientRect(), hgt = Math.max(200, Math.min(r.height, r.width * 9 / 16));
    box.style.cssText = `left:${r.left}px;top:${r.top + Math.max(0, (r.height - hgt) / 2)}px;width:${r.width}px;height:${hgt}px`;
  }
  new ResizeObserver(placeTube).observe($('deck'));
  addEventListener('resize', placeTube);
  $('now').addEventListener('scroll', placeTube);
  $('now').addEventListener('transitionend', placeTube);
  listen('seeked', position);
  listen('ratechange', position);
  addEventListener('pagehide', save);

  /* ---------- Ecualizador ----------
     Web Audio solo se conecta al activarlo: en iPhone puede cortar el audio con la pantalla apagada. */
  const BANDS = [60, 230, 910, 3600, 14000];
  const PRESETS = { Plano: [0, 0, 0, 0, 0], Graves: [6, 4, 0, 0, 0], Agudos: [0, 0, 0, 3, 6], Voz: [-3, 0, 4, 3, 0], Fiesta: [5, 2, -1, 2, 5] };
  let ctx = null, pre, filters = [];
  function wireEq() {
    if (!ctx) {
      const AC = window.AudioContext || window.webkitAudioContext;
      if (!AC) return;
      ctx = new AC();
      pre = ctx.createGain();
      filters = BANDS.map((f, i) => {
        const n = ctx.createBiquadFilter();
        n.type = i === 0 ? 'lowshelf' : i === 4 ? 'highshelf' : 'peaking';
        n.frequency.value = f;
        return n;
      });
      [ctx.createMediaElementSource(players[0]), pre, ...filters, ctx.destination].reduce((a, b) => (a.connect(b), b));
    }
    const g = S.eq.on ? S.eq.gains : BANDS.map(() => 0);
    filters.forEach((n, i) => { n.gain.value = g[i]; });
    pre.gain.value = 10 ** (-Math.max(0, ...g) / 20); // margen para no saturar
    ctx.resume();
  }

  let sleep = null;
  const setSleep = v => { sleep = v; };
  setInterval(() => { // por si el audio está parado o el navegador espacia timeupdate
    if (typeof sleep === 'number' && Date.now() >= sleep) { audio.pause(); setSleep(null); }
  }, 5000);

  /* ---------- Panel ---------- */
  function showTrack() {
    const t = current();
    $('title').textContent = $('minititle').textContent = t ? t.title : 'Surco';
    $('artist').textContent = t ? [artistOf(t), t.album].filter(Boolean).join(', ') : 'Elige una canción para empezar';
    $('miniartist').textContent = t ? artistOf(t) : 'Elige una canción';
    dress($('label'), t);
    $('miniart').className = 'thumb';
    dress($('miniart'), t);
    showTime(); showMarks(); tellNative();
    if ('mediaSession' in navigator && window.MediaMetadata) {
      navigator.mediaSession.metadata = t ? new MediaMetadata({
        title: t.title, artist: artistOf(t), album: t.album || '',
        artwork: coverUrl(t) ? [{ src: coverUrl(t) }] : [],
      }) : null;
    }
  }
  let seeking = false;
  function showTime() {
    const t = current(), ready = t && loadedId === t.id;
    const d = (ready && isFinite(audio.duration) && audio.duration) || t?.dur || 0, now = ready ? audio.currentTime : S.time;
    if (!seeking) {
      $('seek').value = d ? now / d * 1000 : 0;
      fill($('seek'), d ? now / d : 0);
      $('pos').textContent = fmt(t ? now : 0);
    }
    $('seek').setAttribute('aria-valuetext', `${fmt(now)} de ${fmt(d)}`);
    $('dur').textContent = fmt(d);
    $('miniprogress').style.transform = `scaleX(${d ? Math.min(1, now / d) : 0})`;
    $('arm').style.setProperty('--arm', t && d ? `${4 + 18 * now / d}deg` : '-14deg');
  }
  function showPlaying() {
    const on = !audio.paused;
    document.body.classList.toggle('playing', on);
    document.querySelectorAll('.toggle').forEach(b => { setIcon(b, on ? 'pause' : 'play'); b.setAttribute('aria-label', on ? 'Pausar' : 'Reproducir'); });
    tellNative();
    if ('mediaSession' in navigator) navigator.mediaSession.playbackState = on ? 'playing' : 'paused';
  }
  function showModes() {
    $('shuffle').setAttribute('aria-pressed', !!S.orig);
    const r = $('repeat');
    r.classList.toggle('on', S.repeat !== 'no');
    r.setAttribute('aria-label', { no: 'Repetir: no', todo: 'Repetir: toda la cola', una: 'Repetir: esta canción' }[S.repeat]);
    r.innerHTML = svg('repeat');
    if (S.repeat === 'una') r.firstChild.insertAdjacentHTML('beforeend', '<text x="12" y="15.5" font-size="9" font-weight="700" text-anchor="middle">1</text>');
    audio.volume = S.volume;
    $('volume').value = S.volume * 100;
    fill($('volume'), S.volume);
    $('mute').setAttribute('aria-pressed', audio.muted);
    setIcon($('mute'), audio.muted ? 'muted' : 'vol');
  }
  function showMarks() {
    const t = current();
    $('fav').setAttribute('aria-pressed', !!t?.fav);
    view.querySelectorAll('.row[data-id]').forEach(r => {
      const x = get(r.dataset.id);
      const on = r.dataset.pos ? +r.dataset.pos === S.pos : r.dataset.id === t?.id;
      r.classList.toggle('current', on);
      if (on) r.setAttribute('aria-current', 'true'); else r.removeAttribute('aria-current');
      r.querySelector('.like')?.setAttribute('aria-pressed', !!x?.fav);
    });
  }
  function position() {
    try { navigator.mediaSession?.setPositionState?.({ duration: audio.duration, playbackRate: audio.playbackRate, position: Math.min(audio.currentTime, audio.duration) }); } catch { /* duración aún desconocida */ }
  }
  /* Una canción en línea entra en la biblioteca al marcarla o meterla en una lista. */
  function keep(t) {
    if (tracks.has(t.id)) return false;
    t.added = Date.now();
    tracks.set(t.id, t);
    DB.addTrack(t);
    return true;
  }
  function like(t) {
    if (!t) return;
    t.fav = !t.fav;
    if (t.fav && keep(t)) toast('Guardada en tu biblioteca');
    saveTrack(t);
    if (V.tab === 'favoritas') render(true); else showMarks();
  }
  function seekTo(s) {
    if (!audio.duration) return;
    audio.currentTime = Math.min(Math.max(0, s), Math.max(0, audio.duration - 0.2));
  }
  function setVolume(v) { S.volume = Math.min(1, Math.max(0, v)); audio.muted = false; save(); showModes(); }
  function mute() { audio.muted = !audio.muted; showModes(); }
  function cycleRepeat() { S.repeat = { no: 'todo', todo: 'una', una: 'no' }[S.repeat]; save(); showModes(); }

  document.querySelectorAll('.toggle').forEach(b => b.addEventListener('click', toggle));
  $('prev').onclick = () => go(-1);
  $('next').onclick = $('mininext').onclick = () => go(1);
  $('shuffle').onclick = toggleShuffle;
  $('repeat').onclick = cycleRepeat;
  $('fav').onclick = () => like(current());
  $('mute').onclick = mute;
  $('video').onclick = () => {
    if (audio === tube && loadedId) $('tube').requestFullscreen?.().catch(() => {});
    else if (current()) openVideo(current());
  };
  $('volume').oninput = e => setVolume(e.target.value / 100);
  $('seek').oninput = e => {
    seeking = true;
    fill(e.target, e.target.value / 1000);
    $('pos').textContent = fmt(e.target.value / 1000 * (audio.duration || current()?.dur || 0));
  };
  $('seek').onchange = e => {
    seeking = false;
    const t = current(), f = e.target.value / 1000;
    if (t && loadedId !== t.id) load(false, f * t.dur); else seekTo(f * audio.duration);
  };
  const sheet = on => { document.body.classList.toggle('open', on); placeTube(); (on ? $('collapse') : $('expand')).focus(); };
  $('expand').onclick = () => sheet(true);
  $('collapse').onclick = () => sheet(false);

  if ('mediaSession' in navigator) {
    const on = (a, f) => { try { navigator.mediaSession.setActionHandler(a, f); } catch { /* acción no admitida */ } };
    on('play', () => { if (audio.paused) toggle(); });
    on('pause', () => audio.pause());
    on('previoustrack', () => go(-1));
    on('nexttrack', () => go(1));
    on('seekto', d => seekTo(d.seekTime));
  }

  /* ---------- Biblioteca ---------- */
  const TABS = [['descubrir', 'Descubrir'], ['canciones', 'Canciones'], ['albumes', 'Álbumes'], ['artistas', 'Artistas'], ['favoritas', 'Favoritas'], ['listas', 'Listas'], ['cola', 'Cola']];
  const V = { tab: 'descubrir', sub: null, search: '' };
  let visible = [];
  const SORTS = { recent: 'Añadidas hace poco', title: 'Título', artist: 'Artista', plays: 'Más escuchadas' };
  const byAlbum = (a, b) => cmp(albumOf(a), albumOf(b)) || a.n - b.n || cmp(a.title, b.title);
  function sorted(list) {
    const f = {
      recent: (a, b) => b.added - a.added || a.n - b.n || cmp(a.title, b.title),
      title: (a, b) => cmp(a.title, b.title),
      artist: (a, b) => cmp(artistOf(a), artistOf(b)) || byAlbum(a, b),
      plays: (a, b) => (b.plays || 0) - (a.plays || 0) || cmp(a.title, b.title),
    }[S.sort];
    return list.sort(f);
  }
  const matches = t => {
    const hay = norm(`${t.title} ${t.artist} ${t.album}`);
    return norm(V.search).split(/\s+/).every(w => hay.includes(w));
  };

  function row(t, i, o, list) {
    return h('div', { class: 'row', 'data-id': t.id, 'data-pos': o.queue ? String(i) : null },
      h('button', { class: 'main', onclick: () => o.queue ? (S.pos = i, load(true)) : playFrom(list.map(x => x.id), i) },
        thumb(t), h('span', {}, h('b', {}, t.title), h('small', {}, [artistOf(t), t.album].filter(Boolean).join(', '))), h('time', {}, t.dur ? fmt(t.dur) : '')),
      o.move && iconBtn('up', `Subir ${t.title}`, () => o.move(i), { disabled: i === 0 }),
      o.remove && iconBtn('close', `Quitar ${t.title}`, () => o.remove(i)),
      !o.move && iconBtn('heart', `Favorita: ${t.title}`, () => like(t), { class: 'ic like', 'aria-pressed': String(!!t.fav) }),
      !o.queue && iconBtn('more', `Más opciones de ${t.title}`, () => openTrack(t)));
  }
  /* Las listas largas se dibujan por tramos al bajar. */
  let more = null;
  function rows(list, o = {}, shown = 100) {
    visible = list;
    const box = h('div');
    let n = 0;
    const draw = to => { const end = Math.min(to, list.length), part = []; for (; n < end; n++) part.push(row(list[n], n, o, list)); box.append(...part); };
    draw(shown);
    more = () => { if (n < list.length) { draw(n + 100); showMarks(); } };
    more.count = () => n;
    return box;
  }
  view.addEventListener('scroll', () => { if (view.scrollTop + view.clientHeight > view.scrollHeight - 600) more?.(); });

  const empty = (title, text, btn, fn) => h('div', { class: 'empty' }, h('b', {}, title), h('p', {}, text), btn && h('button', { class: 'solid', onclick: fn }, btn));
  const playBtns = list => list.length ? [
    h('button', { class: 'solid', onclick: () => playFrom(list.map(t => t.id), 0) }, 'Reproducir'),
    h('button', { class: 'ghost', onclick: () => shuffleAll(list.map(t => t.id)) }, 'Aleatorio')] : [];
  const total = list => `${songs(list.length)}, ${fmt(list.reduce((s, t) => s + (t.dur || 0), 0))}`;
  const heading = (title, small, ...btns) => h('div', { class: 'bar' }, h('h2', {}, title, small && h('small', {}, small)), ...btns);
  const back = () => h('button', { class: 'ghost', onclick: () => { V.sub = null; render(); } }, 'Volver');

  function groups(keyOf) {
    const m = new Map();
    for (const t of tracks.values()) { const k = keyOf(t); if (!m.has(k)) m.set(k, []); m.get(k).push(t); }
    return [...m].sort((a, b) => cmp(a[0], b[0]));
  }
  const albumKey = t => t.album || '';
  function grid(items) {
    return h('div', { class: 'grid' }, items.map(([title, small, t, sub]) =>
      h('button', { onclick: () => { V.sub = sub; render(); } }, thumb(t, t ? undefined : title), h('b', {}, title), h('small', {}, small))));
  }

  /* ---------- En línea ---------- */
  /* Un apartado que se llena cuando llega la respuesta, con aviso y reintento si falla. */
  function section(title, note, fetcher, draw, wait = 0) {
    const body = h('div', {}, h('p', { class: 'loading' }, 'Buscando…')), box = h('section', {}, h('h2', {}, title, note && h('small', {}, note)), body);
    const run = async () => {
      try {
        const list = await fetcher();
        if (!box.isConnected) return;
        body.replaceChildren(list.length ? draw(remember(list)) : h('p', { class: 'loading' }, 'No hay resultados.'));
        showMarks();
      } catch {
        body.replaceChildren(h('div', { class: 'note' }, 'No se ha podido conectar.', h('button', { onclick: () => { body.replaceChildren(h('p', { class: 'loading' }, 'Buscando…')); run(); } }, 'Reintentar')));
      }
    };
    setTimeout(() => { if (box.isConnected) run(); }, wait);
    return box;
  }
  const shelf = list => h('div', { class: 'shelf' }, list.map((t, i) => h('button', { class: t.video ? 'wide' : '', onclick: () => playFrom(list.map(x => x.id), i) },
    thumb(t), h('b', {}, t.title), h('small', {}, artistOf(t)))));
  const plainRows = list => h('div', {}, list.slice(0, 12).map((t, i, l) => row(t, i, {}, l)));
  const TUBE_NOTE = 'Con el vídeo de YouTube: puede tener anuncios y se pausa al apagar la pantalla';
  const FREE_NOTE = 'Completa, sin anuncios y con la pantalla apagada. Publicada por sus artistas en Audius';
  const GENRES = [['Latina', 'Latin'], ['Pop', 'Pop'], ['Rock', 'Rock'], ['Hip-hop y rap', 'Hip-Hop/Rap'], ['Electrónica', 'Electronic']];
  /* Artistas que más escuchas, para las sugerencias. */
  function favArtists() {
    const n = new Map();
    for (const t of tracks.values()) if (!t.demo && t.artist) n.set(t.artist, (n.get(t.artist) || 0) + 1 + (t.plays || 0) * 2 + (t.fav ? 5 : 0));
    return [...n].sort((a, b) => b[1] - a[1]).slice(0, 2).map(x => x[0]);
  }
  const place = (() => { try { return new Intl.DisplayNames('es', { type: 'region' }).of(Online.country.toUpperCase()); } catch { return 'tu país'; } })();

  const searchLink = t => `https://www.youtube.com/results?${new URLSearchParams({ search_query: `${t.artist} ${t.title}`.trim() })}`;
  async function openVideo(t) {
    audio.pause();
    toast('Buscando el videoclip…');
    let id;
    try { id = await findVideo(t); } catch { return toast('No se ha podido conectar. Comprueba tu conexión'); }
    $('toast').hidden = true;
    if (!id) return openMissing(t);
    open(t.title, h('p', {}, artistOf(t)),
      h('div', { class: 'video' }, h('iframe', { title: 'Videoclip en YouTube', src: `https://www.youtube-nocookie.com/embed/${id}?autoplay=1&playsinline=1&rel=0`, allow: 'autoplay; encrypted-media; picture-in-picture; fullscreen', allowfullscreen: true, referrerpolicy: 'strict-origin-when-cross-origin' })),
      h('div', { class: 'actions' }, h('button', { class: 'ghost', onclick: () => openMissing(t, 'Pega el enlace del vídeo correcto.') }, 'No es este vídeo'), h('button', { class: 'solid', onclick: close }, 'Cerrar')));
    dialog.classList.add('big');
  }
  /* Vincula a mano una canción con su vídeo; se recuerda para la próxima vez. */
  function openMissing(t, why = 'No sé qué vídeo de YouTube corresponde a esta canción.') {
    const input = h('input', { type: 'text', id: 'f-link', inputmode: 'url', placeholder: 'https://youtu.be/…', autocomplete: 'off', required: true });
    open(t.title, h('p', {}, why),
      h('a', { class: 'item', href: searchLink(t), target: '_blank', rel: 'noopener' }, 'Buscarla en YouTube'),
      h('form', { onsubmit: e => {
        e.preventDefault();
        const id = Online.videoId(input.value);
        if (!id) return toast('Ese enlace no es de un vídeo de YouTube');
        t.yt = id; saveTrack(t); save(); close();
        if (!isTube(t)) return openVideo(t);
        if (current()?.id === t.id) load(true); else playFrom([t.id], 0);
      } }, h('label', {}, 'Pega aquí el enlace del vídeo', input),
      h('div', { class: 'actions' }, h('button', { class: 'ghost', type: 'button', onclick: () => askKey(t) }, 'Encontrar más canciones'), h('button', { class: 'ghost', type: 'button', onclick: close }, 'Cancelar'), h('button', { class: 'solid' }, 'Reproducir'))));
  }
  function askKey(t) {
    form('Encontrar más canciones', [['youtube', 'Clave de la API de YouTube', S.youtube]], key => {
      S.youtube = key; save();
      if (isTube(t)) { if (current()?.id === t.id) load(true); else playFrom([t.id], 0); } else openVideo(t);
    });
    dialog.querySelector('h2').after(h('p', {}, 'Es opcional. Con una clave gratuita, la app busca directamente en YouTube y encuentra casi cualquier canción. Créala en Google Cloud activando «YouTube Data API v3». Se guarda solo en este dispositivo.'),
      h('p', {}, h('a', { href: 'https://console.cloud.google.com/apis/library/youtube.googleapis.com', target: '_blank', rel: 'noopener' }, 'Abrir Google Cloud')));
  }

  const VIEWS = {
    descubrir() {
      return [section('Música libre', FREE_NOTE, () => Online.trending(), shelf),
        ...favArtists().map(a => section(`Porque escuchas a ${a}`, TUBE_NOTE, () => Online.songs(a), shelf)),
        section(`Éxitos en ${place}`, TUBE_NOTE, Online.topSongs, shelf),
        section('Videoclips del momento', TUBE_NOTE, Online.topVideos, shelf),
        ...GENRES.map(([name, genre]) => section(`${name} libre`, 'Sin anuncios y con la pantalla apagada', () => Online.trending(genre), shelf))];
    },
    canciones(shown) {
      if (!tracks.size) return [empty('Tu biblioteca está vacía', 'Añade archivos MP3, M4A, FLAC, OGG u otros. Se quedan en este dispositivo.', 'Añadir música', openAdd)];
      const list = sorted([...tracks.values()]);
      const sel = h('select', { id: 'sort', 'aria-label': 'Ordenar por', onchange: e => { S.sort = e.target.value; save(); render(); } },
        Object.entries(SORTS).map(([k, v]) => h('option', { value: k, selected: k === S.sort }, v)));
      return [heading('Canciones', total(list), sel, h('button', { class: 'ghost', onclick: () => shuffleAll(visible.map(t => t.id)) }, 'Aleatorio')),
        list.some(t => t.demo) && h('div', { class: 'note' }, 'Las tres del álbum «Canciones de ejemplo» las genera la propia app.', h('button', { onclick: removeDemos }, 'Quitarlas')),
        rows(list, {}, shown)];
    },
    albumes(shown) {
      if (V.sub != null) {
        const list = [...tracks.values()].filter(t => albumKey(t) === V.sub).sort(byAlbum);
        if (!list.length) { V.sub = null; return VIEWS.albumes(); }
        return [heading(V.sub || 'Sin álbum', total(list), playBtns(list)[0], back()), rows(list, {}, shown)];
      }
      return [grid(groups(albumKey).map(([k, l]) => {
        const who = new Set(l.map(artistOf));
        return [k || 'Sin álbum', who.size > 1 ? 'Varios artistas' : [...who][0], l.find(t => t.cover) || l[0], k];
      }))];
    },
    artistas(shown) {
      if (V.sub != null) {
        const list = [...tracks.values()].filter(t => artistOf(t) === V.sub).sort(byAlbum);
        if (!list.length) { V.sub = null; return VIEWS.artistas(); }
        return [heading(V.sub, total(list), playBtns(list)[0], back()), rows(list, {}, shown)];
      }
      return [grid(groups(artistOf).map(([k, l]) => [k, songs(l.length), l.find(t => t.cover) || l[0], k]))];
    },
    favoritas(shown) {
      const list = sorted([...tracks.values()].filter(t => t.fav));
      if (!list.length) return [empty('Aún no tienes favoritas', 'Pulsa el corazón de una canción y aparecerá aquí.')];
      return [heading('Favoritas', total(list), ...playBtns(list)), rows(list, {}, shown)];
    },
    listas(shown) {
      const l = V.sub != null && lists.find(x => x.id === V.sub);
      if (!l) {
        V.sub = null;
        if (!lists.length) return [empty('Aún no tienes listas', 'Crea una y añade canciones desde su menú de opciones.', 'Nueva lista', () => askList())];
        return [heading('Listas', null, h('button', { class: 'solid', onclick: () => askList() }, 'Nueva lista')),
          grid(lists.map(x => { const ts = x.ids.map(i => tracks.get(i)).filter(Boolean); return [x.name, songs(ts.length), ts.find(t => t.cover) || ts[0], x.id]; }))];
      }
      l.ids = l.ids.filter(i => tracks.has(i));
      const list = l.ids.map(i => tracks.get(i));
      const redo = () => { saveList(l); render(true); };
      return [heading(l.name, total(list), ...playBtns(list),
        h('button', { class: 'ghost', onclick: () => askList(null, l) }, 'Renombrar'),
        h('button', { class: 'ghost', onclick: () => {
          lists = lists.filter(x => x !== l); DB.removeList(l.id); V.sub = null; render();
          toast('Lista borrada', 'Deshacer', () => { lists.push(l); saveList(l); render(); });
        } }, 'Borrar'), back()),
      list.length ? rows(list, {
        move: i => { l.ids.splice(i - 1, 0, l.ids.splice(i, 1)[0]); redo(); },
        remove: i => { l.ids.splice(i, 1); redo(); },
      }, shown) : empty('Lista vacía', 'Abre las opciones de una canción y elige «Añadir a una lista».')];
    },
    cola(shown) {
      const list = S.q.map(get);
      if (!list.length) return [empty('La cola está vacía', 'Reproduce algo o añade canciones desde sus opciones.')];
      return [heading('Cola', total(list), h('button', { class: 'ghost', onclick: () => {
        const id = S.q[S.pos]; S.q = id ? [id] : []; S.pos = id ? 0 : -1; if (S.orig) S.orig = S.q.slice(); save(); render();
      } }, 'Vaciar')),
      rows(list, {
        queue: true,
        move: i => { S.q.splice(i - 1, 0, S.q.splice(i, 1)[0]); if (S.pos === i) S.pos--; else if (S.pos === i - 1) S.pos++; save(); render(true); },
        remove: i => {
          const [id] = S.q.splice(i, 1), was = i === S.pos;
          if (S.orig) { const k = S.orig.indexOf(id); if (k >= 0) S.orig.splice(k, 1); }
          if (i < S.pos) S.pos--;
          if (S.pos >= S.q.length) S.pos = S.q.length - 1;
          if (was) load(!audio.paused); else save();
          render(true);
        },
      }, shown)];
    },
  };

  function render(keep) {
    const top = view.scrollTop, shown = keep && more ? Math.max(100, more.count()) : 100;
    more = null; visible = [];
    $('tabs').replaceChildren(...TABS.map(([k, name]) => h('button', {
      'aria-current': !V.search && k === V.tab && 'page',
      onclick: () => { V.sub = null; V.search = $('search').value = ''; V.tab = k; history.pushState(null, '', `#${k}`); render(); },
    }, name)));
    let out;
    if (V.search.trim()) {
      const list = sorted([...tracks.values()].filter(matches));
      const q = V.search.trim();
      out = [list.length > 0 && heading('En tu biblioteca', total(list)), list.length > 0 && rows(list, {}, shown),
        section('Canciones', TUBE_NOTE, () => Online.songs(q), plainRows, 600),
        section('Música libre', FREE_NOTE, () => Online.full(q), plainRows, 600),
        section('Videoclips', TUBE_NOTE, () => Online.videos(q), shelf, 600)];
    } else out = VIEWS[V.tab](shown);
    view.replaceChildren(...out.filter(Boolean));
    view.scrollTop = keep ? top : 0;
    showMarks();
  }
  const route = () => { const k = location.hash.slice(1); if (TABS.some(t => t[0] === k)) { if (k !== V.tab) V.sub = null; V.tab = k; } render(); };
  addEventListener('hashchange', route);
  $('search').oninput = e => { V.search = e.target.value; render(); };

  /* ---------- Diálogos ---------- */
  function open(title, ...kids) {
    dialog.classList.remove('big');
    dialog.replaceChildren(h('h2', {}, title), ...kids.flat().filter(Boolean));
    if (!dialog.open) dialog.showModal();
  }
  const close = () => dialog.close();
  dialog.addEventListener('close', () => { if (dialog.open) return; dialog.replaceChildren(); dialog.classList.remove('big'); });
  dialog.addEventListener('click', e => { if (e.target === dialog) close(); });
  const item = (text, fn) => h('button', { class: 'item', onclick: () => { close(); fn(); } }, text);
  const actions = (...b) => h('div', { class: 'actions' }, h('button', { class: 'ghost', type: 'button', onclick: close }, 'Cancelar'), ...b);

  function openAdd() {
    open('Añadir música',
      h('p', {}, 'La app guarda una copia en este navegador. Nada se sube a internet.'),
      item('Elegir archivos', () => $('files').click()),
      !matchMedia('(pointer:coarse)').matches && item('Elegir una carpeta', () => $('folder').click()),
      h('p', {}, 'En un ordenador también puedes arrastrar archivos o carpetas a la ventana.'),
      actions());
  }
  function openTrack(t) {
    const own = tracks.has(t.id);
    open(t.title,
      !isTube(t) && item('Ver el videoclip', () => openVideo(t)),
      item(t.yt ? 'Cambiar el vídeo' : 'Elegir el vídeo', () => openMissing(t, 'Pega el enlace del vídeo que quieras usar para esta canción.')),
      item('Reproducir a continuación', () => enqueue([t.id], true)),
      item('Añadir a la cola', () => enqueue([t.id])),
      item('Añadir a una lista', () => pickList(t)),
      own && item('Ver el álbum', () => jump('albumes', albumKey(t))),
      own && item('Ver el artista', () => jump('artistas', artistOf(t))),
      !own && item('Guardar en mi biblioteca', () => { keep(t); toast('Guardada en tu biblioteca'); }),
      t.link && h('a', { class: 'item', href: t.link, target: '_blank', rel: 'noopener' }, isTube(t) ? 'Abrir en Apple Music' : 'Abrir en Audius'),
      own && !t.demo && item('Editar datos', () => editTrack(t)),
      own && item(t.demo ? 'Quitar canciones de ejemplo' : 'Borrar de la biblioteca', () => t.demo ? removeDemos() : removeTrack(t)),
      actions());
  }
  function jump(tab, sub) {
    V.search = $('search').value = '';
    V.tab = tab; V.sub = sub;
    history.replaceState(null, '', `#${tab}`);
    render();
  }
  function pickList(t) {
    if (!lists.length) return askList(t);
    open('Añadir a una lista', lists.map(l => item(l.name, () => {
      if (l.ids.includes(t.id)) return toast(`Ya estaba en «${l.name}»`);
      keep(t); l.ids.push(t.id); saveList(l); toast(`Añadida a «${l.name}»`);
    })), actions(h('button', { class: 'solid', onclick: () => askList(t) }, 'Nueva lista')));
  }
  function form(title, fields, done) {
    const inputs = fields.map(([id, label, value, required]) => [h('input', { type: 'text', id: `f-${id}`, value, required, autocomplete: 'off' }), label]);
    open(title, h('form', { onsubmit: e => { e.preventDefault(); close(); done(...inputs.map(([i]) => i.value.trim())); } },
      inputs.map(([i, label]) => h('label', {}, label, i)), actions(h('button', { class: 'solid' }, 'Guardar'))));
    inputs[0][0].select();
  }
  function askList(t, l) {
    form(l ? 'Renombrar lista' : 'Nueva lista', [['list', 'Nombre', l?.name || '', true]], name => {
      if (!name) return;
      if (t) keep(t);
      if (l) l.name = name;
      else { l = { id: `l${Date.now()}`, name, ids: t ? [t.id] : [] }; lists.push(l); toast(t ? `Añadida a «${name}»` : 'Lista creada'); }
      saveList(l);
      if (V.tab === 'listas') render(true);
    });
  }
  function editTrack(t) {
    form('Editar datos', [['title', 'Título', t.title, true], ['artist', 'Artista', t.artist], ['album', 'Álbum', t.album]], (title, artist, album) => {
      Object.assign(t, { title: title || t.title, artist, album });
      saveTrack(t); render(true); if (t === current()) showTrack();
    });
  }
  function dropFromQueue(ids) {
    const cur = S.q[S.pos], gone = ids.has(cur), before = S.q.slice(0, Math.max(0, S.pos)).filter(i => !ids.has(i)).length;
    S.q = S.q.filter(i => !ids.has(i));
    if (S.orig) S.orig = S.orig.filter(i => !ids.has(i));
    S.pos = S.q.length ? Math.min(before, S.q.length - 1) : -1;
    if (gone) load(false); else save();
  }
  async function removeTrack(t) {
    const file = await DB.file(t.id).catch(() => null), inLists = lists.filter(l => l.ids.includes(t.id)).map(l => [l, l.ids.indexOf(t.id)]);
    tracks.delete(t.id);
    web.delete(t.id);
    inLists.forEach(([l]) => { l.ids = l.ids.filter(i => i !== t.id); saveList(l); });
    dropFromQueue(new Set([t.id]));
    render(true);
    DB.removeTrack(t.id).catch(() => {});
    toast(`«${t.title}» borrada`, 'Deshacer', async () => {
      tracks.set(t.id, t);
      await DB.addTrack(t, file);
      inLists.forEach(([l, i]) => { l.ids.splice(i, 0, t.id); saveList(l); });
      render(true);
    });
  }
  function removeDemos() {
    const demos = [...tracks.values()].filter(t => t.demo);
    demos.forEach(t => tracks.delete(t.id));
    S.demoOff = true;
    lists.forEach(l => { const n = l.ids.length; l.ids = l.ids.filter(i => tracks.has(i)); if (l.ids.length !== n) saveList(l); });
    dropFromQueue(new Set(demos.map(t => t.id)));
    render();
    toast('Ejemplos quitados', 'Deshacer', () => { S.demoOff = false; demos.forEach(t => tracks.set(t.id, t)); save(); render(); });
  }

  function openSound() {
    const db = v => `${v > 0 ? '+' : ''}${v} dB`;
    const apply = () => { save(); if (ctx || S.eq.on) wireEq(); };
    const on = h('input', { type: 'checkbox', id: 'eq-on', checked: S.eq.on, onchange: e => { S.eq.on = e.target.checked; apply(); } });
    const bands = BANDS.map((f, i) => {
      const out = h('output', {}, db(S.eq.gains[i])), name = f < 1000 ? `${f} Hz` : `${(f / 1000).toLocaleString('es')} kHz`;
      const input = h('input', { type: 'range', id: `eq-${i}`, min: -12, max: 12, step: 1, value: S.eq.gains[i], oninput: () => { S.eq.gains[i] = +input.value; S.eq.on = on.checked = true; show(); apply(); } });
      const show = () => { input.value = S.eq.gains[i]; out.textContent = db(S.eq.gains[i]); fill(input, (S.eq.gains[i] + 12) / 24); };
      show();
      return { el: h('label', { class: 'band' }, name, input, out), show };
    });
    const preset = h('select', { id: 'eq-preset', 'aria-label': 'Ajuste predefinido', onchange: e => {
      if (!PRESETS[e.target.value]) return;
      S.eq.gains = PRESETS[e.target.value].slice(); S.eq.on = on.checked = true; bands.forEach(b => b.show()); apply();
    } }, h('option', { value: '' }, 'Ajustes predefinidos'), Object.keys(PRESETS).map(k => h('option', { value: k }, k)));
    const left = typeof sleep === 'number' ? Math.max(1, Math.ceil((sleep - Date.now()) / 60000)) : 0;
    open('Sonido y temporizador',
      h('h3', {}, 'Ecualizador'),
      h('p', {}, 'Solo para tus archivos: la música en línea suena sin ecualizar.'),
      h('label', { class: 'check' }, on, 'Activado'), preset, bands.map(b => b.el),
      h('h3', {}, 'Velocidad'),
      h('select', { id: 'rate', 'aria-label': 'Velocidad', onchange: e => { S.rate = +e.target.value; audio.defaultPlaybackRate = audio.playbackRate = S.rate; save(); } },
        [0.5, 0.75, 1, 1.25, 1.5, 2].map(r => h('option', { value: r, selected: r === S.rate }, r === 1 ? 'Normal' : `${r.toLocaleString('es')}×`))),
      h('h3', {}, 'Parar la música'),
      h('select', { id: 'sleep', 'aria-label': 'Parar la música', onchange: e => {
        const v = e.target.value;
        if (v !== 'left') setSleep(v === 'no' ? null : v === 'song' ? 'song' : Date.now() + v * 60000);
      } }, left ? h('option', { value: 'left', selected: true }, `Quedan ${left} min`) : null,
      h('option', { value: 'no', selected: !sleep }, 'Nunca'), h('option', { value: 'song', selected: sleep === 'song' }, 'Al acabar esta canción'),
      [15, 30, 45, 60, 90].map(m => h('option', { value: m }, `En ${m} minutos`))),
      h('div', { class: 'actions' }, h('button', { class: 'solid', onclick: close }, 'Listo')));
  }
  $('sound').onclick = openSound;
  $('add').onclick = openAdd;

  /* ---------- Importar ---------- */
  const AUDIO = /\.(mp3|m4a|m4b|aac|flac|ogg|oga|opus|wav|webm|weba)$/i;
  const duration = file => new Promise(ok => {
    const a = new Audio(), url = URL.createObjectURL(file);
    const end = () => { clearTimeout(timer); const d = a.duration; a.onloadedmetadata = a.onerror = null; a.removeAttribute('src'); URL.revokeObjectURL(url); ok(isFinite(d) ? d : 0); };
    const timer = setTimeout(end, 5000);
    a.preload = 'metadata';
    a.onloadedmetadata = a.onerror = end;
    a.src = url;
  });
  let importing = false;
  async function importFiles(all) {
    const files = all.filter(f => (f.type.startsWith('audio/') && !/mpegurl|scpls/.test(f.type)) || AUDIO.test(f.name));
    if (!files.length) return toast('No hay archivos de audio en lo que has elegido');
    if (importing) return toast('Espera a que termine la importación anterior');
    importing = true;
    let added = 0, repeated = 0, unsaved = 0, failed = 0;
    navigator.storage?.persist?.().catch(() => {});
    const when = Date.now();
    for (const [i, f] of files.entries()) {
      if (i % 5 === 0) toast(`Añadiendo ${i + 1} de ${files.length}…`);
      const id = `${f.name}|${f.size}|${f.lastModified}`;
      if (tracks.has(id)) { repeated++; continue; }
      try {
        const tags = await Tags.read(f);
        const t = { id, ...tags, dur: await duration(f), fav: false, added: when, plays: 0 };
        if (!await DB.addTrack(t, f)) unsaved++;
        tracks.set(id, t);
        added++;
      } catch { failed++; }
      if (added % 25 === 1) render(true);
    }
    importing = false;
    render(true);
    toast([added && `${songs(added)} en tu biblioteca`, repeated && `${repeated} ya estaban`, failed && `${failed} no se han podido leer`,
      unsaved && `${unsaved} sin guardar: no hay espacio y se perderán al cerrar`].filter(Boolean).join('. '));
  }
  for (const id of ['files', 'folder']) $(id).onchange = e => { const f = [...e.target.files]; e.target.value = ''; if (f.length) importFiles(f); };

  async function walk(entry) {
    if (entry.isFile) return [await new Promise((ok, ko) => entry.file(ok, ko))];
    const reader = entry.createReader(), out = [];
    for (;;) {
      const part = await new Promise((ok, ko) => reader.readEntries(ok, ko));
      if (!part.length) return out;
      for (const e of part) out.push(...await walk(e));
    }
  }
  let dragTimer;
  addEventListener('dragover', e => {
    if (!e.dataTransfer?.types.includes('Files')) return;
    e.preventDefault();
    $('drop').hidden = false;
    clearTimeout(dragTimer);
    dragTimer = setTimeout(() => { $('drop').hidden = true; }, 300);
  });
  addEventListener('drop', async e => {
    if (!e.dataTransfer?.types.includes('Files')) return;
    e.preventDefault();
    $('drop').hidden = true;
    const entries = [...e.dataTransfer.items].map(i => i.webkitGetAsEntry?.()).filter(Boolean), plain = [...e.dataTransfer.files];
    let files = plain;
    if (entries.length) try { files = (await Promise.all(entries.map(walk))).flat(); } catch { /* se usan los archivos sueltos */ }
    importFiles(files);
  });

  /* ---------- App Android ----------
     El envoltorio (carpeta android/) llama a estas órdenes y recibe qué suena. */
  const tellNative = () => window.SurcoAndroid?.state(current()?.title || 'Surco', current() ? artistOf(current()) : '', !audio.paused);
  window.surcoNative = {
    play: () => { if (audio.paused) toggle(); }, pause: () => audio.pause(), next: () => go(1), prev: () => go(-1),
    back() {
      if (dialog.open) { close(); return true; }
      if (document.body.classList.contains('open')) { sheet(false); return true; }
      if (V.search || V.sub != null) { V.search = $('search').value = ''; V.sub = null; render(); return true; }
      return false;
    },
  };

  /* ---------- Teclado ---------- */
  addEventListener('keydown', e => {
    if (dialog.open || e.ctrlKey || e.metaKey || e.altKey || e.target.closest?.('input,select,textarea')) return;
    if (e.key === ' ' && e.target.closest?.('button')) return;
    const keys = {
      ' ': toggle, ArrowRight: () => seekTo(audio.currentTime + 10), ArrowLeft: () => seekTo(audio.currentTime - 10),
      n: () => go(1), p: () => go(-1), s: toggleShuffle, r: cycleRepeat, m: mute, f: () => like(current()),
      '+': () => setVolume(S.volume + 0.05), '-': () => setVolume(S.volume - 0.05), '/': () => $('search').focus(),
      Escape: () => { if (document.body.classList.contains('open')) sheet(false); },
    };
    const fn = keys[e.key.length === 1 ? e.key.toLowerCase() : e.key];
    if (fn) { e.preventDefault(); fn(); }
  });

  /* ---------- Arranque ---------- */
  (async () => {
    await DB.open();
    try {
      for (const t of await DB.all('tracks')) tracks.set(t.id, t);
      lists = await DB.all('lists');
    } catch { toast('No se ha podido leer la biblioteca guardada'); }
    if (!S.demoOff) for (const t of Demo.tracks()) { t.fav = S.demoFav.includes(t.id); tracks.set(t.id, t); }
    remember(S.web);
    const id = S.q[S.pos];
    S.q = S.q.filter(get);
    if (S.orig) S.orig = S.orig.filter(get);
    if (S.q[S.pos] !== id || !id) { S.pos = S.q.indexOf(id); S.time = 0; }
    if (!S.q.length && tracks.size) S.q = sorted([...tracks.values()]).map(t => t.id);
    if (S.pos < 0 && S.q.length) S.pos = 0;
    showModes(); route(); showTrack(); showPlaying();
    // Carga la canción sin reproducir, para que el primer toque suene al instante.
    if (current()) load(false, S.time);
    if (!window.SurcoAndroid && 'serviceWorker' in navigator && /^https?:$/.test(location.protocol)) navigator.serviceWorker.register('sw.js').catch(() => {});
  })();
}
