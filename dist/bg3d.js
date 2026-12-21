/* MascoCalc: perritos 3D paseando de fondo.
   - Se carga después de la página (no afecta a la velocidad de carga).
   - No se activa si el usuario prefiere reducir el movimiento o tiene el ahorro de datos activado.
   - Se pausa cuando la pestaña no está visible.
   - Botón 🐾 para apagarla/encenderla (se recuerda en el navegador). */
(function () {
  var KEY = 'mc-bg3d';
  function pref() { try { return localStorage.getItem(KEY); } catch (e) { return null; } }
  function setPref(v) { try { localStorage.setItem(KEY, v); } catch (e) {} }
  var reduce = window.matchMedia && matchMedia('(prefers-reduced-motion: reduce)').matches;
  var saveData = navigator.connection && navigator.connection.saveData;
  if (saveData) return;

  var running = false, started = false, canvas, btn;

  function makeButton() {
    btn = document.createElement('button');
    btn.type = 'button';
    btn.className = 'bg3d-btn';
    btn.textContent = '🐾';
    btn.addEventListener('click', function () {
      if (running) { stop(); setPref('off'); } else { setPref('on'); start(); }
    });
    document.body.appendChild(btn);
    label();
  }
  function label() {
    if (!btn) return;
    var t = running ? 'Quitar la animación de fondo' : 'Mostrar perritos animados de fondo';
    btn.title = t; btn.setAttribute('aria-label', t); btn.setAttribute('aria-pressed', running ? 'true' : 'false');
  }

  function loadThree(cb) {
    if (window.THREE) return cb();
    var s = document.createElement('script');
    s.src = 'https://cdnjs.cloudflare.com/ajax/libs/three.js/r128/three.min.js';
    s.async = true; s.onload = cb;
    s.onerror = function () { if (btn) btn.remove(); };
    document.head.appendChild(s);
  }

  var api = null;
  function start() {
    running = true; label();
    if (canvas) { canvas.style.display = 'block'; if (api) api.play(); return; }
    loadThree(function () { if (!running) return; api = scene(); });
  }
  function stop() {
    running = false; label();
    if (api) api.pause();
    if (canvas) canvas.style.display = 'none';
  }

  function scene() {
    var T = window.THREE;
    canvas = document.createElement('canvas');
    canvas.className = 'bg3d';
    canvas.setAttribute('aria-hidden', 'true');
    document.body.insertBefore(canvas, document.body.firstChild);
    var renderer = new T.WebGLRenderer({ canvas: canvas, alpha: true, antialias: true });
    renderer.setPixelRatio(Math.min(window.devicePixelRatio || 1, 1.5));
    var sc = new T.Scene();
    var cam = new T.PerspectiveCamera(35, 1, 0.1, 100);
    cam.position.set(0, 2.2, 14); cam.lookAt(0, 0.6, 0);
    sc.add(new T.HemisphereLight(0xfff6ec, 0xd9c2b0, 0.95));
    var sun = new T.DirectionalLight(0xffffff, 0.55); sun.position.set(4, 8, 6); sc.add(sun);

    var COLORS = [
      [0xd9a066, 0xf3d9b8], [0x4a3b33, 0xe9e0d8], [0xf2e6d4, 0xffffff],
      [0xc4703f, 0xf6e1d6], [0x8a8a8a, 0xf0f0f0], [0x2b2420, 0xd9643a]
    ];
    function mat(c) { return new T.MeshLambertMaterial({ color: c }); }
    function box(w, h, d, m) { return new T.Mesh(new T.BoxGeometry(w, h, d), m); }

    function dog(i) {
      var col = COLORS[i % COLORS.length], body = mat(col[0]), light = mat(col[1]), dark = mat(0x2b2420);
      var g = new T.Group(), torso = new T.Group(); g.add(torso);
      var long = 1 + (i % 3) * 0.25;
      var b = new T.Mesh(new T.SphereGeometry(0.5, 16, 12), body); b.scale.set(1.5 * long, 0.85, 0.8); b.position.y = 1.0; torso.add(b);
      var belly = new T.Mesh(new T.SphereGeometry(0.42, 12, 10), light); belly.scale.set(1.2 * long, 0.6, 0.7); belly.position.set(0.1, 0.85, 0); torso.add(belly);
      var head = new T.Group(); head.position.set(0.85 * long, 1.45, 0); torso.add(head);
      var hd = new T.Mesh(new T.SphereGeometry(0.38, 16, 12), body); head.add(hd);
      var snout = new T.Mesh(new T.SphereGeometry(0.2, 12, 10), light); snout.scale.set(1.3, 0.85, 0.9); snout.position.set(0.32, -0.08, 0); head.add(snout);
      var nose = new T.Mesh(new T.SphereGeometry(0.07, 8, 6), dark); nose.position.set(0.56, -0.02, 0); head.add(nose);
      [-1, 1].forEach(function (s) {
        var eye = new T.Mesh(new T.SphereGeometry(0.05, 8, 6), dark); eye.position.set(0.26, 0.1, 0.17 * s); head.add(eye);
        var ear = box(0.14, 0.34, 0.08, i % 2 ? body : dark);
        ear.geometry.translate(0, -0.15, 0);
        ear.position.set(-0.02, 0.24, 0.3 * s); ear.rotation.x = 0.35 * s; head.add(ear);
      });
      var tail = new T.Group(); tail.position.set(-0.7 * long, 1.2, 0); torso.add(tail);
      var tl = box(0.1, 0.5, 0.1, body); tl.geometry.translate(0, 0.25, 0); tl.rotation.z = 0.6; tail.add(tl);
      var legs = [];
      [[0.45, 1], [0.45, -1], [-0.45, 1], [-0.45, -1]].forEach(function (p) {
        var lp = new T.Group(); lp.position.set(p[0] * long, 0.85, 0.22 * p[1]);
        var l = box(0.16, 0.72, 0.16, body); l.geometry.translate(0, -0.36, 0); lp.add(l);
        var paw = box(0.2, 0.1, 0.2, light); paw.position.y = -0.72; lp.add(paw);
        torso.add(lp); legs.push(lp);
      });
      var scale = 0.55 + ((i * 37) % 10) / 20;
      g.scale.setScalar(scale);
      return { g: g, torso: torso, legs: legs, tail: tail, head: head,
               speed: 0.9 + ((i * 53) % 10) / 12, phase: i * 1.7, dir: i % 2 ? -1 : 1,
               z: -2 - (i % 3) * 2.2 };
    }

    var dogs = [], N = window.innerWidth < 600 ? 3 : 5, halfW = 10;
    for (var i = 0; i < N; i++) {
      var d = dog(i);
      d.g.position.set(-halfW + (2 * halfW / N) * i, 0, d.z);
      d.g.rotation.y = d.dir > 0 ? 0 : Math.PI;
      sc.add(d.g); dogs.push(d);
    }

    function resize() {
      var w = window.innerWidth, h = window.innerHeight;
      renderer.setSize(w, h, false); cam.aspect = w / h; cam.updateProjectionMatrix();
      halfW = Math.tan(cam.fov * Math.PI / 360) * 18 * cam.aspect + 2;
    }
    resize(); window.addEventListener('resize', resize);

    var clock = new T.Clock(), raf = 0, playing = true;
    function frame() {
      raf = requestAnimationFrame(frame);
      var dt = Math.min(clock.getDelta(), 0.05), t = clock.elapsedTime;
      dogs.forEach(function (d) {
        var ph = t * 7 * d.speed + d.phase;
        d.g.position.x += d.dir * d.speed * dt * 1.4;
        if (d.dir > 0 && d.g.position.x > halfW) d.g.position.x = -halfW;
        if (d.dir < 0 && d.g.position.x < -halfW) d.g.position.x = halfW;
        d.legs[0].rotation.z = d.legs[3].rotation.z = Math.sin(ph) * 0.5;
        d.legs[1].rotation.z = d.legs[2].rotation.z = -Math.sin(ph) * 0.5;
        d.torso.position.y = Math.abs(Math.sin(ph)) * 0.06;
        d.tail.rotation.x = Math.sin(t * 12 + d.phase) * 0.6;
        d.head.rotation.z = Math.sin(ph * 0.5) * 0.06;
      });
      renderer.render(sc, cam);
    }
    frame();
    document.addEventListener('visibilitychange', function () {
      if (document.hidden) { cancelAnimationFrame(raf); }
      else if (playing && running) { clock.getDelta(); frame(); }
    });
    return {
      pause: function () { playing = false; cancelAnimationFrame(raf); },
      play: function () { playing = true; cancelAnimationFrame(raf); clock.getDelta(); frame(); }
    };
  }

  function init() {
    makeButton();
    var p = pref();
    if (p === 'off' || (reduce && p !== 'on')) return;  // con "reducir movimiento" solo se activa si el usuario lo pide
    var go = function () { start(); };
    if ('requestIdleCallback' in window) requestIdleCallback(go, { timeout: 2500 }); else setTimeout(go, 1200);
  }
  if (document.readyState === 'complete') init(); else window.addEventListener('load', init);
})();
