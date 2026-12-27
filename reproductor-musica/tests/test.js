/* Prueba la app en un navegador real: importa archivos con etiquetas, reproduce y recarga. */
const { chromium } = require('playwright');
const http = require('http'), fs = require('fs'), path = require('path'), assert = require('assert');
const ROOT = path.join(__dirname, '..'), SHOTS = process.env.SHOTS;
const TYPES = { '.html': 'text/html', '.js': 'text/javascript', '.css': 'text/css', '.svg': 'image/svg+xml', '.webmanifest': 'application/manifest+json', '.png': 'image/png' };
const PNG = Buffer.from('iVBORw0KGgoAAAANSUhEUgAAAAEAAAABCAYAAAAfFcSJAAAADUlEQVR42mNk+M9QDwADhgGAWjR9awAAAABJRU5ErkJggg==', 'base64');
const be = n => { const b = Buffer.alloc(4); b.writeUInt32BE(n); return b; }, le = n => { const b = Buffer.alloc(4); b.writeUInt32LE(n); return b; };
const cat = (...a) => Buffer.concat(a.map(x => typeof x === 'string' ? Buffer.from(x) : x));

function wav(sec) {
  const n = 8000 * sec, b = Buffer.alloc(44 + n * 2);
  b.write('RIFF', 0); b.writeUInt32LE(36 + n * 2, 4); b.write('WAVEfmt ', 8); b.writeUInt32LE(16, 16); b.writeUInt16LE(1, 20); b.writeUInt16LE(1, 22);
  b.writeUInt32LE(8000, 24); b.writeUInt32LE(16000, 28); b.writeUInt16LE(2, 32); b.writeUInt16LE(16, 34); b.write('data', 36); b.writeUInt32LE(n * 2, 40);
  for (let i = 0; i < n; i++) b.writeInt16LE(Math.sin(i / 5) * 8000, 44 + i * 2);
  return b;
}
const utf16 = s => cat(Buffer.from([1, 0xff, 0xfe]), Buffer.from(s, 'utf16le'));
const frame = (id, d) => cat(id, be(d.length), Buffer.from([0, 0]), d);
const syncsafe = n => Buffer.from([(n >> 21) & 127, (n >> 14) & 127, (n >> 7) & 127, n & 127]);
const id3body = cat(frame('TIT2', utf16('Canción Ñ')), frame('TPE1', utf16('Grupo Uno')), frame('TALB', cat(Buffer.from([0]), 'Disco')), frame('TRCK', cat(Buffer.from([0]), '3/9')),
  frame('APIC', cat(Buffer.from([0]), 'image/png\0', Buffer.from([3, 0]), PNG)));
const mp3 = cat('ID3', Buffer.from([3, 0, 0]), syncsafe(id3body.length), id3body);
const comments = cat(le(1), 'x', le(3), ...['TITLE=Tema', 'artist=Banda', 'TRACKNUMBER=07'].map(s => cat(le(s.length), s)));
const flac = cat('fLaC', Buffer.from([0x84]), be(comments.length).subarray(1), comments);
const op = cat('OpusTags', comments), page = d => cat('OggS', Buffer.alloc(22), Buffer.from([1, d.length]), d);
const ogg = cat(page(Buffer.from('OpusHead')), page(op), Buffer.alloc(40));
const atom = (n, d) => cat(be(d.length + 8), Buffer.from(n, 'latin1'), d), data = d => atom('data', cat(Buffer.alloc(8), d));
const m4a = cat(atom('ftyp', Buffer.from('M4A ')), atom('mdat', Buffer.alloc(50)), atom('moov', atom('udta', atom('meta', cat(Buffer.alloc(4),
  atom('ilst', cat(atom('©nam', data('Título')), atom('©ART', data('Voz')), atom('trkn', data(Buffer.from([0, 0, 0, 5, 0, 9]))))))))));

/* Imita el reproductor de YouTube: canciones de 3 s. */
function fakeYouTube() {
  window.YT = { Player: class {
    constructor(el, o) {
      Object.assign(this, { o, t: 0, on: false, id: o.videoId });
      const f = document.createElement('iframe'); el.replaceWith(f);
      setInterval(() => { if (this.on && (this.t += 0.1) >= 3) { this.on = false; this.say(0); } }, 100);
      setTimeout(() => o.events.onReady({ target: this }), 50);
      window.fake = this;
    }
    say(s) { this.o.events.onStateChange({ data: s }); }
    cueVideoById(id) { this.id = id; this.t = 0; this.on = false; this.say(5); }
    playVideo() { setTimeout(() => { this.on = true; this.say(1); }, 30); }
    pauseVideo() { if (this.on) { this.on = false; this.say(2); } }
    stopVideo() { this.on = false; }
    seekTo(s) { this.t = s; }
    getCurrentTime() { return this.t; }
    getDuration() { return 3; }
    getVideoData() { return { video_id: this.id }; }
    setVolume() {} mute() {} unMute() {} setPlaybackRate() {}
  } };
  window.onYouTubeIframeAPIReady();
}

(async () => {
  const server = http.createServer((q, r) => {
    const p = path.join(ROOT, q.url.split('?')[0].replace(/\/$/, '/index.html'));
    if (!p.startsWith(ROOT) || !fs.existsSync(p)) { r.writeHead(404).end(); return; }
    r.writeHead(200, { 'content-type': TYPES[path.extname(p)] || 'application/octet-stream' }).end(fs.readFileSync(p));
  }).listen(0);
  const url = `http://localhost:${server.address().port}/`;
  const browser = await chromium.launch({ args: ['--autoplay-policy=no-user-gesture-required'] });
  const ctx = await browser.newContext({ viewport: { width: 1200, height: 800 } }), page = await ctx.newPage(), errors = [];
  page.setDefaultTimeout(8000);
  page.on('pageerror', e => errors.push(e.message));
  page.on('console', m => { if (m.type() === 'error') errors.push(m.text()); });
  const shot = async n => { if (SHOTS) { await page.waitForTimeout(700); await page.screenshot({ path: `${SHOTS}/${n}.png` }); } };
  const tab = n => page.click(`#tabs button:text-is("${n}")`);
  const time = () => page.$eval('#audio', a => a.currentTime);
  const playing = () => page.waitForFunction(() => { const a = document.getElementById('audio'); return !a.paused && a.currentTime > 0.2; });
  try {
    // Respuestas de ejemplo con el formato real de cada servicio
    const art = 'https://is1-ssl.mzstatic.com/a/100x100bb.jpg';
    await ctx.route(u => u.hostname !== 'localhost', route => {
      const u = new URL(route.request().url()), cb = u.searchParams.get('callback');
      const js = o => route.fulfill({ contentType: 'text/javascript', headers: { 'access-control-allow-origin': '*' }, body: cb ? `${cb}(${JSON.stringify(o)})` : JSON.stringify(o) });
      if (u.pathname.includes('/rss/')) return js({ feed: { entry: ['Éxito Uno', 'Éxito Dos'].map((n, i) => ({ 'im:name': { label: n }, 'im:artist': { label: 'Artista' }, 'im:image': [{ label: art }], id: { attributes: { 'im:id': `${u.pathname.includes('video') ? 9 : 1}${i}` } }, link: [{ attributes: { rel: 'alternate', href: 'https://music.apple.com/x' } }, { attributes: { rel: 'enclosure', href: 'https://audio-ssl.itunes.apple.com/p.wav' } }] })) } });
      if (u.hostname === 'itunes.apple.com') { const v = u.searchParams.get('entity') === 'musicVideo'; return js({ results: [{ kind: v ? 'music-video' : 'song', trackId: v ? 21 : 20, trackName: v ? 'Mar (Official Video)' : 'Mar', artistName: 'Ana', previewUrl: 'https://audio-ssl.itunes.apple.com/p.wav', artworkUrl100: art, trackViewUrl: 'https://music.apple.com/x' }] }); }
      if (u.hostname === 'www.theaudiodb.com') { const n = u.searchParams.get('t'); return js({ track: /Uno|Mar/.test(n) ? [{ strTrack: n, strMusicVid: `https://www.youtube.com/watch?v=video_${n === 'Mar' ? 'mar' : 'uno'}_1` }] : null }); }
      if (u.hostname === 'www.wikidata.org') return js({ query: { search: [] } });
      if (u.pathname === '/iframe_api') return route.fulfill({ contentType: 'text/javascript', body: `(${fakeYouTube})()` });
      if (u.pathname.endsWith('/stream') || u.pathname.endsWith('.wav')) return route.fulfill({ contentType: 'audio/wav', body: wav(30) });
      if (u.hostname === 'api.audius.co') return js({ data: [{ id: 'abc', title: 'Libre', duration: 30, user: { name: 'Indie' }, artwork: null, permalink: '/i/l', is_streamable: true }, { id: 'no', title: 'De pago', is_stream_gated: true, user: {} }] });
      if (u.hostname === 'www.googleapis.com') return js({ items: [{ id: { videoId: 'vid1' }, snippet: { title: 'Ana &amp; Mar', channelTitle: 'Ana' } }] });
      if (u.hostname.includes('youtube')) return route.fulfill({ contentType: 'text/html', body: 'video' });
      return route.fulfill({ contentType: 'image/png', body: PNG });
    });
    const webPlaying = () => page.waitForFunction(() => { const a = document.getElementById('audio-web'); return !a.paused && a.currentTime > 0.2 && document.getElementById('audio').paused; });
    await page.goto(url);
    await page.waitForFunction(() => document.querySelectorAll('.shelf').length === 8);
    await shot('descubrir');
    assert.equal(await page.locator('text=De pago').count(), 0);
    await page.click('.shelf button:has-text("Libre")');
    await webPlaying();
    // Búsqueda, guardar y videoclip
    await page.fill('#search', 'ana mar');
    await page.click('.row:has-text("Mar") .like');
    await page.click('.row:has-text("Mar") .main');
    const tubePlaying = id => page.waitForFunction(id => window.fake?.on && fake.id === id && document.body.classList.contains('playing') && document.getElementById('audio-web').paused, id);
    await tubePlaying('video_mar_1');
    await shot('busqueda');
    const box = await page.locator('#tube').boundingBox();
    assert.ok(box.width >= 200 && box.height >= 200);
    await page.click('#play');
    assert.equal(await page.evaluate(() => fake.on), false);
    // Éxito Dos no tiene vídeo: al elegirla se puede pegar el enlace; en la cola se salta
    await page.fill('#search', '');
    await page.click('.shelf button:has-text("Éxito Dos")');
    await page.fill('#f-link', 'https://youtu.be/pegado_0001?si=x');
    await page.keyboard.press('Enter');
    await tubePlaying('pegado_0001');
    await page.click('.shelf button:has-text("Éxito Uno")');
    await tubePlaying('video_uno_1');
    await page.waitForFunction(() => fake.id === 'pegado_0001' && fake.on); // acaba y pasa sola a la siguiente
    // YouTube se pausa al salir de la app y sigue al volver
    const hide = h => page.evaluate(h => { Object.defineProperty(document, 'hidden', { value: h, configurable: true }); document.dispatchEvent(new Event('visibilitychange')); }, h);
    await page.evaluate(() => { fake.t = 0; });
    await hide(true);
    assert.equal(await page.evaluate(() => fake.on), false);
    await hide(false);
    await page.waitForFunction(() => fake.on);
    // Vídeo bloqueado por su dueño
    await page.evaluate(() => fake.o.events.onError({ data: 150 }));
    await page.waitForFunction(() => !document.body.classList.contains('playing'));
    await page.evaluate(() => { if (document.getElementById('dialog').open) document.getElementById('dialog').close(); });
    await page.fill('#search', 'ana mar');
    await page.click('.row:has-text("Mar") .main');
    await tubePlaying('video_mar_1');
    await page.setViewportSize({ width: 390, height: 780 });
    await page.evaluate(() => { document.getElementById('expand').click(); });
    await shot('movil-youtube');
    await page.click('#collapse');
    await shot('movil-flotante');
    await page.setViewportSize({ width: 1200, height: 800 });
    await page.reload();
    await page.waitForSelector('text=Porque escuchas a Ana');
    assert.equal(await page.textContent('#title'), 'Mar');
    await tab('Favoritas');
    await page.click('.row [aria-label^="Más"]');
    await page.click('text=Borrar de la biblioteca');
    await tab('Canciones');
    await page.waitForSelector('.row');

    // Etiquetas
    const read = (name, buf) => page.evaluate(async ([name, b]) => {
      const t = await Tags.read(new File([Uint8Array.from(atob(b), c => c.charCodeAt(0))], name));
      return { ...t, cover: t.cover ? `${t.cover.type} ${t.cover.size}` : null };
    }, [name, buf.toString('base64')]);
    assert.deepEqual(await read('a.mp3', mp3), { title: 'Canción Ñ', artist: 'Grupo Uno', album: 'Disco', n: 3, cover: `image/png ${PNG.length}` });
    assert.deepEqual(await read('a.flac', flac), { title: 'Tema', artist: 'Banda', album: '', n: 7, cover: null });
    assert.deepEqual(await read('a.opus', ogg), { title: 'Tema', artist: 'Banda', album: '', n: 7, cover: null });
    assert.deepEqual(await read('a.m4a', m4a), { title: 'Título', artist: 'Voz', album: '', n: 5, cover: null });
    assert.deepEqual(await read('02 - Ana - Mar.mp3', Buffer.from('nada')), { title: 'Mar', artist: 'Ana', album: '', n: 2, cover: null });

    // Ejemplo: reproduce de verdad
    await page.click('.row .main');
    await playing();
    await page.keyboard.press('ArrowRight');
    await page.waitForFunction(() => document.getElementById('audio').currentTime > 9);
    await shot('escritorio');

    // Importar, sin duplicados, y con nombres hostiles
    const file = (name, sec) => ({ name, mimeType: 'audio/wav', buffer: wav(sec) });
    const set = [file('Eva - Uno.wav', 2), file('Eva - <img src=x onerror=boom()>.wav', 3), { name: 'nota.txt', mimeType: 'text/plain', buffer: Buffer.from('x') }];
    await page.setInputFiles('#files', set);
    await page.waitForFunction(() => document.querySelectorAll('.row').length === 5);
    assert.equal(await page.locator('#view img').count(), 0);

    // Al acabar una canción pasa a la siguiente
    await page.fill('#search', 'éva');
    assert.equal(await page.locator('.row:has-text("Eva")').count(), 2);
    await page.click('.row:has-text("Uno") .main');
    await playing();
    await page.waitForFunction(() => document.getElementById('title').textContent !== 'Uno', null, { timeout: 8000 });
    await page.fill('#search', '');

    // Favorita, lista, cola y ecualizador
    await page.click('.row:has-text("Uno") .like');
    await tab('Favoritas');
    assert.equal(await page.locator('.row').count(), 1);
    await page.click('.row [aria-label^="Más"]');
    await page.click('text=Añadir a una lista');
    await page.fill('#f-list', 'Viaje');
    await page.keyboard.press('Enter');
    await tab('Listas');
    await page.click('.grid button');
    assert.equal(await page.locator('.row').count(), 1);
    await tab('Cola');
    assert.equal(await page.locator('.row').count(), 2);
    await tab('Álbumes');
    await shot('albumes');
    await page.click('#sound');
    await page.selectOption('#eq-preset', 'Graves');
    await shot('sonido');
    await page.click('text=Listo');
    await tab('Canciones');
    await page.click('.row:has-text("Azotea") .main');
    await playing();
    await page.click('#shuffle');
    await page.click('#shuffle');
    assert.equal(await page.textContent('#title'), 'Azotea');

    // Borrar y deshacer
    await page.click('.row:has-text("Uno") [aria-label^="Más"]');
    await page.click('text=Borrar de la biblioteca');
    await page.waitForFunction(() => document.querySelectorAll('.row').length === 4);
    await page.click('#toast button');
    await page.waitForFunction(() => document.querySelectorAll('.row').length === 5);

    // Todo sigue ahí al recargar, también sin conexión
    await page.evaluate(() => navigator.serviceWorker.ready);
    await page.waitForTimeout(500);
    server.closeAllConnections(); server.close();
    await page.reload();
    await page.waitForFunction(() => document.querySelectorAll('.row').length === 5);
    assert.equal(await page.textContent('#title'), 'Azotea');
    await tab('Listas');
    assert.match(await page.textContent('.grid'), /Viaje.*1 canción/);
    await tab('Canciones');
    await page.click('.row:has-text("Uno") .main');
    await playing();
    assert.ok(await time() > 0);

    // Puente con Android
    await page.evaluate(() => { window.SurcoAndroid = { state: (...a) => { window.said = a; } }; surcoNative.pause(); });
    await page.waitForFunction(() => window.said?.[0] === 'Uno' && window.said[2] === false);
    await page.evaluate(() => surcoNative.play());
    await page.waitForFunction(() => window.said[2] === true);
    assert.equal(await page.evaluate(() => surcoNative.back()), false);

    // Móvil
    await page.setViewportSize({ width: 390, height: 780 });
    await shot('movil');
    await page.click('#expand');
    await shot('movil-abierto');
    await page.click('#collapse');
    assert.ok(await page.evaluate(() => document.documentElement.scrollWidth <= innerWidth));
    await page.setViewportSize({ width: 720, height: 800 });
    await page.emulateMedia({ colorScheme: 'dark' });
    await shot('oscuro');
    const real = errors.filter(e => !/ERR_CONNECTION_REFUSED|Failed to fetch/.test(e));
    assert.deepEqual(real, []);
    console.log('Todo correcto');
  } catch (e) {
    console.error(e, errors);
    await page.screenshot({ path: path.join(SHOTS || require('os').tmpdir(), 'surco-fallo.png') });
    process.exitCode = 1;
  } finally { await browser.close(); server.close(); }
})();
