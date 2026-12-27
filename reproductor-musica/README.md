# Surco

Reproductor de música libre que funciona en el navegador, en móvil y en ordenador. Reproduce tus archivos, sugiere música y busca canciones y videoclips en línea. Sin cuentas, sin servidor propio y sin dependencias.

## Qué hace

- Añade archivos sueltos, carpetas enteras o arrástralos a la ventana. La biblioteca se guarda en el navegador (IndexedDB).
- Lee título, artista, álbum y carátula de MP3, FLAC, Ogg/Opus y M4A.
- Sugiere éxitos, videoclips y música parecida a la que escuchas, y busca en línea desde el mismo buscador.
- Vistas por canciones, álbumes y artistas, búsqueda, favoritas, listas y cola editable.
- Orden aleatorio, repetición, velocidad, temporizador para dormir y ecualizador de 5 bandas.
- Controles en la pantalla de bloqueo y en las teclas multimedia, si el navegador los admite.
- Se instala como app y funciona sin conexión (PWA).

## Música en línea

| Fuente | Qué aporta | Clave |
| --- | --- | --- |
| [YouTube](https://developers.google.com/youtube/iframe_api_reference) | Canciones completas con su vídeo, en el reproductor oficial | No |
| [Audius](https://audius.org) | Canciones completas que publican sus artistas | No |
| [Apple](https://performance-partners.apple.com/search-api) | Listas de éxitos, búsqueda y carátulas | No |
| [TheAudioDB](https://www.theaudiodb.com) y [Wikidata](https://www.wikidata.org) | Qué vídeo corresponde a cada canción | No |

Si una canción no tiene vídeo conocido, puedes pegar su enlace una vez y la app lo recuerda. Con una clave gratuita de YouTube Data API v3, opcional, también busca directamente en YouTube. La clave se guarda en el navegador: no la escribas en el código.

YouTube exige que el vídeo se vea y no permite que suene en segundo plano, así que se pausa al salir de la app o apagar la pantalla. Puede mostrar anuncios. Tus archivos y las canciones de Audius no tienen ese límite.

Las búsquedas, y los nombres de los artistas que más escuchas para las sugerencias, se envían a esos servicios. Tus archivos no salen del dispositivo. La app no descarga ni extrae audio de YouTube.

## Usarlo

```sh
python3 -m http.server 8000
```

Abre <http://localhost:8000>. Para publicarlo, sube la carpeta tal cual a cualquier hosting estático con HTTPS (necesario para instalarla y usarla sin conexión).

### App Android

`android/` contiene un envoltorio nativo mínimo que lleva la app dentro, con música en segundo plano y controles en la notificación. Se compila con `android/build.sh` (las instrucciones están al principio del archivo). Requiere Android 10 o posterior y Android System WebView actualizado.

## Atajos de teclado

Espacio: reproducir o pausar. Flechas: 10 segundos. `N`/`P`: siguiente y anterior. `S`: aleatorio. `R`: repetir. `F`: favorita. `M`: silenciar. `+`/`-`: volumen. `/`: buscar.

## Limitaciones

- Qué formatos suenan depende del navegador.
- La música se copia al almacenamiento del navegador: si borras los datos del sitio, se borra la biblioteca. Conserva los originales.
- En iPhone el volumen se controla con los botones físicos, y el ecualizador puede cortar el sonido con la pantalla apagada; por eso viene desactivado.

## Código

| Archivo | Qué contiene |
| --- | --- |
| `js/app.js` | Interfaz, cola y reproducción |
| `js/tags.js` | Lectura de etiquetas y carátulas |
| `js/db.js` | Biblioteca en IndexedDB |
| `js/online.js` | Búsqueda, sugerencias y vídeo de cada canción |
| `js/youtube.js` | Reproductor de YouTube |
| `js/demo.js` | Canciones de ejemplo, sintetizadas por la app |
| `sw.js` | Uso sin conexión. Si añades archivos, inclúyelos en `SHELL` y sube la versión de `CACHE` |

Pruebas (requieren Node y Playwright): `node tests/test.js`

## Licencia

[MIT](LICENSE). La tipografía Familjen Grotesk usa la [SIL Open Font License](fonts/OFL.txt).
