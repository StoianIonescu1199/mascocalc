import pathlib, sys
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent.parent / "src"))
import razas_js

PAGE = {
    "order": 3,
    "slug": "peso-ideal-perro",
    "related": ["cuanto-pienso-dar-perro", "peso-adulto-cachorro", "cuantos-premios-al-dia-perro-gato", "peso-ideal-gato", "edad-perro-anos-humanos"],
    "animal": "perro",
    "icon": "⚖️",
    "title": "Peso ideal de mi perro: calculadora según su condición corporal",
    "desc": "¿Tu perro está gordo o delgado? Calcula su peso ideal según su condición corporal (escala 1-9) y compáralo con el peso de su raza o de su cruce.",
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
<div class="field"><label for="sexo">Sexo</label>
  <select id="sexo"><option value="1">Macho</option><option value="0">Hembra</option></select></div>
<div class="field"><label for="raza">Raza (opcional)</label>
  <select id="raza"></select></div>
<div class="field"><label for="raza2">Cruce con… (opcional)</label>
  <select id="raza2"></select>
  <div class="hint">Si es un cruce de dos razas conocidas, elige la segunda. Si es mestizo sin raza conocida, deja las dos en blanco.</div></div>
<div class="result" aria-live="polite">
  <div class="big" id="r-ideal">–</div>
  <div class="sub" id="r-sub"></div>
</div>
<div class="tip" id="r-tip"></div>
<div class="result" id="r-raza-box" style="display:none" aria-live="polite">
  <div class="sub"><strong id="r-raza-t"></strong></div>
  <div class="big" id="r-raza" style="font-size:clamp(24px,5vw,32px)"></div>
  <div class="sub" id="r-raza-sub"></div>
</div>
<p class="note">Los pesos por raza son los rangos de los estándares oficiales: los recopilados por el American Kennel Club (AKC) para más de 280 razas y, en las razas españolas que no recoge, los estándares de la FCI y de la Real Sociedad Canina de España. Algunas razas (como el galgo español) no tienen peso en su estándar, solo altura. En los cruces mostramos una referencia intermedia entre las dos razas. Estimación basada en la escala de condición corporal de 9 puntos usada en veterinaria, en la que cada punto por encima del ideal equivale aproximadamente a un 10 % más de peso. Para un plan de adelgazamiento, consulta con tu veterinario.</p>
""",
    "js": r"""
""" + razas_js.js("perro") + r"""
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
  calcRaza(ideal);
}
document.querySelectorAll('input,select').forEach(e=>{e.addEventListener('input',calc);e.addEventListener('change',calc);});calc();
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
<h2>Peso orientativo según la raza</h2>
<p>La mayoría de razas tienen en su estándar oficial un rango de peso de referencia. En la calculadora encontrarás más de 300 razas, incluidas las españolas (podenco andaluz, ratonero bodeguero, alano, perro de agua, carea leonés…); usa el buscador para encontrar la tuya. Algunas razas, como el galgo español o el podenco ibicenco en el estándar de la FCI, solo fijan la altura. Es útil para hacerse una idea, pero tiene límites: dentro de una misma raza hay perros de huesos más finos y más fuertes, los machos suelen pesar más que las hembras y muchos perros de familia no son ejemplares "de exposición". Por eso la calculadora usa primero la condición corporal y el peso de raza solo como comparación.</p>
<table>
<tr><th>Raza</th><th>Peso adulto según estándar</th></tr>
<tr><td>Chihuahua</td><td>hasta 2,7 kg</td></tr>
<tr><td>Yorkshire terrier</td><td>hasta 3,2 kg</td></tr>
<tr><td>Schnauzer miniatura</td><td>5 – 9 kg</td></tr>
<tr><td>Beagle</td><td>hasta 13,6 kg</td></tr>
<tr><td>Bulldog francés</td><td>hasta 12,7 kg</td></tr>
<tr><td>Border collie</td><td>13,6 – 25 kg</td></tr>
<tr><td>Labrador retriever</td><td>25 – 36 kg</td></tr>
<tr><td>Pastor alemán</td><td>22,7 – 40,8 kg</td></tr>
<tr><td>Bóxer</td><td>machos 29,5 – 36,3 kg; hembras 22,7 – 29,5 kg</td></tr>
</table>
<h3>¿Y si mi perro es un cruce?</h3>
<p>En un cruce de dos razas conocidas (por ejemplo, un caniche con un labrador), el peso adulto suele quedar entre el de las dos razas, pero no siempre en el punto medio: hay cachorros que salen más parecidos al padre y otros a la madre. Por eso, al elegir un cruce, la calculadora muestra una referencia intermedia y también el rango completo posible. En perros mestizos sin raza conocida, la condición corporal es la única guía fiable. Si tu perro aún es cachorro, puedes estimar cuánto pesará con la <a href="/peso-adulto-cachorro/">calculadora de peso adulto del cachorro</a>.</p>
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
        ("¿Cuánto debe pesar un cruce de dos razas?", "Normalmente, entre lo que pesan las dos razas de los padres, aunque puede parecerse más a uno de ellos. Lo más fiable es comprobar su condición corporal: si se le notan las costillas con una capa fina de grasa y tiene cintura, está en su peso."),
        ("¿Cuánto peso puede perder un perro a la semana?", "Lo habitual es buscar una pérdida del 1 al 2 % de su peso corporal por semana. Perder peso más rápido no es recomendable."),
        ("¿Los perros esterilizados engordan más?", "Tras la esterilización suelen necesitar menos calorías, así que si se mantiene la misma ración es fácil que engorden. Basta con ajustar la cantidad de comida."),
    ],
}
