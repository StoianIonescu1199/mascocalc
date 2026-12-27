/* Tres piezas de ejemplo que la propia app sintetiza: sin archivos ni derechos de terceros. */
{
  const RATE = 22050;
  const PIECES = [
    { id: 'demo-1', title: 'Persianas a mediodía', n: 1, bpm: 96, drums: 1, wave: 0.35, chords: [[57, 60, 64, 67], [53, 57, 60, 64], [48, 52, 55, 59], [55, 59, 62, 65]], tune: [76, 0, 74, 72, 0, 71, 72, 0, 69, 0, 72, 74, 0, 76, 0, 0] },
    { id: 'demo-2', title: 'Último tranvía', n: 2, bpm: 118, drums: 2, wave: 0.6, chords: [[50, 53, 57, 60], [55, 58, 62, 65], [48, 52, 55, 58], [53, 57, 60, 64]], tune: [74, 74, 0, 77, 0, 76, 74, 0, 72, 0, 69, 0, 70, 72, 0, 0] },
    { id: 'demo-3', title: 'Azotea', n: 3, bpm: 72, drums: 0, wave: 0.15, chords: [[52, 55, 59, 62], [48, 52, 55, 59], [55, 59, 62, 66], [50, 54, 57, 61]], tune: [71, 0, 0, 74, 0, 0, 78, 0, 76, 0, 0, 74, 0, 71, 0, 0] },
  ];
  const BARS = 16;
  const freq = m => 440 * 2 ** ((m - 69) / 12);

  function render(p) {
    const beat = 60 / p.bpm, total = BARS * 4 * beat + 1.5, buf = new Float32Array(Math.ceil(total * RATE));
    const note = (at, len, midi, vol, attack, bright) => {
      const s = Math.floor(at * RATE), n = Math.floor(len * RATE), w = 2 * Math.PI * freq(midi) / RATE;
      for (let i = 0; i < n && s + i < buf.length; i++) {
        const t = i / RATE, env = Math.min(1, t / attack) * (1 - i / n) ** 1.6;
        buf[s + i] += vol * env * (Math.sin(w * i) + bright * Math.sin(2 * w * i) + bright * 0.4 * Math.sin(3 * w * i));
      }
    };
    let seed = 7;
    const noise = () => (seed = (seed * 16807) % 2147483647) / 1073741823.5 - 1;
    const hit = (at, kind) => {
      const s = Math.floor(at * RATE), n = Math.floor((kind === 'hat' ? 0.05 : 0.22) * RATE);
      let phase = 0, prev = 0;
      for (let i = 0; i < n && s + i < buf.length; i++) {
        const e = (1 - i / n) ** 3, x = noise();
        if (kind === 'kick') { phase += 2 * Math.PI * (45 + 90 * e) / RATE; buf[s + i] += 0.5 * e * Math.sin(phase); }
        else { buf[s + i] += (kind === 'hat' ? 0.07 : 0.16) * e * (x - prev * 0.8); prev = x; }
      }
    };
    for (let bar = 0; bar < BARS; bar++) {
      const t0 = bar * 4 * beat, ch = p.chords[bar % 4];
      ch.forEach((m, i) => note(t0 + i * 0.02, 4 * beat, m, 0.075, 0.03, p.wave));
      [0, 1.5, 2.5].forEach((b, i) => note(t0 + b * beat, beat * 1.2, ch[i === 2 ? 2 : 0] - 12, 0.2, 0.01, 0.2));
      if (bar >= 2 && bar < BARS - 1) p.tune.forEach((m, i) => {
        if (m && (bar % 2 === 0 || i < 11)) note(t0 + i * beat / 4, beat * 0.9, m + (bar % 8 > 5 ? 12 : 0), 0.09, 0.008, p.wave);
      });
      if (p.drums && bar >= 1 && bar < BARS - 1) for (let b = 0; b < 4; b++) {
        if (p.drums === 2 || b % 2 === 0) hit(t0 + b * beat, 'kick');
        if (b % 2) hit(t0 + b * beat, 'snare');
        hit(t0 + b * beat, 'hat');
        hit(t0 + (b + 0.5) * beat, 'hat');
      }
    }
    const v = new DataView(new ArrayBuffer(44 + buf.length * 2));
    const str = (o, s) => [...s].forEach((c, i) => v.setUint8(o + i, c.charCodeAt(0)));
    str(0, 'RIFF'); v.setUint32(4, 36 + buf.length * 2, true); str(8, 'WAVEfmt ');
    v.setUint32(16, 16, true); v.setUint16(20, 1, true); v.setUint16(22, 1, true);
    v.setUint32(24, RATE, true); v.setUint32(28, RATE * 2, true); v.setUint16(32, 2, true); v.setUint16(34, 16, true);
    str(36, 'data'); v.setUint32(40, buf.length * 2, true);
    for (let i = 0; i < buf.length; i++) v.setInt16(44 + i * 2, Math.tanh(buf[i] * 1.3) * 32000, true);
    return new Blob([v.buffer], { type: 'audio/wav' });
  }

  globalThis.Demo = {
    tracks: () => PIECES.map(p => ({
      id: p.id, title: p.title, artist: 'Surco', album: 'Canciones de ejemplo', n: p.n,
      dur: BARS * 240 / p.bpm + 1.5, fav: false, added: 0, plays: 0, cover: null, demo: true,
    })),
    render: id => render(PIECES.find(p => p.id === id)),
  };
}
