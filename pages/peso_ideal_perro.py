PAGE = {
    "order": 3,
    "slug": "peso-ideal-perro",
    "animal": "perro",
    "icon": "⚖️",
    "title": "Peso ideal de mi perro: calculadora según su condición corporal",
    "desc": "¿Tu perro está gordo o delgado? Calcula su peso ideal a partir de su peso actual y su condición corporal (escala 1-9), y cuántos kilos le sobran o le faltan.",
    "h1": "Calculadora de peso ideal del perro",
    "card": "Averigua si tu perro tiene sobrepeso y cuál es su peso ideal.",
    "lead": "Indica cuánto pesa tu perro y cómo se ve y se nota su cuerpo. Te diremos su peso ideal aproximado y cuántos kilos le sobran o le faltan.",
    "calc": """
<div class="field"><label for="peso">Peso actual (kg)</label>
  <input id="peso" type="number" min="0.5" max="120" step="0.1" value="20" inputmode="decimal"></div>
<div class="field"><label for="cc">¿Cómo está tu perro?</label>
  <select id="cc">
    <option value="2">Muy delgado: costillas, columna y cadera se ven a simple vista</option>
    <option value="3">Delgado: costillas se notan sin presionar y se ven algo</option>
    <option value="4">Algo delgado: costillas se notan muy fácil, cintura muy marcada</option>
    <option value="5" selected>Ideal: costillas se notan con una capa fina de grasa, se ve la cintura</option>
    <option value="6">Ligero sobrepeso: cuesta un poco notar las costillas, cintura poco visible</option>
    <option value="7">Sobrepeso: costillas difíciles de notar, sin cintura</option>
    <option value="8">Obesidad: no se notan las costillas, depósitos de grasa en lomo y cola</option>
    <option value="9">Obesidad grave: grandes depósitos de grasa, barriga colgante</option>
  </select>
  <div class="hint">Pasa las manos por sus costillas y mírale desde arriba y de lado.</div></div>
<div class="result" aria-live="polite">
  <div class="big" id="r-ideal">–</div>
  <div class="sub" id="r-sub"></div>
</div>
<div class="tip" id="r-tip"></div>
<p class="note">Estimación basada en la escala de condición corporal de 9 puntos usada en veterinaria, en la que cada punto por encima del ideal equivale aproximadamente a un 10 % más de peso. Para un plan de adelgazamiento, consulta con tu veterinario.</p>
""",
    "js": r"""
function calc(){
  const kg=+document.getElementById('peso').value||0;
  const cc=+document.getElementById('cc').value;
  const ideal=kg/(1+(cc-5)*0.1);
  const dif=kg-ideal;
  const f=v=>v.toFixed(1).replace('.',',');
  document.getElementById('r-ideal').textContent='Peso ideal ≈ '+f(ideal)+' kg';
  let sub,tip;
  if(cc===5){sub='Tu perro está en su peso ideal.';tip='¡Bien hecho! Pésalo una vez al mes para detectar a tiempo cualquier cambio.';}
  else if(cc>5){sub='Le sobran unos '+f(dif)+' kg ('+Math.round(dif/ideal*100)+' % por encima de su peso ideal).';
    const sem=Math.ceil(dif/(ideal*0.015));
    tip='Un ritmo seguro de adelgazamiento es de un 1-2 % de su peso a la semana: llegar a su peso ideal le llevaría unas '+sem+' semanas. Calcula su ración con su peso ideal en la calculadora de pienso y elige la opción "Necesita perder peso".';}
  else {sub='Le faltan unos '+f(-dif)+' kg para su peso ideal.';tip='Un perro demasiado delgado puede tener un problema de salud o comer poco. Si ha perdido peso sin motivo, llévalo al veterinario.';}
  document.getElementById('r-sub').textContent=sub;
  document.getElementById('r-tip').textContent='💡 '+tip;
}
document.querySelectorAll('input,select').forEach(e=>e.addEventListener('input',calc));calc();
""",
    "article": """
<h2>Cómo saber si tu perro tiene sobrepeso</h2>
<p>El peso por sí solo no dice si un perro está gordo: dos perros de la misma raza pueden tener tamaños muy distintos. Por eso los veterinarios usan la <strong>condición corporal</strong>, una escala del 1 al 9 que se valora tocando y mirando al perro. El 5 es el ideal.</p>
<h3>Las tres comprobaciones</h3>
<ol>
<li><strong>Costillas:</strong> pasa las palmas por sus costados. En un perro en su peso, las costillas se notan fácilmente bajo una capa fina de grasa, como los nudillos del dorso de tu mano.</li>
<li><strong>Cintura vista desde arriba:</strong> detrás de las costillas debe verse un estrechamiento antes de la cadera.</li>
<li><strong>Barriga vista de lado:</strong> la línea del vientre debe subir desde el pecho hacia las patas traseras.</li>
</ol>
<table>
<tr><th>Condición</th><th>Qué significa</th><th>Peso respecto al ideal</th></tr>
<tr><td>1-3</td><td>Delgado o muy delgado</td><td>Por debajo</td></tr>
<tr><td>4-5</td><td>Ideal</td><td>En su peso</td></tr>
<tr><td>6-7</td><td>Sobrepeso</td><td>≈ 10-20 % más</td></tr>
<tr><td>8-9</td><td>Obesidad</td><td>≈ 30-40 % más</td></tr>
</table>
<h2>Por qué importa el peso de tu perro</h2>
<p>El sobrepeso es uno de los problemas más frecuentes en perros de compañía. Los kilos de más cargan las articulaciones, empeoran problemas como la artrosis y se asocian a una vida más corta y con menos calidad.</p>
<h2>Cómo ayudarle a adelgazar</h2>
<ul>
<li>Calcula su ración con su <strong>peso ideal</strong>, no con el actual, usando la <a href="/cuanto-pienso-dar-perro/">calculadora de pienso</a>.</li>
<li>Pesa la comida con una báscula de cocina.</li>
<li>Cuenta los premios: no deberían pasar del 10 % de lo que come al día.</li>
<li>Aumenta poco a poco los paseos y el juego.</li>
<li>Pésalo cada dos semanas y ajusta.</li>
</ul>
""",
    "faq": [
        ("¿Cuánto debería pesar mi perro?", "Depende de su raza y su tamaño. La forma más fiable de saberlo es valorar su condición corporal: si se notan sus costillas con una capa fina de grasa y se le ve la cintura, está en su peso."),
        ("¿Cuánto peso puede perder un perro a la semana?", "Lo habitual es buscar una pérdida del 1 al 2 % de su peso corporal por semana. Perder peso más rápido no es recomendable."),
        ("¿Los perros esterilizados engordan más?", "Tras la esterilización suelen necesitar menos calorías, así que si se mantiene la misma ración es fácil que engorden. Basta con ajustar la cantidad de comida."),
    ],
}
