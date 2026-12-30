PAGE = {
    "order": 16,
    "slug": "tamano-transportin-perro-gato",
    "related": ["peso-ideal-perro", "peso-ideal-gato", "peso-adulto-cachorro", "cuantos-areneros-necesita-gato", "cuanto-cuesta-mantener-perro"],
    "animal": "ambos",
    "icon": "🧳",
    "title": "Tamaño de transportín para perro o gato: calculadora con la fórmula IATA",
    "desc": "Calcula las medidas interiores mínimas del transportín de tu perro o gato con la fórmula de la IATA para viajar en avión: cómo medirlo, razas chatas y qué tamaño elegir.",
    "h1": "Calculadora del tamaño de transportín para perros y gatos",
    "card": "Medidas interiores mínimas del transportín con la fórmula IATA.",
    "lead": "Mide a tu perro o gato con una cinta métrica y te diremos las medidas interiores mínimas que debe tener su transportín según la fórmula que usan las aerolíneas (IATA), para que pueda estar de pie, darse la vuelta y tumbarse con comodidad.",
    "calc": """
<div class="field"><label for="a">A · Largo: de la punta de la nariz al nacimiento de la cola (cm)</label>
  <input id="a" type="number" min="10" max="150" step="1" value="60" inputmode="numeric"></div>
<div class="field"><label for="b">B · Altura del suelo al codo (cm)</label>
  <input id="b" type="number" min="5" max="80" step="1" value="30" inputmode="numeric">
  <div class="hint">El codo es la articulación de la pata delantera que queda a la altura del pecho.</div></div>
<div class="field"><label for="c">C · Ancho: la parte más ancha del cuerpo, normalmente los hombros (cm)</label>
  <input id="c" type="number" min="5" max="60" step="1" value="20" inputmode="numeric"></div>
<div class="field"><label for="d">D · Altura de pie: del suelo a lo más alto de la cabeza o de las orejas (cm)</label>
  <input id="d" type="number" min="10" max="120" step="1" value="55" inputmode="numeric">
  <div class="hint">Mídelo de pie, en postura natural. Si tiene las orejas tiesas, mide hasta la punta de las orejas.</div></div>
<div class="field"><label for="cama">Grosor de la cama o empapador (cm)</label>
  <input id="cama" type="number" min="0" max="15" step="0.5" value="3" inputmode="decimal"></div>
<div class="field"><label for="chato">¿Es de raza chata (braquicéfala)?</label>
  <select id="chato">
    <option value="0" selected>No</option>
    <option value="1">Sí (bulldog, carlino, bóxer, persa, exótico…)</option>
  </select></div>
<div class="result" aria-live="polite">
  <div class="big" id="r-dim">–</div>
  <div class="sub">Medidas <strong>interiores</strong> mínimas: largo × ancho × alto</div>
  <table>
    <tr><td>Largo (A + ½ B)</td><td id="r-l"></td></tr>
    <tr><td>Ancho (C × 2)</td><td id="r-w"></td></tr>
    <tr><td>Alto (D + cama)</td><td id="r-h"></td></tr>
  </table>
</div>
<div class="tip" id="r-tip"></div>
<p class="note">Fórmula orientativa de la IATA (Asociación Internacional de Transporte Aéreo) para transportines de perros y gatos: largo = A + ½ B, ancho = C × 2, alto = D + grosor de la cama; las razas chatas necesitan un transportín un 10 % mayor (aquí se suma un 10 % a cada medida). Son medidas interiores mínimas. Cada aerolínea tiene sus propias normas, sobre todo para viajar en cabina: confírmalas antes de comprar el transportín o reservar.</p>
""",
    "js": r"""
const $=id=>document.getElementById(id);
const r=v=>Math.ceil(v);
function calc(){
  const A=+$('a').value||0,B=+$('b').value||0,C=+$('c').value||0,D=+$('d').value||0,cama=+$('cama').value||0;
  const k=$('chato').value==='1'?1.1:1;
  const L=(A+B/2)*k, W=C*2*k, H=(D+cama)*k;
  $('r-dim').textContent=r(L)+' × '+r(W)+' × '+r(H)+' cm';
  $('r-l').textContent=r(L)+' cm';
  $('r-w').textContent=r(W)+' cm';
  $('r-h').textContent=r(H)+' cm';
  let tip;
  if(D && B && D<B*1.2) tip='Revisa las medidas: la altura de pie (D) suele ser bastante mayor que la altura al codo (B).';
  else tip='Busca un transportín cuyas medidas interiores (no las exteriores de la etiqueta) igualen o superen estas cifras. Para viajar en cabina, compara también con las medidas y el peso máximos de tu aerolínea: si no cabe, tendrá que ir en bodega en un transportín rígido.';
  if(k>1) tip+=' Las razas chatas tienen más riesgo de problemas respiratorios con el calor y el estrés: muchas aerolíneas no las aceptan en bodega. Consulta con tu veterinario antes de un viaje en avión.';
  $('r-tip').textContent='💡 '+tip;
}
document.querySelectorAll('input,select').forEach(e=>{e.addEventListener('input',calc);e.addEventListener('change',calc);});calc();
""",
    "article": """
<h2>Cómo calcular el tamaño del transportín</h2>
<p>Un transportín demasiado pequeño es incómodo y estresante, y en un aeropuerto puede hacer que tu mascota no pueda embarcar. Las aerolíneas siguen las normas de la <strong>IATA</strong> (Asociación Internacional de Transporte Aéreo), que piden que el animal pueda <strong>ponerse de pie con la cabeza erguida, darse la vuelta y tumbarse</strong> en una postura natural. Para conseguirlo, la IATA propone una fórmula sencilla a partir de cuatro medidas del animal:</p>
<table>
<tr><th>Medida</th><th>Qué se mide</th><th>Para qué sirve</th></tr>
<tr><td>A</td><td>De la punta de la nariz al nacimiento de la cola (sin la cola)</td><td>Largo: A + ½ B</td></tr>
<tr><td>B</td><td>Del suelo al codo de la pata delantera</td><td>Largo: A + ½ B</td></tr>
<tr><td>C</td><td>Ancho de los hombros o de la parte más ancha del cuerpo</td><td>Ancho: C × 2</td></tr>
<tr><td>D</td><td>Del suelo a lo más alto de la cabeza o de las orejas, de pie</td><td>Alto: D + cama</td></tr>
</table>
<p>Todas las medidas que salen son <strong>interiores</strong>. Al comparar transportines en una tienda, fíjate en las medidas interiores: las paredes y la puerta pueden restar varios centímetros a las exteriores que aparecen en la etiqueta. Si viajan dos animales juntos en el mismo transportín (algo que no todas las aerolíneas permiten), las medidas se toman del más grande.</p>
<h3>Cómo medir a tu perro o gato paso a paso</h3>
<ol>
<li>Usa una cinta métrica flexible de costura y pide ayuda a otra persona.</li>
<li>Con el animal de pie y en postura natural, mide el largo (A) por el lomo, desde la nariz hasta donde nace la cola.</li>
<li>Mide la altura del suelo al codo (B) y la altura total hasta la punta de las orejas o la coronilla (D), lo que sea más alto.</li>
<li>Mide el ancho (C) por la parte más ancha, normalmente los hombros.</li>
<li>Si es un cachorro que aún está creciendo, ten en cuenta su tamaño adulto: puedes estimar su peso final con la <a href="/peso-adulto-cachorro/">calculadora de peso adulto del cachorro</a>.</li>
</ol>
<h2>Razas chatas (braquicéfalas)</h2>
<p>Para los perros y gatos de hocico chato, como el bulldog francés e inglés, el carlino, el bóxer o los gatos persas y exóticos, la IATA pide un transportín <strong>un 10 % más grande</strong>, porque respiran con más dificultad y necesitan más ventilación. Además, muchas aerolíneas no los aceptan en bodega por el riesgo de golpe de calor y problemas respiratorios. Si tienes una de estas razas, habla con tu veterinario antes de planificar un viaje en avión.</p>
<h2>Viajar en cabina o en bodega</h2>
<p>Solo los animales pequeños pueden viajar en cabina, en una bolsa o transportín blando bajo el asiento delantero. Las medidas y el peso máximo (el animal más el transportín) los fija cada aerolínea, y cambian de una a otra, así que confírmalos siempre en su web antes de reservar. Los animales que no caben viajan en bodega, en un transportín rígido con ventilación por varios lados, puerta con cierre seguro, suelo impermeable y recipientes para agua accesibles desde fuera.</p>
<h2>¿Y para casa o el coche?</h2>
<p>La misma fórmula es una buena referencia para elegir un transportín de coche o una jaula de descanso para casa: si cumple estas medidas, tu mascota podrá estar de pie, girarse y tumbarse con comodidad. En el coche, el transportín debe ir bien sujeto, por ejemplo en el suelo detrás de los asientos delanteros o anclado en el maletero.</p>
<h2>Consejos para que se acostumbre al transportín</h2>
<ul>
<li>Déjalo abierto en casa unos días o semanas antes del viaje, con una manta que huela a casa.</li>
<li>Pon dentro algún premio de vez en cuando para que lo asocie con algo bueno (sin pasarte: mira cuántos con la <a href="/cuantos-premios-al-dia-perro-gato/">calculadora de premios</a>).</li>
<li>Haz trayectos cortos antes del viaje largo.</li>
<li>Nunca le des tranquilizantes por tu cuenta: si crees que los necesita, consúltalo con tu veterinario.</li>
</ul>
""",
    "faq": [
        ("¿Cómo sé qué tamaño de transportín necesita mi perro?", "Mide su largo de la nariz al nacimiento de la cola (A), la altura al codo (B), el ancho de hombros (C) y la altura de pie hasta las orejas (D). Las medidas interiores mínimas son: largo A + ½ B, ancho C × 2 y alto D más el grosor de la cama."),
        ("¿El transportín tiene que ser más grande para un gato persa o un bulldog?", "Sí. Para las razas de hocico chato, la IATA pide un transportín un 10 % más grande. Además, muchas aerolíneas no las aceptan en bodega, así que consulta antes de reservar."),
        ("¿Las medidas son interiores o exteriores?", "Interiores. Las medidas que aparecen en la etiqueta de muchos transportines son exteriores y pueden ser varios centímetros mayores que el espacio útil."),
        ("¿Qué tamaño puede tener el transportín para viajar en cabina?", "Depende de la aerolínea: cada una fija sus medidas máximas y el peso máximo del animal con el transportín. Consulta siempre las condiciones de tu aerolínea antes de comprar el transportín."),
        ("¿Sirve esta calculadora para un gato?", "Sí, la fórmula de la IATA es la misma para perros y gatos domésticos. En gatos, la altura de pie (D) suele medirse hasta la punta de las orejas."),
    ],
}
