PAGE = {
    "order": 2,
    "slug": "cuanto-pienso-dar-perro",
    "related": ["cuanto-pienso-dar-cachorro", "peso-ideal-perro", "cuantos-premios-al-dia-perro-gato", "cuanta-agua-debe-beber-perro-gato", "cuanto-cuesta-mantener-perro"],
    "animal": "perro",
    "icon": "🥣",
    "title": "¿Cuánto pienso dar a mi perro al día? Calculadora de ración",
    "desc": "Calcula los gramos de pienso que necesita tu perro al día según su peso, edad y actividad, usando las calorías de tu pienso.",
    "h1": "Calculadora de cuánto pienso dar a tu perro",
    "card": "Gramos de pienso al día según peso y actividad.",
    "lead": "Calcula cuántos gramos de pienso necesita tu perro al día según su peso, su etapa de vida y su nivel de actividad.",
    "calc": """
<div class="field"><label for="peso">Peso del perro (kg)</label>
  <input id="peso" type="number" min="0.5" max="100" step="0.5" value="15" inputmode="decimal">
  <div class="hint">Si tiene sobrepeso, usa su peso ideal, no el actual.</div></div>
<div class="field"><label for="etapa">Etapa y actividad</label>
  <select id="etapa">
    <option value="3.0">Cachorro de menos de 4 meses</option>
    <option value="2.0">Cachorro de 4 meses a adulto</option>
    <option value="1.6" selected>Adulto esterilizado</option>
    <option value="1.8">Adulto sin esterilizar</option>
    <option value="1.3">Adulto poco activo o senior</option>
    <option value="1.0">Necesita perder peso</option>
    <option value="2.5">Muy activo (deporte, trabajo)</option>
  </select></div>
<div class="field"><label for="kcal">Calorías del pienso (kcal por kg)</label>
  <input id="kcal" type="number" min="2000" max="5500" step="10" value="3600" inputmode="numeric">
  <div class="hint">Viene en el saco como "energía metabolizable". Si no lo encuentras, deja 3600 (típico de un pienso seco).</div></div>
<div class="field"><label for="tomas">Número de tomas al día</label>
  <select id="tomas"><option>1</option><option selected>2</option><option>3</option><option>4</option></select></div>
<div class="result" aria-live="polite">
  <div class="big" id="r-g">–</div>
  <div class="sub" id="r-sub"></div>
  <table><tr><td>Energía diaria necesaria</td><td id="r-kcal"></td></tr>
  <tr><td>Por toma</td><td id="r-toma"></td></tr>
  <tr><td>Consumo al mes</td><td id="r-mes"></td></tr></table>
</div>
<div class="tip">💡 Pesa la ración con una báscula de cocina en vez de calcularla "a ojo" con el vaso: es la forma más fácil de evitar el sobrepeso.</div>
<p class="note">Cálculo basado en la fórmula de requerimiento energético en reposo (70 × peso<sup>0,75</sup>) multiplicada por un factor según la etapa. Cada perro es distinto: ajusta la ración si gana o pierde peso y consulta con tu veterinario.</p>
""",
    "js": r"""
function calc(){
  const kg=+document.getElementById('peso').value||0;
  const f=+document.getElementById('etapa').value;
  const kcalKg=+document.getElementById('kcal').value||3600;
  const tomas=+document.getElementById('tomas').value;
  const rer=70*Math.pow(kg,0.75), mer=rer*f;
  const g=mer/kcalKg*1000;
  document.getElementById('r-g').textContent=Math.round(g)+' g al día';
  document.getElementById('r-sub').textContent='Para un perro de '+kg+' kg con este pienso.';
  document.getElementById('r-kcal').textContent=Math.round(mer)+' kcal';
  document.getElementById('r-toma').textContent=Math.round(g/tomas)+' g';
  document.getElementById('r-mes').textContent=(g*30/1000).toFixed(1).replace('.',',')+' kg';
}
document.querySelectorAll('input,select').forEach(e=>e.addEventListener('input',calc));calc();
""",
    "article": """
<h2>Cómo se calcula la ración de un perro</h2>
<p>Lo que necesita tu perro no son gramos, sino calorías. Por eso dos piensos distintos pueden tener raciones muy diferentes para el mismo perro. La calculadora hace tres pasos:</p>
<ol>
<li>Calcula la energía que gasta en reposo según su peso.</li>
<li>La multiplica por un factor según su edad, si está esterilizado y cuánto se mueve.</li>
<li>Convierte esas calorías en gramos usando las calorías de tu pienso.</li>
</ol>
<h2>Ración orientativa de pienso seco (3600 kcal/kg, adulto esterilizado)</h2>
<table>
<tr><th>Peso</th><th>Gramos al día</th></tr>
<tr><td>5 kg</td><td>≈ 104 g</td></tr>
<tr><td>10 kg</td><td>≈ 175 g</td></tr>
<tr><td>15 kg</td><td>≈ 237 g</td></tr>
<tr><td>20 kg</td><td>≈ 294 g</td></tr>
<tr><td>30 kg</td><td>≈ 399 g</td></tr>
<tr><td>40 kg</td><td>≈ 495 g</td></tr>
</table>
<h2>Señales de que la ración no es la correcta</h2>
<ul>
<li><strong>Le sobra comida:</strong> no se le notan las costillas al tocarle o no tiene "cintura" vista desde arriba.</li>
<li><strong>Le falta comida:</strong> se le marcan mucho las costillas y la cadera, o está siempre buscando comida.</li>
</ul>
<p>Pésalo cada mes. Si sube o baja de peso sin querer, ajusta la ración un 10 % y vuelve a comprobar. Si no sabes cuál es su peso ideal, calcúlalo con la <a href="/peso-ideal-perro/">calculadora de peso ideal del perro</a>. Si es un cachorro, usa mejor la <a href="/cuanto-pienso-dar-cachorro/">calculadora de pienso para cachorros</a>, que tiene en cuenta cuánto le queda por crecer.</p>
""",
    "faq": [
        ("¿Cuántas veces al día debe comer un perro?", "Los cachorros, de 3 a 4 veces al día. Los adultos suelen estar bien con 2 tomas, que ayudan a que no pasen tanta hambre."),
        ("¿Los premios cuentan en la ración?", "Sí. Los premios y snacks no deberían pasar del 10 % de las calorías diarias; si le das muchos, reduce un poco el pienso."),
        ("¿Por qué el saco dice otra cantidad?", "Las tablas del saco son orientativas y suelen calcularse para perros activos. La cantidad real depende de tu perro: guíate por su peso y su figura."),
    ],
}
