PAGE = {
    "order": 0,
    "slug": "cuanto-cuesta-mantener-perro",
    "related": ["cuanto-pienso-dar-perro", "cuanto-pienso-dar-cachorro", "peso-ideal-perro", "edad-perro-anos-humanos", "cuanto-cuesta-mantener-gato"],
    "animal": "perro",
    "icon": "💶",
    "title": "¿Cuánto cuesta mantener un perro al mes? Calculadora de gastos",
    "desc": "Calcula cuánto te cuesta tener un perro al mes y al año: comida, veterinario, antiparasitarios, seguro, peluquería y más. Ajusta cada gasto a tu caso.",
    "h1": "¿Cuánto cuesta mantener un perro?",
    "card": "Calcula el gasto mensual y anual de tener perro.",
    "lead": "Elige el tamaño de tu perro y ajusta cada gasto a tu caso para saber cuánto cuesta al mes y al año.",
    "calc": """
<div class="field"><label>Tamaño del perro</label>
  <div class="seg" id="tam">
    <label><input type="radio" name="tam" value="p"><span>Pequeño</span></label>
    <label><input type="radio" name="tam" value="m" checked><span>Mediano</span></label>
    <label><input type="radio" name="tam" value="g"><span>Grande</span></label>
  </div></div>
<div class="row">
  <div class="field"><label for="comida">Comida (€/mes)</label><input id="comida" type="number" min="0" step="1" inputmode="numeric"></div>
  <div class="field"><label for="premios">Premios y snacks (€/mes)</label><input id="premios" type="number" min="0" step="1" inputmode="numeric"></div>
  <div class="field"><label for="para">Antiparasitarios (€/mes)</label><input id="para" type="number" min="0" step="1" inputmode="numeric"></div>
  <div class="field"><label for="vet">Veterinario y vacunas (€/año)</label><input id="vet" type="number" min="0" step="5" inputmode="numeric"></div>
  <div class="field"><label for="seguro">Seguro (€/año)</label><input id="seguro" type="number" min="0" step="5" inputmode="numeric"></div>
  <div class="field"><label for="pelu">Peluquería (€/año)</label><input id="pelu" type="number" min="0" step="5" inputmode="numeric"></div>
  <div class="field"><label for="acc">Juguetes, camas, correas (€/año)</label><input id="acc" type="number" min="0" step="5" inputmode="numeric"></div>
  <div class="field"><label for="otros">Otros: residencia, adiestrador… (€/año)</label><input id="otros" type="number" min="0" step="5" inputmode="numeric"></div>
</div>
<div class="result" aria-live="polite">
  <div class="big" id="r-mes">–</div>
  <div class="sub" id="r-ano"></div>
  <table id="r-tabla"></table>
</div>
<div class="tip" id="r-tip"></div>
<p class="note">Los valores que aparecen al elegir el tamaño son estimaciones orientativas para España. Cámbialos por lo que pagas tú para obtener tu cifra real.</p>
""",
    "js": r"""
const D={
 p:{comida:25,premios:8,para:12,vet:180,seguro:0,pelu:120,acc:80,otros:0},
 m:{comida:40,premios:10,para:15,vet:200,seguro:0,pelu:120,acc:100,otros:0},
 g:{comida:60,premios:12,para:20,vet:250,seguro:0,pelu:150,acc:120,otros:0}
};
const N={comida:'Comida',premios:'Premios',para:'Antiparasitarios',vet:'Veterinario y vacunas',seguro:'Seguro',pelu:'Peluquería',acc:'Juguetes y accesorios',otros:'Otros'};
const MES=['comida','premios','para'];
const eur=v=>Math.round(v).toLocaleString('es-ES')+' €';
function fill(){const t=document.querySelector('input[name=tam]:checked').value;for(const k in D[t])document.getElementById(k).value=D[t][k];calc();}
function calc(){
  let rows=[],anual=0;
  for(const k in N){const v=+document.getElementById(k).value||0;const a=MES.includes(k)?v*12:v;anual+=a;if(a>0)rows.push([N[k],a]);}
  rows.sort((x,y)=>y[1]-x[1]);
  document.getElementById('r-mes').textContent=eur(anual/12)+' al mes';
  document.getElementById('r-ano').textContent=eur(anual)+' al año · unos '+eur(anual*12)+' en 12 años de vida';
  document.getElementById('r-tabla').innerHTML=rows.map(r=>`<tr><td>${r[0]}</td><td>${eur(r[1]/12)}/mes</td></tr>`).join('');
  const top=rows[0]?rows[0][0]:'';
  const tips={'Comida':'La comida es tu mayor gasto. Comprar sacos grandes o suscribirte a envíos periódicos suele salir más barato por kilo.',
   'Peluquería':'La peluquería pesa mucho en tu presupuesto. Cortarle el pelo en casa con una máquina para mascotas se amortiza en pocas sesiones.',
   'Veterinario y vacunas':'El veterinario es tu mayor gasto. Un seguro o un plan de salud de clínica puede ayudarte a repartir el coste y evitar sustos.'};
  const tip=tips[top]||'Revisa cada partida: pequeños ahorros mensuales suman mucho a lo largo de la vida de tu perro.';
  document.getElementById('r-tip').textContent='💡 '+tip;
}
document.querySelectorAll('input[name=tam]').forEach(e=>e.addEventListener('change',fill));
document.querySelectorAll('input[type=number]').forEach(e=>e.addEventListener('input',calc));
fill();
""",
    "article": """
<h2>Los gastos de tener un perro, uno por uno</h2>
<h3>Comida</h3>
<p>Suele ser el gasto más alto y depende sobre todo del tamaño y de la calidad del pienso. Un perro grande puede comer tres o cuatro veces más que uno pequeño. Para saber cuánto pienso necesita el tuyo, usa nuestra <a href="/cuanto-pienso-dar-perro/">calculadora de ración de pienso</a>.</p>
<h3>Veterinario y vacunas</h3>
<p>Incluye la revisión anual, las vacunas obligatorias y recomendadas y algún imprevisto menor. El primer año es más caro por las vacunas de cachorro, el microchip y, si se hace, la esterilización.</p>
<h3>Antiparasitarios</h3>
<p>Pipetas, collares o pastillas contra pulgas, garrapatas y gusanos. Es un gasto pequeño pero constante durante todo el año.</p>
<h3>Seguro</h3>
<p>Un seguro de responsabilidad civil cubre los daños que tu perro pueda causar a otros. En España, la Ley de Bienestar Animal contempla este seguro como obligatorio para los perros; consulta la normativa vigente en tu comunidad. Los seguros de salud, que cubren veterinario, son opcionales.</p>
<h3>Peluquería</h3>
<p>Muy variable: hay razas que casi no la necesitan y otras que requieren un corte cada mes o dos.</p>
<h2>Gastos del primer año</h2>
<p>Al llegar un perro a casa hay gastos que solo se pagan una vez: cama, transportín, comederos, correa, microchip, primeras vacunas y esterilización. Súmalos en el campo "Otros" para ver el coste real del primer año.</p>
""",
    "faq": [
        ("¿Cuánto cuesta mantener un perro al mes en España?", "Depende mucho del tamaño y de los servicios que contrates, pero con nuestras estimaciones orientativas un perro mediano cuesta alrededor de 100 euros al mes contando veterinario, peluquería y accesorios. Usa la calculadora para obtener tu cifra."),
        ("¿Qué perro es más barato de mantener?", "Normalmente los perros pequeños de pelo corto: comen menos, los antiparasitarios y medicamentos son más baratos y casi no necesitan peluquería."),
        ("¿Cómo puedo ahorrar en los gastos de mi perro?", "Comprar pienso en sacos grandes, mantener a tu perro en su peso ideal, no saltarte la prevención (vacunas y antiparasitarios) y hacer en casa tareas como el cepillado o el corte de pelo."),
    ],
}
