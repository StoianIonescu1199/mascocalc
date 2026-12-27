/* Reproductor oficial de YouTube con la misma interfaz que un <audio>, para que la app lo trate igual.
   Normas de YouTube: el vídeo debe verse, medir al menos 200×200 y no sonar en segundo plano. */
{
  let api = null;
  const loadApi = () => api ||= new Promise((ok, ko) => {
    if (window.YT?.Player) return ok();
    const s = document.createElement('script');
    window.onYouTubeIframeAPIReady = () => ok();
    s.onerror = () => { api = null; s.remove(); ko(new Error('Sin conexión')); };
    s.src = 'https://www.youtube.com/iframe_api';
    document.head.append(s);
  });

  globalThis.YouTubePlayer = class extends EventTarget {
    constructor(box) {
      super();
      this.box = box;
      this.paused = true;
      this.id = null;
      this.code = 0;
      this.player = null;
      this.ready = false;
      this.wanted = false;
      this.vol = 1;
      this.mute = false;
      this.rate = 1;
      this.known = false;
      setInterval(() => { if (!this.paused) this.emit('timeupdate'); }, 500);
    }
    emit(type) { this.dispatchEvent(new Event(type)); }
    fail(code) { this.code = code; this.wanted = false; this.halt(); this.emit('error'); }
    halt() { if (!this.paused) { this.paused = true; this.emit('pause'); } }

    get src() { return this.id || ''; }
    set src(id) {
      this.id = id;
      this.code = 0;
      this.known = false;
      this.wanted = false;
      this.halt();
      if (this.ready) this.player.cueVideoById(id);
      else if (!this.player) this.create();
    }
    async create() {
      this.player = {};
      try { await loadApi(); } catch { this.player = null; return this.fail('red'); }
      const el = document.createElement('div');
      this.box.replaceChildren(el);
      this.player = new YT.Player(el, {
        width: '100%', height: '100%', videoId: this.id || undefined, host: 'https://www.youtube-nocookie.com',
        playerVars: { playsinline: 1, rel: 0, origin: location.origin },
        events: {
          onReady: () => {
            this.ready = true;
            this.volume = this.vol; this.muted = this.mute;
            if (!this.id) return;
            if (this.player.getVideoData?.().video_id !== this.id) this.player.cueVideoById(this.id);
            if (this.wanted) this.player.playVideo();
          },
          onStateChange: e => this.change(e.data),
          onError: e => { if (this.id) this.fail(e.data); },
        },
      });
    }
    change(state) {
      if (!this.id) return;
      if (state === 1) {
        this.wanted = false;
        this.player.setPlaybackRate(this.rate);
        this.paused = false;
        if (!this.known) { this.known = true; this.emit('loadedmetadata'); }
        this.emit('play');
      } else if (state === 3) this.wanted = false; // cargando: no está bloqueado
      else if (state === 2) this.halt();
      else if (state === 0) { this.paused = true; this.emit('pause'); this.emit('ended'); }
      else if (state === 5 && this.wanted) this.player.playVideo();
    }
    async play() {
      if (!this.id) return;
      this.wanted = true;
      if (this.ready) this.player.playVideo();
      const id = this.id;
      setTimeout(() => { if (this.wanted && this.id === id && this.ready) this.emit('blocked'); }, 5000);
    }
    pause() { this.wanted = false; if (this.ready && this.id) this.player.pauseVideo(); this.halt(); }
    load() {}
    getAttribute() { return this.id; }
    removeAttribute() { this.pause(); if (this.ready) this.player.stopVideo(); this.id = null; }

    get currentTime() { return (this.ready && this.id && this.player.getCurrentTime()) || 0; }
    set currentTime(s) { if (this.ready && this.id) { this.player.seekTo(s, true); this.emit('seeked'); } }
    get duration() { return (this.ready && this.known && this.player.getDuration()) || NaN; }
    get volume() { return this.vol; }
    set volume(v) { this.vol = v; if (this.ready) this.player.setVolume(v * 100); }
    get muted() { return this.mute; }
    set muted(m) { this.mute = m; if (this.ready) this.player[m ? 'mute' : 'unMute'](); }
    get playbackRate() { return this.rate; }
    set playbackRate(r) { this.rate = r; if (this.ready && this.id) this.player.setPlaybackRate(r); }
  };
}
