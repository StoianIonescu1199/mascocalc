/* Biblioteca en IndexedDB: 'tracks' (datos), 'files' (audio) y 'lists' (listas).
   Si el navegador no deja guardar, todo sigue funcionando en memoria hasta cerrar. */
{
  let db = null;
  const memory = new Map();
  const done = r => new Promise((ok, ko) => { r.onsuccess = () => ok(r.result); r.onerror = () => ko(r.error); });
  const commit = tx => new Promise((ok, ko) => { tx.oncomplete = ok; tx.onerror = tx.onabort = () => ko(tx.error); });

  globalThis.DB = {
    get persistent() { return !!db; },
    async open() {
      try {
        const r = indexedDB.open('surco', 1);
        r.onupgradeneeded = () => {
          for (const s of ['tracks', 'lists']) r.result.createObjectStore(s, { keyPath: 'id' });
          r.result.createObjectStore('files');
        };
        db = await done(r);
      } catch { db = null; }
    },
    all: async store => db ? done(db.transaction(store).objectStore(store).getAll()) : [],
    async put(store, value) {
      if (!db) return;
      const tx = db.transaction(store, 'readwrite');
      tx.objectStore(store).put(value);
      await commit(tx);
    },
    /* Devuelve false si no ha cabido en disco (la canción queda solo en memoria). */
    async addTrack(track, file) {
      if (db) try {
        const tx = db.transaction(['tracks', 'files'], 'readwrite');
        tx.objectStore('tracks').put(track);
        if (file) tx.objectStore('files').put(file, track.id);
        await commit(tx);
        return true;
      } catch { /* sin espacio */ }
      if (file) memory.set(track.id, file);
      return false;
    },
    async file(id) {
      return memory.get(id) || (db ? done(db.transaction('files').objectStore('files').get(id)) : null);
    },
    async removeTrack(id) {
      memory.delete(id);
      if (!db) return;
      const tx = db.transaction(['tracks', 'files'], 'readwrite');
      tx.objectStore('tracks').delete(id);
      tx.objectStore('files').delete(id);
      await commit(tx);
    },
    async removeList(id) {
      if (!db) return;
      const tx = db.transaction('lists', 'readwrite');
      tx.objectStore('lists').delete(id);
      await commit(tx);
    },
  };
}
