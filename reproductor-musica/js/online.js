/* Música en línea desde fuentes públicas y legales, sin servidor propio:
   - Audius: canciones completas que publican sus artistas.
   - Apple (iTunes): listas de éxitos, búsqueda y fragmentos oficiales de 30 s, también de videoclips.
   - YouTube: videoclips completos en su reproductor oficial, con la clave de API de cada persona. */
{
  const APPLE = 'https://itunes.apple.com', AUDIUS = 'https://api.audius.co/v1';
  const region = (navigator.language || '').split('-').pop();
  const zone = Intl.DateTimeFormat().resolvedOptions().timeZone;
  const country = /^(Europe\/Madrid|Atlantic\/Canary|Africa\/Ceuta)$/.test(zone) ? 'es' : /^[A-Z]{2}$/.test(region) ? region.toLowerCase() : 'es';
  const cache = new Map();
  const safe = u => { try { const x = new URL(u); return x.protocol === 'https:' ? x.href : null; } catch { return null; } };

  async function json(url) {
    const r = await fetch(url, { signal: AbortSignal.timeout(12000) });
    if (!r.ok) throw Object.assign(new Error(`HTTP ${r.status}`), { status: r.status });
    return r.json();
  }
  /* Apple a veces rechaza una petición suelta o no manda cabeceras CORS:
     el último intento usa JSONP, que es lo que indica su documentación. */
  let serial = 0;
  const jsonp = url => new Promise((ok, ko) => {
    const name = `surcoApple${++serial}`, s = document.createElement('script');
    const end = (fn, v) => { clearTimeout(timer); s.remove(); window[name] = () => {}; fn(v); };
    const timer = setTimeout(() => end(ko, new Error('Sin respuesta')), 12000);
    window[name] = v => end(ok, v);
    s.onerror = () => end(ko, new Error('Sin conexión'));
    s.src = `${url}${url.includes('?') ? '&' : '?'}callback=${name}`;
    document.head.append(s);
  });
  const pause = ms => new Promise(ok => setTimeout(ok, ms));
  const ask = async url => {
    for (const wait of [800, 1600]) try { return await json(url); } catch { await pause(wait); }
    return jsonp(url);
  };
  /* Repite la misma consulta como mucho cada 10 minutos; los fallos no se guardan. */
  function once(key, fn) {
    const hit = cache.get(key);
    if (hit && Date.now() - hit.at < 600000) return hit.value;
    const value = fn();
    cache.set(key, { at: Date.now(), value });
    value.catch(() => cache.delete(key));
    return value;
  }

  const base = { online: true, fav: false, added: 0, plays: 0, n: 0, cover: null };
  const big = u => safe((u || '').replace(/\/\d+x\d+(bb)?\.(jpg|png)$/, '/400x400bb.$2'));
  const fromApple = r => ({
    ...base, id: `it:${r.trackId}`, title: String(r.trackName || ''), artist: String(r.artistName || ''), album: String(r.collectionName || ''),
    dur: 30, preview: true, src: safe(r.previewUrl), art: big(r.artworkUrl100), link: safe(r.trackViewUrl), video: r.kind === 'music-video',
  });
  const fromFeed = video => e => {
    const links = [].concat(e.link || []).map(l => l.attributes);
    return {
      ...base, id: `it:${e.id.attributes['im:id']}`, title: String(e['im:name'].label), artist: String(e['im:artist'].label), album: String(e['im:collection']?.['im:name']?.label || ''),
      dur: 30, preview: true, src: safe(links.find(l => l.rel === 'enclosure')?.href), art: big(e['im:image'].at(-1).label), link: safe(links.find(l => l.rel === 'alternate')?.href), video,
    };
  };
  const fromAudius = r => ({
    ...base, id: `au:${r.id}`, title: String(r.title || ''), artist: String(r.user?.name || ''), album: '', dur: r.duration || 0,
    src: `${AUDIUS}/tracks/${encodeURIComponent(r.id)}/stream?app_name=Surco`,
    art: safe(r.artwork?.['480x480']), link: safe(`https://audius.co${r.permalink || ''}`),
  });
  const playable = t => t.src && t.title;
  const feed = (name, video) => once(name, async () => [].concat((await ask(`${APPLE}/${country}/rss/${name}/limit=25/json`)).feed.entry || []).map(fromFeed(video)).filter(playable));
  const apple = (term, entity) => once(`${entity}|${term}`, async () =>
    (await ask(`${APPLE}/search?${new URLSearchParams({ term, media: entity === 'song' ? 'music' : 'musicVideo', entity, country, limit: 25 })}`)).results.map(fromApple).filter(playable));
  const audius = path => once(path, async () => ((await json(`${AUDIUS}/tracks/${path}&app_name=Surco`)).data || [])
    .filter(r => r.is_streamable !== false && !r.is_stream_gated && r.access?.stream !== false).slice(0, 25).map(fromAudius).filter(playable));

  globalThis.Online = {
    country,
    topSongs: () => feed('topsongs', false),
    topVideos: () => feed('topmusicvideos', true),
    trending: () => audius('trending?limit=25'),
    songs: term => apple(term, 'song'),
    videos: term => apple(term, 'musicVideo'),
    full: term => audius(`search?query=${encodeURIComponent(term)}&limit=25`),
    youtube: (term, key) => once(`yt|${key}|${term}`, async () => {
      const q = new URLSearchParams({ part: 'snippet', type: 'video', videoEmbeddable: 'true', videoCategoryId: '10', maxResults: 5, q: term, key });
      const text = s => new DOMParser().parseFromString(s, 'text/html').documentElement.textContent;
      return (await json(`https://www.googleapis.com/youtube/v3/search?${q}`)).items.map(i => ({ id: i.id.videoId, title: text(i.snippet.title), channel: text(i.snippet.channelTitle) }));
    }),
  };
}
