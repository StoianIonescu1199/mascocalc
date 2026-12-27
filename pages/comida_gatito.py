PAGE = {
    "order": 12,
    "slug": "cuanta-comida-dar-gatito",
    "related": ["cuanta-comida-dar-gato", "peso-ideal-gato", "cuanta-agua-debe-beber-perro-gato", "edad-gato-anos-humanos", "cuantos-premios-al-dia-perro-gato"],
    "animal": "gato",
    "icon": "🍼",
    "title": "¿Cuánta comida dar a un gatito? Calculadora de gramos al día",
    "desc": "Calcula cuántos gramos de pienso o comida húmeda necesita tu gatito al día según su peso, su edad y el peso que tendrá de adulto, con la ecuación de crecimiento del NRC para gatos.",
    "h1": "Calculadora de cuánta comida dar a un gatito",
    "card": "Gramos de pienso o húmedo al día mientras crece.",
    "lead": "Un gatito necesita, kilo a kilo, mucha más energía que un gato adulto, y esa necesidad cambia según lo que le queda por crecer. Indica su peso, su edad y el tipo de comida, y te diremos cuántos gramos darle al día y en cuántas tomas.",
    "calc": """
<div class="field"><label for="peso">Peso actual del gatito (kg)</label>
  <input id="peso" type="number" min="0.3" max="8" step="0.05" value="1.5" inputmode="decimal">
  <div class="hint">Pésalo en una báscula de cocina o cógelo en brazos, pésate y réstale tu peso.</div></div>
<div class="field"><label for="edad">Edad (meses)</label>
  <input id="edad" type="number" min="1" max="18" step="0.5" value="3" inputmode="decimal">
  <div class="hint">Sirve para saber cuántas tomas darle. Puedes poner medios meses (por ejemplo, 2,5).</div></div>
<div class="field"><label for="modo">Peso que tendrá de adulto</label>
  <select id="modo">
    <option value="est" selected>No lo sé: usar el peso medio según sexo y complexión</option>
    <option value="man">Lo sé (por ejemplo, por el peso de los padres o la raza)</option>
  </select></div>
<div id="bloque-est">
<div class="row">
<div class="field"><label for="sexo">Sexo</label>
  <select id="sexo"><option value="1">Macho</option><option value="0">Hembra</option></select></div>
<div class="field"><label for="comp">Complexión</label>
  <select id="comp">
    <option value="2.8,3.6">Muy fina (como siamés u oriental)</option>
    <option value="3.2,4.2">Fina</option>
    <option value="3.5,4.3" selected>Media</option>
    <option value="4.0,5.1">Grande (como bosque de Noruega o siberiano)</option>
    <option value="4.9,6.1">Muy grande (como maine coon)</option>
  </select></div>
</div></div>
<div class="field" id="bloque-man" hidden><label for="adulto">Peso adulto esperado (kg)</label>
  <input id="adulto" type="number" min="1.5" max="12" step="0.1" value="4.5" inputmode="decimal"></div>
<div class="field"><label for="hum">¿Qué come?</label>
  <select id="hum">
    <option value="0">Solo pienso seco</option>
    <option value="0.25">Pienso y un poco de húmedo (¼ de las calorías)</option>
    <option value="0.5" selected>Mitad pienso, mitad húmedo</option>
    <option value="1">Solo comida húmeda</option>
  </select></div>
<div class="row">
  <div class="field"><label for="kseco">Pienso de gatito (kcal/kg)</label>
    <input id="kseco" type="number" min="3000" max="5000" step="10" value="4000" inputmode="numeric"></div>
  <div class="field"><label for="khum">Húmedo de gatito (kcal/kg)</label>
    <input id="khum" type="number" min="500" max="1800" step="10" value="1000" inputmode="numeric"></div>
</div>
<div class="hint" style="margin:-6px 0 4px">Las calorías vienen en el envase como "energía metabolizable" (a veces en kcal por 100 g: multiplícalas por 10). Si no las encuentras, deja los valores típicos.</div>
<div class="result" aria-live="polite">
  <div class="big" id="r-kcal">–</div>
  <div class="sub" id="r-sub"></div>
  <table id="r-tabla"></table>
</div>
<div class="tip" id="r-tip"></div>
<p class="note">Cálculo con la ecuación de necesidades energéticas de gatitos en crecimiento del NRC (<em>Nutrient Requirements of Dogs and Cats</em>, National Research Council, 2006): 100 × peso<sup>0,67</sup> × 6,7 × (e<sup>−0,189p</sup> − 0,66), donde p es el peso actual dividido entre el peso adulto. Los pesos adultos por complexión son las medias de gatos en su peso ideal de Kienzle y Moik (<em>British Journal of Nutrition</em>, 2011). Es una media: ajusta la ración según su figura y sigue su crecimiento con tu veterinario.</p>
""",
    "js": r"""
const $=id=>document.getElementById(id);
const f1=v=>v.toFixed(1).replace('.',',');
const f2=v=>v.toFixed(2).replace('.',',');
function calc(){
  const man=$('modo').value==='man';
  $('bloque-est').hidden=man; $('bloque-man').hidden=!man;
  const kg=+$('peso').value||0, meses=+$('edad').value||0;
  let ad;
  if(man) ad=+$('adulto').value||0;
  else {const c=$('comp').value.split(',').map(Number); ad=+$('sexo').value===1?c[1]:c[0];}
  const tip=$('r-tip');
  if(!kg||!ad){$('r-kcal').textContent='–';$('r-sub').textContent='Introduce su peso.';$('r-tabla').innerHTML='';tip.textContent='';return;}
  if(ad<kg) ad=kg;
  const p=kg/ad;
  const me=100*Math.pow(kg,0.67)*6.7*(Math.exp(-0.189*p)-0.66);
  const h=+$('hum').value, ks=+$('kseco').value||4000, kh=+$('khum').value||1000;
  const gs=me*(1-h)/ks*1000, gh=me*h/kh*1000;
  const tomas=meses&&meses<4?4:meses<6?3:2;
  $('r-kcal').textContent=Math.round(me)+' kcal al día';
  $('r-sub').textContent='Para un gatito de '+f2(kg)+' kg que pesará unos '+f1(ad)+' kg de adulto (tiene el '+Math.round(p*100)+' % de su peso final).';
  let t='';
  if(gs>0) t+='<tr><td>Pienso seco</td><td><strong>'+Math.round(gs)+' g al día</strong></td></tr>';
  if(gh>0) t+='<tr><td>Comida húmeda</td><td><strong>'+Math.round(gh)+' g al día</strong></td></tr>';
  if(gh>0) t+='<tr><td>Latas o sobres de 85 g</td><td>≈ '+f1(gh/85)+' al día</td></tr>';
  t+='<tr><td>Tomas al día recomendadas</td><td>'+tomas+(tomas>2?'':' o más')+'</td></tr>';
  if(gs>0) t+='<tr><td>Pienso por toma</td><td>'+Math.round(gs/tomas)+' g</td></tr>';
  if(gh>0) t+='<tr><td>Húmedo por toma</td><td>'+Math.round(gh/tomas)+' g</td></tr>';
  t+='<tr><td>Peso adulto usado</td><td>'+f1(ad)+' kg'+(man?'':' (media)')+'</td></tr>';
  $('r-tabla').innerHTML=t;
  let m='';
  if(meses&&meses<2) m='Con menos de 2 meses un gatito aún depende de la leche de su madre. Si lo has encontrado o está sin madre, necesita leche maternizada para gatitos (nunca leche de vaca) y una visita al veterinario cuanto antes.';
  else if(meses>=12||p>=0.98) m='Ya está cerca de su peso adulto: calcula su ración con la calculadora de comida para gatos adultos y pregunta a tu veterinario cuándo pasar al pienso de adulto.';
  else m='Vuelve a pesarlo y a calcular la ración cada 2-4 semanas: a medida que crece cambia lo que necesita. Si lo esterilizas, sus necesidades bajan: consulta con tu veterinario cómo ajustar la ración.';
  tip.textContent='💡 '+m;
}
document.querySelectorAll('input,select').forEach(e=>e.addEventListener('input',calc));calc();
""",
    "article": """
<h2>Por qué un gatito necesita su propio cálculo</h2>
<p>Un gatito come para mantenerse y, además, para <strong>construir su cuerpo</strong>: músculo, huesos, órganos y pelo. Por eso, kilo a kilo, necesita bastante más energía que un gato adulto. Esa necesidad extra es máxima en los primeros meses tras el destete, cuando crece más deprisa, y va bajando a medida que se acerca a su peso final. Dos gatitos de 2 kg pueden necesitar cantidades distintas si uno será un gato pequeño de 3,5 kg y el otro un maine coon de más de 6 kg.</p>
<p>Las tablas de los envases solo preguntan la edad o el peso, y las fórmulas de gatos adultos se quedan cortas con un gatito. Esta calculadora usa la ecuación de crecimiento para gatos del <strong>NRC</strong> (National Research Council de Estados Unidos), la referencia que se usa en nutrición veterinaria para formular alimentos de gatito. Tiene en cuenta dos datos: su peso actual y qué parte de su peso adulto ha alcanzado ya.</p>
<h3>Si no sabes cuánto pesará de adulto</h3>
<p>En gatos es más fácil de estimar que en perros, porque hay menos diferencia de tamaño entre razas. Si no conoces a los padres, la calculadora usa el peso medio de gatos adultos en su peso ideal según su sexo y su complexión, medido por un estudio de la Universidad de Múnich (Kienzle y Moik, 2011) con más de 600 gatos. Si es un gato común y no sabes cuál elegir, la complexión media es un punto de partida razonable. Si conoces el peso de los padres o tu gato es de una raza concreta, puedes consultar su rango en la <a href="/peso-ideal-gato/">calculadora de peso ideal del gato</a> e introducirlo a mano.</p>
<h2>Energía y gramos orientativos para un gatito</h2>
<p>Calorías al día según la ecuación del NRC y gramos de un pienso de gatito de 4000 kcal/kg o de una comida húmeda de 1000 kcal/kg (usando solo uno de los dos). Son cálculos de la fórmula, no recomendaciones individuales:</p>
<table>
<tr><th>Peso adulto</th><th>Peso actual</th><th>kcal/día</th><th>Solo pienso</th><th>Solo húmedo</th></tr>
<tr><td>4 kg</td><td>1 kg</td><td>≈ 197</td><td>≈ 49 g</td><td>≈ 197 g</td></tr>
<tr><td>4 kg</td><td>2 kg</td><td>≈ 266</td><td>≈ 67 g</td><td>≈ 266 g</td></tr>
<tr><td>4 kg</td><td>3 kg</td><td>≈ 291</td><td>≈ 73 g</td><td>≈ 291 g</td></tr>
<tr><td>5,5 kg</td><td>1 kg</td><td>≈ 205</td><td>≈ 51 g</td><td>≈ 205 g</td></tr>
<tr><td>5,5 kg</td><td>2 kg</td><td>≈ 292</td><td>≈ 73 g</td><td>≈ 292 g</td></tr>
<tr><td>5,5 kg</td><td>3 kg</td><td>≈ 339</td><td>≈ 85 g</td><td>≈ 339 g</td></tr>
</table>
<p>Fíjate en que, cuando el gatito pasa de la mitad de su peso adulto, sus calorías diarias casi dejan de subir aunque siga ganando peso: cada vez necesita menos energía extra para crecer. La comida húmeda pesa mucho más por la misma energía porque casi el 80 % es agua.</p>
<h2>Cuántas veces al día debe comer un gatito</h2>
<p>Su estómago es pequeño y su ración es grande para su tamaño, así que conviene repartirla en varias tomas. Una pauta habitual es:</p>
<ul>
<li><strong>De 2 a 4 meses:</strong> 4 tomas al día.</li>
<li><strong>De 4 a 6 meses:</strong> 3 tomas al día.</li>
<li><strong>A partir de los 6 meses:</strong> 2 o más tomas al día. Muchos gatos prefieren comer poco y a menudo toda su vida.</li>
</ul>
<p>Si le dejas pienso a libre disposición, pesa por la mañana la ración del día entera y no la rellenes: así sabrás cuánto come y evitarás que se pase. La comida húmeda no conviene dejarla fuera más de unas horas, sobre todo con calor.</p>
<h2>Cómo saber si la ración es la adecuada</h2>
<p>La fórmula da una media; cada gatito tiene su ritmo. Lo mejor es <strong>pesarlo cada semana o cada dos semanas</strong> con una báscula de cocina y comprobar que sigue ganando peso de forma constante. Al tocarle los costados deberías notar las costillas con una capa fina de grasa, sin que se vean. Si está redondo y sin cintura, reduce la ración un 10 %; si se le notan mucho los huesos o deja de ganar peso, coméntalo con tu veterinario.</p>
<p>La esterilización es un momento clave: después de la operación los gatos suelen necesitar menos energía y tienden a engordar, así que conviene revisar la ración con tu veterinario. Cuando termine de crecer (hacia los 12 meses en la mayoría de gatos y más tarde en razas grandes como el maine coon), pasa a la <a href="/cuanta-comida-dar-gato/">calculadora de comida para gatos adultos</a>. No olvides contar los premios con la <a href="/cuantos-premios-al-dia-perro-gato/">calculadora de premios</a> y asegúrate de que bebe lo suficiente con la <a href="/cuanta-agua-debe-beber-perro-gato/">calculadora de agua</a>, sobre todo si come mucho pienso seco.</p>
""",
    "faq": [
        ("¿Cuántos gramos de pienso come un gatito al día?", "Depende de su peso, de lo que le queda por crecer y de las calorías del pienso. Como referencia, un gatito de 2 kg que pesará unos 4 kg necesita unas 270 kcal al día, que con un pienso de gatito de 4000 kcal/kg son unos 67 g. Usa la calculadora con los datos de tu gatito y de su comida."),
        ("¿Es mejor pienso o comida húmeda para un gatito?", "Los dos pueden ser adecuados si son alimentos completos para gatitos. La comida húmeda aporta mucha agua, y combinar ambos es habitual. Lo importante es que la etiqueta diga que es un alimento completo para crecimiento o para todas las etapas de vida."),
        ("¿Hasta cuándo debe comer pienso de gatito?", "Hasta que alcance su tamaño adulto: hacia los 12 meses en la mayoría de gatos y algo más tarde en razas grandes como el maine coon. Tu veterinario te indicará el mejor momento, sobre todo si lo esterilizas antes."),
        ("¿Puedo darle leche de vaca a un gatito?", "No es recomendable: muchos gatos toleran mal la lactosa y puede provocarles diarrea. Si un gatito muy pequeño necesita leche, debe ser leche maternizada específica para gatitos y conviene que lo vea un veterinario."),
        ("Mi gatito siempre parece tener hambre, ¿le doy más?", "Los gatitos suelen tener mucho apetito porque crecen deprisa. Si gana peso de forma constante y tiene buena figura, la ración es correcta. Si pide mucho y no engorda, o tiene diarrea o tripa hinchada, consulta con tu veterinario."),
    ],
}
