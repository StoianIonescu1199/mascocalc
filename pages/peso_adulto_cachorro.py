PAGE = {
    "order": 4,
    "slug": "peso-adulto-cachorro",
    "related": ["cuanto-pienso-dar-cachorro", "peso-ideal-perro", "cuanto-pienso-dar-perro", "edad-perro-anos-humanos", "cuantos-premios-al-dia-perro-gato"],
    "animal": "perro",
    "icon": "🐕",
    "title": "¿Cuánto pesará mi cachorro de adulto? Calculadora de peso adulto",
    "desc": "Estima el peso adulto de tu cachorro a partir de su edad, su peso actual y su tamaño de raza, con las curvas de crecimiento de un estudio veterinario con 12 razas.",
    "h1": "Calculadora de peso adulto del cachorro",
    "card": "Estima cuánto pesará tu cachorro cuando sea adulto.",
    "lead": "Indica la edad y el peso actual de tu cachorro y el tamaño de su raza. Te diremos qué parte de su peso adulto suele tener a esa edad y cuánto pesará aproximadamente cuando termine de crecer.",
    "calc": """
<div class="field"><label for="tam">Tamaño de la raza (o de los padres si es mestizo)</label>
  <select id="tam">
    <option value="11.1,41.7">Toy: menos de 5 kg de adulto (chihuahua, yorkshire, papillón)</option>
    <option value="14.8,42.1">Pequeño: 5-10 kg (cairn terrier, schnauzer miniatura, westie)</option>
    <option value="15.2,42.9" selected>Mediano: 10-25 kg (beagle, cocker, springer spaniel)</option>
    <option value="18.55,49.1">Grande: 25-45 kg (labrador, golden, pastor alemán)</option>
    <option value="20.5,55.8">Gigante: más de 45 kg (gran danés, san bernardo, mastín)</option>
  </select></div>
<div class="field"><label for="edad">Edad del cachorro</label>
  <div style="display:flex;gap:.5rem">
  <input id="edad" type="number" min="1" max="80" step="1" value="16" inputmode="numeric" style="flex:1">
  <select id="unidad" style="flex:1"><option value="1" selected>semanas</option><option value="4.345">meses</option></select></div>
  <div class="hint">1 mes ≈ 4,3 semanas. La estimación es más fiable a partir de las 12-14 semanas.</div></div>
<div class="field"><label for="peso">Peso actual (kg)</label>
  <input id="peso" type="number" min="0.2" max="90" step="0.1" value="6" inputmode="decimal">
  <div class="hint">Pésalo en una báscula: cógelo en brazos, pésate y réstale tu peso.</div></div>
<div class="result" aria-live="polite">
  <div class="big" id="r-adulto">–</div>
  <div class="sub" id="r-sub"></div>
  <table><tr><td>Parte del peso adulto que ya tiene</td><td id="r-pct"></td></tr>
  <tr><td>Edad a la que suele alcanzar su peso adulto</td><td id="r-fin"></td></tr></table>
</div>
<div class="tip" id="r-tip"></div>
<p class="note">Estimación orientativa basada en las curvas de crecimiento medias publicadas por Hawthorne y colaboradores (Journal of Nutrition, 2004), que pesaron cada semana 173 cachorros de 12 razas. Cada perro es distinto: los machos suelen crecer algo más y durante más tiempo, y en los mestizos el resultado es solo una aproximación. Sigue su crecimiento con tu veterinario.</p>
""",
    "js": r"""
function calc(){
  const [t50,t99]=document.getElementById('tam').value.split(',').map(Number);
  const sem=(+document.getElementById('edad').value||0)*(+document.getElementById('unidad').value);
  const kg=+document.getElementById('peso').value||0;
  const k=Math.log(99)/(t99-t50);
  const frac=1/(1+Math.exp(-k*(sem-t50)));
  const f1=v=>v.toFixed(1).replace('.',',');
  const big=document.getElementById('r-adulto'),sub=document.getElementById('r-sub'),tip=document.getElementById('r-tip');
  document.getElementById('r-fin').textContent='≈ '+Math.round(t99/4.345)+' meses';
  if(!kg||!sem){big.textContent='–';sub.textContent='Introduce la edad y el peso.';document.getElementById('r-pct').textContent='';tip.textContent='';return;}
  if(sem>=t99){
    big.textContent='Ya ha alcanzado su peso adulto';
    sub.textContent='A esta edad, un perro de este tamaño ya ha terminado prácticamente de crecer en peso: su peso actual ('+f1(kg)+' kg) es su peso adulto aproximado.';
    document.getElementById('r-pct').textContent='≈ 100 %';
    tip.textContent='💡 Comprueba si está en su peso ideal con la calculadora de condición corporal.';
    return;
  }
  const adulto=kg/frac;
  big.textContent='Peso adulto ≈ '+f1(adulto)+' kg';
  sub.textContent='Con '+Math.round(sem)+' semanas y '+f1(kg)+' kg, tu cachorro tiene aproximadamente el '+Math.round(frac*100)+' % de su peso adulto.';
  document.getElementById('r-pct').textContent='≈ '+Math.round(frac*100)+' %';
  let t='';
  if(sem<12) t='Con menos de 12 semanas la estimación es poco fiable: vuelve a calcularlo cuando tenga 3-4 meses. ';
  if(t99>=49) t+='En razas grandes y gigantes, un crecimiento demasiado rápido favorece problemas de huesos y articulaciones: usa un pienso para cachorros de raza grande y no le des más comida de la recomendada.';
  else t+='Pésalo cada 2-4 semanas y repite el cálculo: varias estimaciones seguidas dan una idea más fiable que una sola.';
  tip.textContent='💡 '+t;
}
document.querySelectorAll('input,select').forEach(e=>e.addEventListener('input',calc));calc();
""",
    "article": """
<h2>Cómo saber cuánto pesará tu cachorro de adulto</h2>
<p>Todos los cachorros siguen una curva de crecimiento parecida: ganan peso muy deprisa durante los primeros meses y después van frenando hasta estabilizarse. Lo que cambia según la raza es la <strong>velocidad</strong>. Un perro toy puede tener la mitad de su peso adulto con menos de tres meses, mientras que un perro gigante tarda casi cinco meses en llegar a ese punto y sigue creciendo hasta pasado el año.</p>
<p>La calculadora aprovecha esa regularidad. A partir del tamaño de la raza y de la edad, estima qué porcentaje de su peso adulto suele tener un cachorro, y divide el peso actual entre ese porcentaje. Por ejemplo, si un cachorro mediano pesa 6 kg a las 16 semanas, edad a la que suele tener algo más de la mitad de su peso final, de adulto pesará unos 11 kg.</p>
<h3>De dónde salen los datos</h3>
<p>Las curvas proceden de un estudio publicado en <em>The Journal of Nutrition</em> en 2004 (Hawthorne y colaboradores), en el que se pesó cada semana a 173 cachorros de 12 razas, desde el papillón hasta el mastín inglés. Para cada raza se midió a qué edad alcanzaban el 50 % y el 99 % de su peso adulto. La calculadora agrupa esas razas por tamaño y traza una curva suave entre esos dos puntos.</p>
<table>
<tr><th>Raza del estudio</th><th>Peso adulto medio</th><th>50 % del peso</th><th>99 % del peso</th></tr>
<tr><td>Papillón</td><td>2,2 kg</td><td>11 semanas</td><td>9,6 meses</td></tr>
<tr><td>Schnauzer miniatura</td><td>7,0 kg</td><td>14 semanas</td><td>9,5 meses</td></tr>
<tr><td>Beagle</td><td>17,4 kg</td><td>15 semanas</td><td>9,7 meses</td></tr>
<tr><td>Labrador retriever</td><td>28,1 kg</td><td>19 semanas</td><td>12 meses</td></tr>
<tr><td>Gran danés</td><td>51,1 kg</td><td>18 semanas</td><td>12 meses</td></tr>
<tr><td>Mastín inglés</td><td>66,9 kg</td><td>23 semanas</td><td>15 meses</td></tr>
</table>
<h2>Hasta cuándo crece un perro</h2>
<p>Según ese estudio, las razas toy, pequeñas y medianas alcanzan prácticamente su peso adulto hacia los 9-10 meses, y las grandes y gigantes entre los 11 y los 15 meses. Aun así, muchos perros grandes siguen "rellenándose" (ganando masa muscular) durante algunos meses más.</p>
<h2>Por qué la estimación puede fallar</h2>
<ul>
<li><strong>Diferencias individuales:</strong> dentro de una misma raza hay perros más grandes y más pequeños, y los machos suelen pesar más que las hembras.</li>
<li><strong>Mestizos:</strong> si no conoces el tamaño de los padres, el resultado es solo una aproximación. Fíjate también en el tamaño de sus patas y en cómo crece mes a mes.</li>
<li><strong>Edad muy temprana:</strong> antes de las 12 semanas un pequeño error en el peso o la edad cambia mucho el resultado.</li>
<li><strong>Peso actual inadecuado:</strong> si el cachorro está muy delgado o demasiado gordo, la estimación arrastrará ese error.</li>
</ul>
<h2>Cómo cuidar su crecimiento</h2>
<p>Un cachorro no debe crecer lo más rápido posible, sino a un ritmo constante. En las razas grandes, el exceso de comida y de calorías se asocia a problemas de desarrollo de huesos y articulaciones. Calcula su ración con la <a href="/cuanto-pienso-dar-cachorro/">calculadora de pienso para cachorros</a>, pésalo con regularidad y, cuando sea adulto, comprueba su condición corporal con la <a href="/peso-ideal-perro/">calculadora de peso ideal</a>. Si quieres saber cuántos años humanos tiene, prueba la <a href="/edad-perro-anos-humanos/">calculadora de edad del perro</a>.</p>
""",
    "faq": [
        ("¿Cómo puedo saber cuánto va a crecer mi cachorro?", "La forma más práctica es comparar su peso actual con la curva de crecimiento típica de su tamaño de raza, que es lo que hace esta calculadora. Repetir el cálculo cada pocas semanas da una estimación más fiable que hacerlo una sola vez."),
        ("¿Es verdad que un cachorro pesa la mitad de su peso adulto a los 4 meses?", "Es una aproximación que se acerca bastante en razas pequeñas y medianas, que suelen llegar al 50 % entre las 11 y las 17 semanas. Las razas grandes y gigantes llegan a ese punto más tarde, hacia las 18-23 semanas."),
        ("¿A qué edad deja de crecer un perro?", "Las razas pequeñas y medianas alcanzan casi todo su peso adulto hacia los 9-10 meses; las grandes y gigantes, entre los 11 y los 15 meses, y pueden seguir ganando musculatura algo más."),
        ("¿El tamaño de las patas indica cuánto crecerá?", "Unas patas grandes en proporción al cuerpo pueden sugerir que aún le queda por crecer, pero no es un método fiable para calcular el peso final. Es mejor seguir su peso con regularidad."),
    ],
}
