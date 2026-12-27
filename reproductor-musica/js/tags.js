/* Lee título, artista, álbum, pista y carátula de MP3 (ID3v2/ID3v1), FLAC, Ogg/Opus y M4A.
   Sin dependencias. Uso: const datos = await Tags.read(archivo) */
{
  const bytes = async (f, a, b) => new Uint8Array(await f.slice(a, b).arrayBuffer());
  const u32 = (b, i) => ((b[i] << 24) | (b[i + 1] << 16) | (b[i + 2] << 8) | b[i + 3]) >>> 0;
  const le32 = (b, i) => ((b[i + 3] << 24) | (b[i + 2] << 16) | (b[i + 1] << 8) | b[i]) >>> 0;
  const u24 = (b, i) => (b[i] << 16) | (b[i + 1] << 8) | b[i + 2];
  const sync = (b, i) => (b[i] << 21) | (b[i + 1] << 14) | (b[i + 2] << 7) | b[i + 3];
  const latin = b => new TextDecoder('windows-1252').decode(b);
  const utf8 = b => new TextDecoder().decode(b);
  const clean = s => s.replace(/\0+$/, '').split('\0')[0].trim();
  const track = s => parseInt(s, 10) || 0;
  const MAX = 40 * 1024 * 1024;

  function text(enc, b) {
    if (enc === 0) return latin(b);
    if (enc === 3) return utf8(b);
    if (enc === 2) return new TextDecoder('utf-16be').decode(b);
    const be = b[0] === 0xfe && b[1] === 0xff;
    return new TextDecoder(be ? 'utf-16be' : 'utf-16le').decode(b);
  }

  function unsync(b) {
    const out = new Uint8Array(b.length);
    let n = 0;
    for (let i = 0; i < b.length; i++) {
      out[n++] = b[i];
      if (b[i] === 0xff && b[i + 1] === 0) i++;
    }
    return out.subarray(0, n);
  }

  const image = (data, mime) => {
    if (!data.length) return null;
    const type = data[0] === 0x89 ? 'image/png' : data[0] === 0xff ? 'image/jpeg' : /^image\//.test(mime) ? mime : 'image/jpeg';
    return new Blob([data], { type });
  };

  function apic(b, v2) {
    const enc = b[0];
    let i = 1, mime = '';
    if (v2) i = 4;
    else {
      const z = b.indexOf(0, 1);
      if (z < 0) return null;
      mime = latin(b.subarray(1, z));
      i = z + 1;
    }
    i++; // tipo de imagen
    if (enc === 1 || enc === 2) {
      while (i + 1 < b.length && (b[i] || b[i + 1])) i += 2;
      i += 2;
    } else {
      while (i < b.length && b[i]) i++;
      i++;
    }
    return image(b.subarray(i), mime);
  }

  async function id3v2(f, head) {
    const ver = head[3], flags = head[5], size = Math.min(sync(head, 6), MAX);
    let b = await bytes(f, 10, 10 + size), i = 0;
    if ((flags & 0x80) && ver < 4) b = unsync(b);
    if (flags & 0x40) i = ver === 4 ? sync(b, 0) : ver === 3 ? u32(b, 0) + 4 : 0;
    const v2 = ver === 2, hs = v2 ? 6 : 10, out = {};
    const map = { TIT2: 'title', TT2: 'title', TPE1: 'artist', TP1: 'artist', TALB: 'album', TAL: 'album', TRCK: 'n', TRK: 'n' };
    while (i + hs <= b.length && b[i]) {
      const id = latin(b.subarray(i, i + (v2 ? 3 : 4)));
      const len = v2 ? u24(b, i + 3) : ver === 4 ? sync(b, i + 4) : u32(b, i + 4);
      const fl = v2 ? 0 : b[i + 9];
      i += hs;
      if (len <= 0 || i + len > b.length) break;
      let d = b.subarray(i, i + len);
      i += len;
      if (ver === 4) {
        if (fl & 0x0c) continue; // comprimido o cifrado
        if (fl & 0x01) d = d.subarray(4);
        if ((fl & 0x02) || (flags & 0x80)) d = unsync(d);
      } else if (fl & 0xc0) continue;
      if (map[id]) out[map[id]] = clean(text(d[0], d.subarray(1)));
      else if ((id === 'APIC' || id === 'PIC') && !out.cover) out.cover = apic(d, v2);
    }
    if (out.n) out.n = track(out.n);
    return out;
  }

  async function id3v1(f) {
    if (f.size < 128) return {};
    const b = await bytes(f, f.size - 128, f.size);
    if (latin(b.subarray(0, 3)) !== 'TAG') return {};
    const s = (a, z) => clean(latin(b.subarray(a, z)));
    return { title: s(3, 33), artist: s(33, 63), album: s(63, 93), n: b[125] === 0 ? b[126] : 0 };
  }

  function flacPicture(b) {
    let i = 4;
    const ml = u32(b, i); i += 4;
    const mime = latin(b.subarray(i, i + ml)); i += ml;
    i += 4 + u32(b, i) + 16;
    const len = u32(b, i); i += 4;
    return image(b.subarray(i, i + len), mime);
  }

  function vorbis(b) {
    const out = {}, map = { TITLE: 'title', ARTIST: 'artist', ALBUM: 'album', TRACKNUMBER: 'n' };
    let i = 4 + le32(b, 0);
    const count = le32(b, i); i += 4;
    for (let k = 0; k < count && i + 4 <= b.length; k++) {
      const len = le32(b, i); i += 4;
      if (i + len > b.length) break;
      const s = utf8(b.subarray(i, i + len)); i += len;
      const eq = s.indexOf('='), key = s.slice(0, eq).toUpperCase(), val = s.slice(eq + 1);
      if (map[key]) out[map[key]] ||= val.trim();
      else if (key === 'METADATA_BLOCK_PICTURE' && !out.cover) {
        try { out.cover = flacPicture(Uint8Array.from(atob(val), c => c.charCodeAt(0))); } catch { /* carátula dañada */ }
      }
    }
    if (out.n) out.n = track(out.n);
    return out;
  }

  async function flac(f) {
    let pos = 4, last = false, out = {}, cover = null;
    while (!last && pos + 4 <= f.size) {
      const h = await bytes(f, pos, pos + 4), type = h[0] & 0x7f, len = u24(h, 1);
      last = !!(h[0] & 0x80);
      pos += 4;
      if (type === 4) out = vorbis(await bytes(f, pos, pos + len));
      else if (type === 6 && !cover) cover = flacPicture(await bytes(f, pos, pos + len));
      pos += len;
    }
    if (cover) out.cover = cover;
    return out;
  }

  async function ogg(f) {
    const b = await bytes(f, 0, Math.min(f.size, 4 * 1024 * 1024));
    let i = 0, packet = [], count = 0;
    while (i + 27 < b.length && latin(b.subarray(i, i + 4)) === 'OggS') {
      const segs = b[i + 26], table = b.subarray(i + 27, i + 27 + segs);
      let p = i + 27 + segs;
      for (const s of table) {
        packet.push(b.subarray(p, p + s));
        p += s;
        if (s === 255) continue;
        if (++count === 2) {
          const all = new Uint8Array(packet.reduce((n, x) => n + x.length, 0));
          let o = 0;
          for (const x of packet) { all.set(x, o); o += x.length; }
          return vorbis(all.subarray(latin(all.subarray(0, 8)) === 'OpusTags' ? 8 : 7));
        }
        packet = [];
      }
      i = p;
    }
    return {};
  }

  async function mp4(f) {
    let pos = 0, moov = null;
    while (pos + 8 <= f.size) {
      const h = await bytes(f, pos, pos + 16);
      let len = u32(h, 0);
      if (len === 1) len = u32(h, 8) * 2 ** 32 + u32(h, 12);
      if (len === 0) len = f.size - pos;
      if (len < 8) break;
      if (latin(h.subarray(4, 8)) === 'moov') {
        if (len <= MAX) moov = await bytes(f, pos + 8, pos + len);
        break;
      }
      pos += len;
    }
    if (!moov) return {};
    const atoms = b => {
      const list = [];
      for (let i = 0; i + 8 <= b.length;) {
        const len = u32(b, i);
        if (len < 8 || i + len > b.length) break;
        list.push([latin(b.subarray(i + 4, i + 8)), b.subarray(i + 8, i + len)]);
        i += len;
      }
      return list;
    };
    const child = (b, name) => b && atoms(b).find(a => a[0] === name)?.[1];
    const meta = child(child(moov, 'udta'), 'meta'), ilst = meta && child(meta.subarray(4), 'ilst'), out = {};
    if (!ilst) return {};
    const map = { '©nam': 'title', '©ART': 'artist', '©alb': 'album' };
    for (const [name, body] of atoms(ilst)) {
      const d = child(body, 'data');
      if (!d) continue;
      if (map[name]) out[map[name]] = clean(utf8(d.subarray(8)));
      else if (name === 'trkn') out.n = (d[10] << 8) | d[11];
      else if (name === 'covr' && !out.cover) out.cover = image(d.subarray(8), '');
    }
    return out;
  }

  function fromName(name) {
    const base = name.replace(/\.[^.]+$/, '').replace(/_/g, ' ').trim();
    const m = base.match(/^(\d{1,3})(?:\s*[.\-]\s*|\s+)(.+)$/);
    const n = m ? +m[1] : 0, rest = m ? m[2] : base, cut = rest.indexOf(' - ');
    return cut > 0 ? { n, artist: rest.slice(0, cut).trim(), title: rest.slice(cut + 3).trim() } : { n, title: rest };
  }

  async function read(f) {
    let t = {};
    try {
      const h = await bytes(f, 0, 12), magic = latin(h.subarray(0, 4));
      if (magic.startsWith('ID3')) t = await id3v2(f, h);
      else if (magic === 'fLaC') t = await flac(f);
      else if (magic === 'OggS') t = await ogg(f);
      else if (latin(h.subarray(4, 8)) === 'ftyp') t = await mp4(f);
      else t = await id3v1(f);
    } catch { /* etiquetas dañadas: se usa el nombre del archivo */ }
    const name = fromName(f.name);
    return {
      title: t.title || name.title,
      artist: t.artist || (t.title ? '' : name.artist) || '',
      album: t.album || '',
      n: t.n || name.n || 0,
      cover: t.cover || null,
    };
  }

  globalThis.Tags = { read, fromName };
}
