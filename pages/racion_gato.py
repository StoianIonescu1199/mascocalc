PAGE = {
    "order": 12,
    "slug": "cuanta-comida-dar-gato",
    "related": ["peso-ideal-gato", "cuanta-agua-debe-beber-perro-gato", "cuantos-premios-al-dia-perro-gato", "cuanto-cuesta-mantener-gato", "edad-gato-anos-humanos"],
    "animal": "gato",
    "icon": "🥣",
    "title": "¿Cuánta comida dar a mi gato al día? Calculadora de pienso y húmedo",
    "desc": "Calcula cuántos gramos de pienso seco y de comida húmeda necesita tu gato al día según su peso, edad y si está esterilizado.",
    "h1": "Calculadora de cuánta comida dar a tu gato",
    "card": "Gramos de pienso y comida húmeda al día.",
    "lead": "Calcula cuánta comida necesita tu gato al día, tanto si come solo pienso como si lo combinas con comida húmeda.",
    "calc": """
<div class="field"><label for="peso">Peso del gato (kg)</label>
  <input id="peso" type="number" min="0.3" max="15" step="0.1" value="4" inputmode="decimal">
  <div class="hint">Si tiene sobrepeso, usa su peso ideal.</div></div>
<div class="field"><label for="etapa">Etapa</label>
  <select id="etapa">
    <option value="2.5">Gatito (hasta 12 meses)</option>
    <option value="1.2" selected>Adulto esterilizado</option>
    <option value="1.4">Adulto sin esterilizar</option>
    <option value="1.0">Adulto de interior poco activo</option>
    <option value="0.8">Necesita perder peso</option>
    <option value="1.1">Senior (más de 11 años)</option>
  </select></div>
<div class="field"><label for="hum">¿Cuánta comida húmeda?</label>
  <select id="hum">
    <option value="0">Solo pienso seco</option>
    <option value="0.25">Un poco de húmedo (¼ de las calorías)</option>
    <option value="0.5" selected>Mitad y mitad</option>
    <option value="1">Solo comida húmeda</option>
  </select></div>
<div class="row">
  <div class="field"><label for="kseco">Pienso seco (kcal/kg)</label>
    <input id="kseco" type="number" min="2500" max="5000" step="10" value="3800" inputmode="numeric"></div>
  <div class="field"><label for="khum">Comida húmeda (kcal/kg)</label>
    <input id="khum" type="number" min="500" max="1600" step="10" value="1000" inputmode="numeric"></div>
</div>
<div class="hint" style="margin:-6px 0 4px">Las calorías vienen en el envase como "energía metabolizable". Si no las encuentras, deja los valores típicos.</div>
<div class="result" aria-live="polite">
  <div class="big" id="r-kcal">–</div>
  <table id="r-tabla"></table>
</div>
<div class="tip">💡 Reparte la comida en varias tomas pequeñas: los gatos prefieren comer poco y a menudo.</div>
<p class="note">Cálculo basado en la fórmula de energía en reposo (70 × peso<sup>0,75</sup>) multiplicada por un factor según la etapa. Ajusta la cantidad si tu gato gana o pierde peso y consulta a tu veterinario ante cualquier duda.</p>
""",
    "js": r"""
function calc(){
  const kg=+document.getElementById('peso').value||0;
  const f=+document.getElementById('etapa').value;
  const h=+document.getElementById('hum').value;
  const ks=+document.getElementById('kseco').value||3800, kh=+document.getElementById('khum').value||1000;
  const kcal=70*Math.pow(kg,0.75)*f;
  const gs=kcal*(1-h)/ks*1000, gh=kcal*h/kh*1000;
  document.getElementById('r-kcal').textContent=Math.round(kcal)+' kcal al día';
  let rows=[];
  if(gs>0) rows.push(['Pienso seco',Math.round(gs)+' g/día']);
  if(gh>0) rows.push(['Comida húmeda',Math.round(gh)+' g/día (≈ '+(gh/85).toFixed(1).replace('.',',')+' sobres de 85 g)']);
  document.getElementById('r-tabla').innerHTML=rows.map(r=>`<tr><td>${r[0]}</td><td>${r[1]}</td></tr>`).join('');
}
document.querySelectorAll('input,select').forEach(e=>e.addEventListener('input',calc));calc();
""",
    "article": """
<h2>Cuánto come un gato al día</h2>
<p>Un gato adulto esterilizado de unos 4 kg necesita alrededor de 240 kcal al día. Con un pienso seco típico, eso son unos 60-65 gramos: menos de lo que mucha gente pone en el comedero. Por eso el sobrepeso es tan frecuente en gatos de interior.</p>
<table>
<tr><th>Peso del gato</th><th>kcal/día (esterilizado)</th><th>Solo pienso (3800 kcal/kg)</th></tr>
<tr><td>3 kg</td><td>≈ 192</td><td>≈ 50 g</td></tr>
<tr><td>4 kg</td><td>≈ 238</td><td>≈ 63 g</td></tr>
<tr><td>5 kg</td><td>≈ 281</td><td>≈ 74 g</td></tr>
<tr><td>6 kg</td><td>≈ 322</td><td>≈ 85 g</td></tr>
</table>
<h2>¿Pienso seco o comida húmeda?</h2>
<p>Las dos opciones pueden ser completas si el envase indica "alimento completo". La comida húmeda tiene mucha agua (alrededor de un 75-80 %), lo que ayuda a que el gato esté bien hidratado, algo importante porque los gatos beben poco. El pienso seco es más económico y práctico. Muchos dueños los combinan.</p>
<h2>Consejos para que coma bien</h2>
<ul>
<li>Pesa la ración diaria por la mañana y repártela a lo largo del día.</li>
<li>Si mezclas seco y húmedo, reduce el pienso para no pasarte de calorías.</li>
<li>Los cambios de comida, siempre poco a poco, durante una semana.</li>
<li>Si deja de comer más de un día, consulta con el veterinario.</li>
</ul>
<p>Si tu gato tiene menos de un año, la opción "Gatito" es solo una aproximación: para un cálculo según lo que le queda por crecer, usa la <a href="/cuanta-comida-dar-gatito/">calculadora de comida para gatitos</a>.</p>
<p>¿Quieres saber cuánto te cuesta al mes? Prueba la <a href="/cuanto-cuesta-mantener-gato/">calculadora de gastos de un gato</a>.</p>
""",
    "faq": [
        ("¿Cuántos gramos de pienso come un gato al día?", "Un gato adulto esterilizado de unos 4 kg suele necesitar entre 55 y 70 gramos de pienso seco al día, según las calorías del pienso."),
        ("¿Cuántos sobres de comida húmeda necesita un gato?", "Si solo come comida húmeda, un gato de 4 kg puede necesitar unos 3 sobres de 85 g al día. Si la combinas con pienso, bastante menos."),
        ("¿Es malo dejar el pienso siempre puesto?", "Para muchos gatos de interior, tener comida a libre disposición favorece el sobrepeso. Es mejor medir la ración diaria y repartirla."),
    ],
}
