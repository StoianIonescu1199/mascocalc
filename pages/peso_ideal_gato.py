PAGE = {
    "order": 14,
    "slug": "peso-ideal-gato",
    "animal": "gato",
    "icon": "⚖️",
    "title": "Peso ideal de mi gato: calculadora según su condición corporal",
    "desc": "¿Tu gato está gordo? Calcula su peso ideal a partir de su peso actual y su condición corporal (escala 1-9), cuántos kilos le sobran y a qué ritmo seguro debería adelgazar.",
    "h1": "Calculadora de peso ideal del gato",
    "card": "Averigua si tu gato tiene sobrepeso y cuál es su peso ideal.",
    "lead": "Indica cuánto pesa tu gato y cómo se nota su cuerpo al tocarlo. Te diremos su peso ideal aproximado, cuántos kilos le sobran o le faltan y cuánto tiempo llevaría adelgazar sin riesgos.",
    "calc": """
<div class="field"><label for="peso">Peso actual (kg)</label>
  <input id="peso" type="number" min="0.5" max="15" step="0.1" value="5" inputmode="decimal"></div>
<div class="field"><label for="cc">¿Cómo está tu gato?</label>
  <select id="cc">
    <option value="2">Muy delgado: costillas, columna y cadera se ven a simple vista, sin grasa</option>
    <option value="3">Delgado: costillas se notan enseguida y se ven en gatos de pelo corto</option>
    <option value="4">Algo delgado: costillas se notan con muy poca grasa, cintura marcada</option>
    <option value="5" selected>Ideal: costillas se notan con una capa fina de grasa, cintura visible y poca grasa en la barriga</option>
    <option value="6">Ligero sobrepeso: costillas se notan con algo más de grasa, cintura poco marcada</option>
    <option value="7">Sobrepeso: cuesta notar las costillas, sin cintura, barriga redondeada</option>
    <option value="8">Obesidad: no se notan las costillas, barriga abultada y grasa en el lomo</option>
    <option value="9">Obesidad grave: gruesas capas de grasa en costillas, lomo, cara y patas</option>
  </select>
  <div class="hint">Pasa las manos por sus costados y mírale desde arriba y de lado. Con pelo largo, fíate más del tacto que de la vista.</div></div>
<div class="result" aria-live="polite">
  <div class="big" id="r-ideal">–</div>
  <div class="sub" id="r-sub"></div>
</div>
<div class="tip" id="r-tip"></div>
<p class="note">Estimación basada en la escala de condición corporal de 9 puntos usada en veterinaria, en la que cada punto por encima del ideal equivale aproximadamente a un 10 % más de peso. En gatos con obesidad grave la escala tiende a quedarse corta. Para un plan de adelgazamiento, consulta con tu veterinario.</p>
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
  if(cc===5){sub='Tu gato está en su peso ideal.';tip='¡Bien hecho! Pésalo una vez al mes: en gatos, perder peso sin motivo suele ser la primera señal de un problema.';}
  else if(cc>5){sub='Le sobran unos '+f(dif)+' kg ('+Math.round(dif/ideal*100)+' % por encima de su peso ideal).';
    const sem=Math.ceil(dif/(kg*0.01));
    tip='En gatos se recomienda adelgazar despacio, alrededor de un 1 % de su peso a la semana (unos '+Math.round(kg*10)+' g): llegar a su peso ideal le llevaría unas '+sem+' semanas. Nunca lo pongas a dieta estricta ni lo dejes sin comer: en gatos con sobrepeso puede causar una enfermedad hepática grave (lipidosis hepática). Calcula su ración con su peso ideal en la calculadora de comida para gatos.';}
  else {sub='Le faltan unos '+f(-dif)+' kg para su peso ideal.';tip='Un gato demasiado delgado puede comer poco o tener un problema de salud (en gatos mayores son frecuentes los problemas de tiroides, riñón o boca). Si ha perdido peso, llévalo al veterinario.';}
  document.getElementById('r-sub').textContent=sub;
  document.getElementById('r-tip').textContent='💡 '+tip;
}
document.querySelectorAll('input,select').forEach(e=>e.addEventListener('input',calc));calc();
""",
    "article": """
<h2>Cuánto debe pesar un gato</h2>
<p>Muchos gatos domésticos adultos pesan entre 3,5 y 5 kg, pero no existe un peso ideal único: depende de su raza, su esqueleto y su sexo. Un Maine Coon grande puede estar perfecto con un peso que en un gato común sería obesidad, y un gato pequeño puede tener sobrepeso con 4,5 kg. Por eso los veterinarios no se fijan solo en la báscula, sino en la <strong>condición corporal</strong>: una escala del 1 al 9 que se valora tocando y mirando al gato. El 5 es el ideal.</p>
<h3>Cómo valorar la condición corporal de tu gato</h3>
<ol>
<li><strong>Costillas:</strong> pasa las palmas por sus costados sin apretar. En un gato en su peso, las costillas se notan con facilidad bajo una capa fina de grasa.</li>
<li><strong>Cintura vista desde arriba:</strong> detrás de las costillas debe verse una ligera cintura.</li>
<li><strong>Barriga:</strong> es normal una pequeña bolsa de piel y grasa entre las patas traseras (la "bolsa primordial"), pero si la barriga entera está redondeada o cuelga, hay sobrepeso.</li>
<li><strong>Lomo y base de la cola:</strong> en la obesidad se acumula grasa también ahí y en la cara.</li>
</ol>
<table>
<tr><th>Condición</th><th>Qué significa</th><th>Peso respecto al ideal</th><th>Ejemplo (ideal 4 kg)</th></tr>
<tr><td>1-3</td><td>Delgado o muy delgado</td><td>Por debajo</td><td>Menos de 4 kg</td></tr>
<tr><td>4-5</td><td>Ideal</td><td>En su peso</td><td>≈ 4 kg</td></tr>
<tr><td>6-7</td><td>Sobrepeso</td><td>≈ 10-20 % más</td><td>≈ 4,4-4,8 kg</td></tr>
<tr><td>8-9</td><td>Obesidad</td><td>≈ 30-40 % más</td><td>≈ 5,2-5,6 kg</td></tr>
</table>
<h2>Por qué el sobrepeso es un problema en los gatos</h2>
<p>El sobrepeso es muy frecuente en gatos de interior y esterilizados, que se mueven poco y a menudo tienen comida siempre disponible. Los kilos de más se asocian a diabetes, problemas articulares, dificultad para acicalarse y problemas urinarios. Como en los gatos el exceso se reparte por todo el cuerpo, muchos dueños no lo notan hasta que el veterinario lo señala.</p>
<h2>Cómo ayudar a tu gato a adelgazar sin riesgos</h2>
<p>En los gatos, adelgazar <strong>rápido es peligroso</strong>. Si un gato con sobrepeso pasa unos días comiendo muy poco, puede desarrollar lipidosis hepática, una enfermedad del hígado grave. Por eso el objetivo es perder poco a poco, en torno a un 1 % de su peso por semana, siempre con seguimiento veterinario.</p>
<ul>
<li>Calcula su ración con su <strong>peso ideal</strong> en la <a href="/cuanta-comida-dar-gato/">calculadora de comida para gatos</a>, eligiendo la opción "Necesita perder peso".</li>
<li>Pesa la comida con una báscula de cocina y retira el comedero siempre lleno.</li>
<li>Reparte la ración en varias tomas pequeñas o usa comederos interactivos.</li>
<li>Juega con él a diario con cañas o juguetes que le hagan perseguir y saltar.</li>
<li>Pésalo cada dos semanas y, si no baja o baja demasiado rápido, consulta.</li>
<li>Ofrécele agua en varios puntos de la casa; puedes ver cuánta necesita con la <a href="/cuanta-agua-debe-beber-perro-gato/">calculadora de agua</a>.</li>
</ul>
<p>¿Tienes también perro? Usa la <a href="/peso-ideal-perro/">calculadora de peso ideal del perro</a>.</p>
""",
    "faq": [
        ("¿Cuánto debe pesar un gato adulto?", "Muchos gatos domésticos adultos pesan entre 3,5 y 5 kg, pero depende de la raza y del tamaño. La forma más fiable de saber si está en su peso es valorar su condición corporal: costillas que se notan con una capa fina de grasa y una cintura visible."),
        ("¿Cuánto peso puede perder un gato a la semana?", "Lo recomendable es en torno a un 1 % de su peso por semana. Perder peso más rápido, o dejarlo sin comer, puede provocar lipidosis hepática, una enfermedad grave."),
        ("¿Por qué mi gato tiene la barriga colgando?", "Muchos gatos tienen una bolsa de piel en la parte baja del vientre, llamada bolsa primordial, que es normal. Si además no se le notan las costillas ni la cintura, probablemente tiene sobrepeso."),
        ("¿Los gatos esterilizados engordan más?", "Tras la esterilización suelen necesitar menos calorías, así que si se mantiene la misma ración es fácil que engorden. Basta con ajustar la cantidad de comida y fomentar el juego."),
    ],
}
