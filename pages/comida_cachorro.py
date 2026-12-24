PAGE = {
    "order": 5,
    "slug": "cuanto-pienso-dar-cachorro",
    "related": ["peso-adulto-cachorro", "cuanto-pienso-dar-perro", "cuantos-premios-al-dia-perro-gato", "peso-ideal-perro", "cuanta-agua-debe-beber-perro-gato"],
    "animal": "perro",
    "icon": "🍼",
    "title": "¿Cuánto pienso dar a un cachorro? Calculadora por edad y peso adulto",
    "desc": "Calcula los gramos de pienso al día que necesita tu cachorro según su peso actual y el peso que tendrá de adulto, con la fórmula de crecimiento del NRC (National Research Council).",
    "h1": "Calculadora de cuánto pienso dar a un cachorro",
    "card": "Gramos al día según su peso actual y su peso adulto.",
    "lead": "Un cachorro no come como un perro adulto pequeño: necesita más energía cuanto más lejos está de su peso final. Indica su peso actual y su peso adulto (o deja que lo estimemos por su edad y tamaño de raza) y te diremos cuántos gramos de pienso darle al día.",
    "calc": """
<div class="field"><label for="peso">Peso actual del cachorro (kg)</label>
  <input id="peso" type="number" min="0.3" max="80" step="0.1" value="12" inputmode="decimal">
  <div class="hint">Pésalo en una báscula: cógelo en brazos, pésate y réstale tu peso.</div></div>
<div class="field"><label for="modo">Peso que tendrá de adulto</label>
  <select id="modo">
    <option value="est" selected>No lo sé: estimarlo por su edad y tamaño de raza</option>
    <option value="man">Lo sé (por ejemplo, por el peso de los padres)</option>
  </select></div>
<div id="bloque-est">
<div class="field"><label for="tam">Tamaño de la raza (o de los padres si es mestizo)</label>
  <select id="tam">
    <option value="11.1,41.7">Toy: menos de 5 kg de adulto</option>
    <option value="14.8,42.1">Pequeño: 5-10 kg</option>
    <option value="15.2,42.9">Mediano: 10-25 kg</option>
    <option value="18.55,49.1" selected>Grande: 25-45 kg</option>
    <option value="20.5,55.8">Gigante: más de 45 kg</option>
  </select></div>
<div class="field"><label for="edad">Edad del cachorro</label>
  <div style="display:flex;gap:.5rem">
  <input id="edad" type="number" min="1" max="80" step="1" value="4" inputmode="numeric" style="flex:1">
  <select id="unidad" style="flex:1"><option value="1">semanas</option><option value="4.345" selected>meses</option></select></div>
  <div class="hint">La estimación del peso adulto es más fiable a partir de las 12-14 semanas.</div></div>
</div>
<div class="field" id="bloque-man" hidden><label for="adulto">Peso adulto esperado (kg)</label>
  <input id="adulto" type="number" min="1" max="100" step="0.5" value="30" inputmode="decimal"></div>
<div class="field"><label for="kcal">Calorías del pienso de cachorro (kcal por kg)</label>
  <input id="kcal" type="number" min="2500" max="5500" step="10" value="3800" inputmode="numeric">
  <div class="hint">Viene en el saco como "energía metabolizable". Si no la encuentras, deja 3800 (habitual en piensos secos de cachorro).</div></div>
<div class="result" aria-live="polite">
  <div class="big" id="r-g">–</div>
  <div class="sub" id="r-sub"></div>
  <table><tr><td>Energía diaria necesaria</td><td id="r-kcal"></td></tr>
  <tr><td>Peso adulto usado en el cálculo</td><td id="r-adulto"></td></tr>
  <tr><td>Tomas al día recomendadas</td><td id="r-tomas"></td></tr>
  <tr><td>Por toma</td><td id="r-toma"></td></tr>
  <tr><td>Consumo al mes</td><td id="r-mes"></td></tr></table>
</div>
<div class="tip" id="r-tip"></div>
<p class="note">Cálculo con la ecuación de necesidades energéticas de cachorros del NRC (<em>Nutrient Requirements of Dogs and Cats</em>, National Research Council, 2006): 130 × peso<sup>0,75</sup> × 3,2 × (e<sup>−0,87p</sup> − 0,1), donde p es el peso actual dividido entre el peso adulto. Es una media: cada cachorro es distinto. Ajusta la ración según su figura y sigue su crecimiento con tu veterinario.</p>
""",
    "js": r"""
const $=id=>document.getElementById(id);
const f1=v=>v.toFixed(1).replace('.',',');
function adultoEstimado(kg){
  const [t50,t99]=$('tam').value.split(',').map(Number);
  const sem=(+$('edad').value||0)*(+$('unidad').value);
  if(!sem) return null;
  if(sem>=t99) return kg;
  const k=Math.log(99)/(t99-t50);
  return kg/(1/(1+Math.exp(-k*(sem-t50))));
}
function calc(){
  const man=$('modo').value==='man';
  $('bloque-est').hidden=man; $('bloque-man').hidden=!man;
  const kg=+$('peso').value||0, kcalKg=+$('kcal').value||3800;
  let ad=man?(+$('adulto').value||0):adultoEstimado(kg);
  const tip=$('r-tip');
  if(!kg||!ad){$('r-g').textContent='–';$('r-sub').textContent='Introduce el peso y la edad.';tip.textContent='';
    ['r-kcal','r-adulto','r-tomas','r-toma','r-mes'].forEach(i=>$(i).textContent='');return;}
  if(ad<kg) ad=kg;
  const p=kg/ad;
  const me=130*Math.pow(kg,0.75)*3.2*(Math.exp(-0.87*p)-0.1);
  const g=me/kcalKg*1000;
  // tomas según edad (si se conoce) o según lo que le queda por crecer
  let tomas;
  if(!man){const sem=(+$('edad').value||0)*(+$('unidad').value); tomas=sem<13?4:sem<26?3:2;}
  else tomas=p<0.35?4:p<0.65?3:2;
  $('r-g').textContent=Math.round(g)+' g al día';
  $('r-sub').textContent='Para un cachorro de '+f1(kg)+' kg que pesará unos '+f1(ad)+' kg de adulto (tiene el '+Math.round(p*100)+' % de su peso final).';
  $('r-kcal').textContent=Math.round(me)+' kcal';
  $('r-adulto').textContent=f1(ad)+' kg'+(man?'':' (estimado)');
  $('r-tomas').textContent=tomas;
  $('r-toma').textContent=Math.round(g/tomas)+' g';
  $('r-mes').textContent=f1(g*30/1000)+' kg';
  let t='';
  if(p>=0.99) t='Ya tiene prácticamente su peso adulto: calcula su ración con la calculadora de pienso para perros adultos y habla con tu veterinario sobre el cambio a pienso de adulto.';
  else if(ad>=25) t='Es un cachorro de raza grande: usa un pienso específico para cachorros de raza grande y no le des más de lo necesario. Crecer demasiado deprisa no le hará más grande, pero sí aumenta el riesgo de problemas de huesos y articulaciones.';
  else t='Vuelve a calcular la ración cada 2-4 semanas: a medida que se acerca a su peso adulto, necesita menos calorías por kilo.';
  tip.textContent='💡 '+t;
}
document.querySelectorAll('input,select').forEach(e=>e.addEventListener('input',calc));calc();
""",
    "article": """
<h2>Por qué un cachorro necesita una calculadora distinta</h2>
<p>Un cachorro gasta energía en mantenerse, como cualquier perro, pero también en <strong>construir músculo, hueso y órganos</strong>. Por eso, kilo a kilo, come mucho más que un adulto. Esa necesidad extra no es fija: es máxima justo después del destete y va bajando a medida que el cachorro se acerca a su peso final. Un cachorro de labrador de 8 kg y un beagle adulto de 8 kg pesan lo mismo, pero el primero necesita bastantes más calorías porque aún le queda más de la mitad de su crecimiento.</p>
<p>Por eso la fórmula de los perros adultos (y las tablas que solo preguntan el peso) se quedan cortas o se pasan con los cachorros. Esta calculadora usa la ecuación de crecimiento del <strong>NRC</strong> (National Research Council de Estados Unidos), la referencia que se usa en nutrición veterinaria para formular piensos de cachorro. La ecuación tiene en cuenta dos datos: el peso actual y qué proporción de su peso adulto ha alcanzado ya.</p>
<h3>Si no sabes cuánto pesará de adulto</h3>
<p>Si no conoces el peso de los padres, la calculadora lo estima con la misma curva de crecimiento que usa nuestra <a href="/peso-adulto-cachorro/">calculadora de peso adulto del cachorro</a> (basada en un estudio que pesó semanalmente a 173 cachorros de 12 razas). Elige el tamaño de raza y su edad, y el cálculo hará el resto. Si sabes el peso adulto aproximado, por ejemplo porque conoces a los padres, introdúcelo directamente: el resultado será más ajustado.</p>
<h2>Energía diaria orientativa de un cachorro</h2>
<p>Calorías al día según la ecuación del NRC y gramos de un pienso de cachorro de 3800 kcal/kg. Son cálculos de la fórmula, no recomendaciones individuales:</p>
<table>
<tr><th>Peso adulto</th><th>Peso actual</th><th>kcal/día</th><th>Gramos/día</th></tr>
<tr><td>5 kg</td><td>1,5 kg</td><td>≈ 378</td><td>≈ 99 g</td></tr>
<tr><td>5 kg</td><td>2,5 kg</td><td>≈ 453</td><td>≈ 119 g</td></tr>
<tr><td>10 kg</td><td>3 kg</td><td>≈ 636</td><td>≈ 167 g</td></tr>
<tr><td>10 kg</td><td>5 kg</td><td>≈ 761</td><td>≈ 200 g</td></tr>
<tr><td>20 kg</td><td>5 kg</td><td>≈ 980</td><td>≈ 258 g</td></tr>
<tr><td>20 kg</td><td>10 kg</td><td>≈ 1280</td><td>≈ 337 g</td></tr>
<tr><td>30 kg</td><td>8 kg</td><td>≈ 1371</td><td>≈ 361 g</td></tr>
<tr><td>30 kg</td><td>15 kg</td><td>≈ 1735</td><td>≈ 457 g</td></tr>
<tr><td>45 kg</td><td>12 kg</td><td>≈ 1859</td><td>≈ 489 g</td></tr>
<tr><td>45 kg</td><td>22 kg</td><td>≈ 2339</td><td>≈ 616 g</td></tr>
</table>
<p>Fíjate en algo curioso de la tabla: cuando el cachorro pasa de la mitad de su peso adulto, la ración casi deja de subir aunque siga ganando kilos. Es normal: necesita cada vez menos energía extra para crecer.</p>
<h2>Cuántas veces al día debe comer un cachorro</h2>
<p>El estómago de un cachorro es pequeño y su ración diaria es grande, así que conviene repartirla. Una pauta habitual es:</p>
<ul>
<li><strong>Hasta los 3 meses:</strong> 4 tomas al día.</li>
<li><strong>De 3 a 6 meses:</strong> 3 tomas al día.</li>
<li><strong>A partir de los 6 meses:</strong> 2 tomas al día, como un adulto.</li>
</ul>
<p>Retira lo que no coma a los 15-20 minutos en lugar de dejar el comedero siempre lleno: así sabrás cuánto come de verdad y le ayudarás a tener horarios.</p>
<h2>Cómo saber si la ración es la adecuada</h2>
<p>La fórmula da una media; tu cachorro puede necesitar algo más o algo menos según su raza, su actividad y su metabolismo. Pésalo cada 2-4 semanas y fíjate en su figura: deberías poder <strong>notar las costillas al tocarle</strong> sin que se vean a simple vista. Si está engordando, reduce la ración un 10 %; si se le marcan mucho los huesos, auméntala un 10 % y vuelve a comprobar. Un cachorro algo delgado crece igual de grande que uno gordito, pero con menos carga en sus articulaciones.</p>
<p>No olvides contar los premios del adiestramiento, que en un cachorro pueden ser muchos: no deberían pasar del 10 % de las calorías diarias. Calcula cuántos puedes darle con la <a href="/cuantos-premios-al-dia-perro-gato/">calculadora de premios</a>. Cuando termine de crecer, pasa a la <a href="/cuanto-pienso-dar-perro/">calculadora de pienso para perros adultos</a> y comprueba su condición corporal con la <a href="/peso-ideal-perro/">calculadora de peso ideal</a>.</p>
""",
    "faq": [
        ("¿Cuántos gramos de pienso come un cachorro al día?", "Depende de su peso, de cuánto pesará de adulto y de las calorías del pienso. Como referencia, un cachorro de 8 kg que pesará unos 30 kg necesita unas 1370 kcal al día, que con un pienso de 3800 kcal/kg son unos 360 g. Usa la calculadora con los datos de tu cachorro y de tu pienso."),
        ("¿Hay que seguir la tabla del saco de pienso?", "Es un buen punto de partida, pero las tablas son generales. Lo importante es la evolución de su peso y su figura: si engorda demasiado o se queda muy delgado, ajusta la cantidad y consulta con tu veterinario."),
        ("¿Cuándo pasar del pienso de cachorro al de adulto?", "Cuando haya alcanzado prácticamente su peso adulto: hacia los 9-12 meses en razas pequeñas y medianas, y entre los 12 y los 18 meses en las grandes y gigantes. Tu veterinario te dirá el momento adecuado para tu perro."),
        ("¿Es malo que un cachorro de raza grande coma de más?", "Sí. En razas grandes y gigantes, el exceso de calorías y de calcio durante el crecimiento se asocia a problemas de desarrollo de huesos y articulaciones. Conviene un pienso para cachorros de raza grande y no darle más de lo necesario."),
        ("¿Puedo darle comida casera a un cachorro?", "Una dieta casera para un cachorro tiene que estar muy bien equilibrada en calcio, fósforo y otros nutrientes, y es fácil equivocarse. Si quieres hacerlo, pide que te la formule un veterinario especialista en nutrición."),
    ],
}
