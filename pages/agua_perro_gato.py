PAGE = {
    "order": 5,
    "slug": "cuanta-agua-debe-beber-perro-gato",
    "related": ["cuanto-pienso-dar-perro", "cuanta-comida-dar-gato", "cuantos-premios-al-dia-perro-gato", "peso-ideal-perro", "peso-ideal-gato"],
    "animal": "ambos",
    "icon": "💧",
    "title": "¿Cuánta agua debe beber mi perro o mi gato al día? Calculadora",
    "desc": "Calcula cuánta agua necesita tu perro o tu gato al día según su peso, su etapa y el tipo de comida (pienso o húmeda), y cuándo beber mucho puede ser señal de alarma.",
    "h1": "Calculadora de cuánta agua debe beber un perro o un gato",
    "card": "Mililitros de agua al día según peso y tipo de comida.",
    "lead": "Calcula cuánta agua necesita tu mascota al día y qué parte debería beber del cuenco, teniendo en cuenta el agua que ya aporta la comida húmeda.",
    "calc": """
<div class="field"><label for="animal">Animal</label>
  <select id="animal">
    <option value="perro" selected>Perro</option>
    <option value="gato">Gato</option>
  </select></div>
<div class="field"><label for="peso">Peso (kg)</label>
  <input id="peso" type="number" min="0.3" max="100" step="0.1" value="20" inputmode="decimal">
  <div class="hint">Si tiene sobrepeso, usa su peso ideal.</div></div>
<div class="field"><label for="etapa">Etapa</label>
  <select id="etapa"></select></div>
<div class="field"><label for="hum">¿Qué come?</label>
  <select id="hum">
    <option value="0" selected>Solo pienso seco</option>
    <option value="0.25">Pienso y un poco de húmedo (¼ de las calorías)</option>
    <option value="0.5">Mitad pienso, mitad húmedo</option>
    <option value="1">Solo comida húmeda</option>
  </select></div>
<div class="result" aria-live="polite">
  <div class="big" id="r-beber">–</div>
  <table>
    <tr><td>Necesidad total de agua al día</td><td id="r-total"></td></tr>
    <tr><td>Agua que aporta la comida</td><td id="r-comida"></td></tr>
    <tr><td>Equivale a</td><td id="r-vasos"></td></tr>
  </table>
</div>
<div class="tip" id="r-tip"></div>
<p class="note">Estimación basada en la regla veterinaria de que un perro o gato necesita aproximadamente 1 ml de agua por cada kcal que gasta al día (energía en reposo 70 × peso<sup>0,75</sup> por un factor según la etapa). Se supone un 10 % de humedad en el pienso seco y un 78 % en la comida húmeda. Es una cifra orientativa: <strong>nunca limites el agua</strong> y consulta a tu veterinario si notas cambios.</p>
""",
    "js": r"""
const ETAPAS={
  perro:[['3.0','Cachorro de menos de 4 meses'],['2.0','Cachorro de 4 meses a adulto'],['1.6','Adulto esterilizado',1],['1.8','Adulto sin esterilizar'],['1.3','Adulto poco activo o senior'],['2.5','Muy activo (deporte, trabajo)']],
  gato:[['2.5','Gatito (hasta 12 meses)'],['1.2','Adulto esterilizado',1],['1.4','Adulto sin esterilizar'],['1.0','Adulto de interior poco activo'],['1.1','Senior (más de 11 años)']]
};
const $=id=>document.getElementById(id);
function fillEtapas(){
  const a=$('animal').value;
  $('etapa').innerHTML=ETAPAS[a].map(e=>`<option value="${e[0]}"${e[2]?' selected':''}>${e[1]}</option>`).join('');
}
function calc(){
  const a=$('animal').value;
  const kg=+$('peso').value||0;
  const f=+$('etapa').value;
  const h=+$('hum').value;
  const total=70*Math.pow(kg,0.75)*f;              // ml/día ≈ kcal/día
  const kSeco=a==='gato'?3800:3600, kHum=1000;      // kcal por kg de alimento
  const gSeco=total*(1-h)/kSeco*1000, gHum=total*h/kHum*1000;
  const comida=gSeco*0.10+gHum*0.78;
  const beber=Math.max(0,total-comida);
  const fmt=v=>v>=1000?(v/1000).toFixed(2).replace('.',',')+' litros':Math.round(v)+' ml';
  $('r-beber').textContent='Debería beber ≈ '+fmt(beber)+' al día';
  $('r-total').textContent=fmt(total)+(kg>0?' ('+Math.round(total/kg)+' ml por kg)':'');
  $('r-comida').textContent=fmt(comida);
  $('r-vasos').textContent=(beber/250).toFixed(1).replace('.',',')+' vasos de 250 ml';
  let tip;
  if(a==='perro') tip='Con calor o tras hacer ejercicio beberá bastante más. Como referencia veterinaria, si un perro bebe de forma habitual más de unos 100 ml por kilo al día (≈ '+fmt(kg*100)+' en tu caso), llévalo al veterinario.';
  else tip=h<0.5?'Muchos gatos beben menos de lo que necesitan. Una fuente de agua, varios cuencos repartidos por casa o añadir comida húmeda les ayuda a hidratarse.':'Con tanta comida húmeda es normal que tu gato apenas beba del cuenco: la mayor parte del agua ya la toma con la comida.';
  $('r-tip').textContent='💡 '+tip;
}
$('animal').addEventListener('input',()=>{fillEtapas();$('peso').value=$('animal').value==='gato'?4:20;calc();});
document.querySelectorAll('input,select').forEach(e=>{if(e.id!=='animal')e.addEventListener('input',calc);});
fillEtapas();calc();
""",
    "article": """
<h2>¿Cuánta agua bebe un perro o un gato al día?</h2>
<p>En nutrición veterinaria se usa una regla sencilla: un perro o un gato sano necesita aproximadamente <strong>1 ml de agua por cada kilocaloría</strong> que gasta al día. Por eso la cantidad no crece en línea recta con el peso: un perro pequeño necesita proporcionalmente más agua por kilo que uno grande. En la práctica, la mayoría de perros adultos quedan entre unos 40 y 70 ml por kilo al día.</p>
<p>Ese total no sale solo del cuenco. Una parte llega con la comida: el pienso seco apenas tiene un 10 % de agua, pero la comida húmeda ronda el 75-80 %. Por eso un gato que come solo latas o sobres puede pasarse el día casi sin beber y estar perfectamente hidratado.</p>
<table>
<tr><th>Perro adulto esterilizado, solo pienso</th><th>Necesidad total</th><th>Del cuenco (aprox.)</th></tr>
<tr><td>5 kg</td><td>≈ 375 ml</td><td>≈ 365 ml</td></tr>
<tr><td>10 kg</td><td>≈ 630 ml</td><td>≈ 610 ml</td></tr>
<tr><td>20 kg</td><td>≈ 1,06 litros</td><td>≈ 1,03 litros</td></tr>
<tr><td>30 kg</td><td>≈ 1,44 litros</td><td>≈ 1,40 litros</td></tr>
<tr><td>40 kg</td><td>≈ 1,78 litros</td><td>≈ 1,73 litros</td></tr>
</table>
<table>
<tr><th>Gato adulto esterilizado</th><th>Necesidad total</th><th>Del cuenco con solo pienso</th><th>Del cuenco con mitad húmedo</th></tr>
<tr><td>3 kg</td><td>≈ 190 ml</td><td>≈ 185 ml</td><td>≈ 115 ml</td></tr>
<tr><td>4 kg</td><td>≈ 240 ml</td><td>≈ 230 ml</td><td>≈ 140 ml</td></tr>
<tr><td>5 kg</td><td>≈ 280 ml</td><td>≈ 275 ml</td><td>≈ 170 ml</td></tr>
</table>
<p>Son cifras orientativas. Cada animal es distinto y lo que de verdad importa es conocer lo que bebe normalmente el tuyo, para darte cuenta si cambia.</p>
<h2>Qué hace que beba más (o menos)</h2>
<ul>
<li><strong>Calor:</strong> en verano un perro puede necesitar mucha más agua, sobre todo si jadea.</li>
<li><strong>Ejercicio:</strong> tras un paseo largo o una sesión de juego, ofrécele agua.</li>
<li><strong>Tipo de comida:</strong> con pienso seco bebe más; con comida húmeda, menos.</li>
<li><strong>Edad y etapa:</strong> cachorros, gatitos y hembras gestantes o lactantes necesitan más.</li>
<li><strong>Gatos:</strong> descienden de animales del desierto y suelen beber poco. Muchos prefieren el agua en movimiento, cuencos anchos o lejos de la comida.</li>
</ul>
<h2>Cuándo beber mucho es una señal de alarma</h2>
<p>Beber mucho más de lo habitual (y orinar más) puede ser síntoma de problemas como enfermedad renal, diabetes o alteraciones hormonales. Como referencia, en perros se considera excesivo beber de forma continuada más de unos 100 ml por kilo al día. En gatos el umbral es más bajo, así que cualquier aumento claro y mantenido merece una consulta. También es motivo de visita lo contrario: que deje de beber, sobre todo si además no come o vomita. No intentes diagnosticarlo en casa: anota cuánto bebe y cuéntaselo a tu veterinario.</p>
<h2>Cómo medir cuánta agua bebe tu mascota</h2>
<ol>
<li>Llena el cuenco con una cantidad conocida (por ejemplo, 1 litro medido con una jarra).</li>
<li>Al día siguiente, a la misma hora, mide lo que queda y réstalo.</li>
<li>Si hay varios animales o el agua se evapora mucho, deja un cuenco igual fuera de su alcance para comparar.</li>
<li>Repite dos o tres días y haz la media.</li>
</ol>
<p>Para saber cuánta comida darle, usa la <a href="/cuanto-pienso-dar-perro/">calculadora de pienso para perros</a> o la <a href="/cuanta-comida-dar-gato/">calculadora de comida para gatos</a>. Y si dudas de si está en su peso, prueba la <a href="/peso-ideal-perro/">calculadora de peso ideal del perro</a> o la <a href="/peso-ideal-gato/">del gato</a>.</p>
""",
    "faq": [
        ("¿Cuánta agua debe beber un perro de 10 kg?", "Un perro adulto de 10 kg que come pienso seco necesita alrededor de 600-650 ml de agua al día, algo más con calor o ejercicio."),
        ("¿Cuánta agua debe beber un gato al día?", "Un gato adulto de 4 kg necesita en total unos 240 ml de agua al día. Si come comida húmeda, gran parte de esa agua ya la toma con la comida y beberá mucho menos del cuenco."),
        ("¿Es normal que mi gato casi no beba?", "Si come sobre todo comida húmeda, sí puede ser normal. Si come solo pienso y apenas bebe, o deja de beber de repente, consulta con tu veterinario."),
        ("¿Debo limitar el agua a mi perro?", "No. Un perro o gato sano debe tener siempre agua fresca y limpia a su disposición. Solo tu veterinario puede indicar lo contrario en casos concretos."),
    ],
}
