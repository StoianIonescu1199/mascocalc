PAGE = {
    "order": 11,
    "slug": "cuanto-cuesta-mantener-gato",
    "related": ["cuanta-comida-dar-gato", "peso-ideal-gato", "edad-gato-anos-humanos", "cuanto-cuesta-mantener-perro", "cuanta-agua-debe-beber-perro-gato"],
    "animal": "gato",
    "icon": "💶",
    "title": "¿Cuánto cuesta mantener un gato al mes? Calculadora de gastos",
    "desc": "Calcula cuánto cuesta tener un gato al mes y al año: comida, arena, veterinario, antiparasitarios y accesorios. Ajusta cada gasto a tu caso.",
    "h1": "¿Cuánto cuesta mantener un gato?",
    "card": "Calcula el gasto mensual y anual de tener gato.",
    "lead": "Ajusta cada gasto a tu caso para saber cuánto cuesta tu gato al mes y al año.",
    "calc": """
<div class="field"><label>Tipo de comida</label>
  <div class="seg">
    <label><input type="radio" name="tipo" value="seco" checked><span>Pienso seco</span></label>
    <label><input type="radio" name="tipo" value="mixto"><span>Seco + húmedo</span></label>
    <label><input type="radio" name="tipo" value="humedo"><span>Solo húmedo</span></label>
  </div></div>
<div class="row">
  <div class="field"><label for="comida">Comida (€/mes)</label><input id="comida" type="number" min="0" step="1" inputmode="numeric"></div>
  <div class="field"><label for="arena">Arena (€/mes)</label><input id="arena" type="number" min="0" step="1" inputmode="numeric"></div>
  <div class="field"><label for="para">Antiparasitarios (€/mes)</label><input id="para" type="number" min="0" step="1" inputmode="numeric"></div>
  <div class="field"><label for="premios">Premios (€/mes)</label><input id="premios" type="number" min="0" step="1" inputmode="numeric"></div>
  <div class="field"><label for="vet">Veterinario y vacunas (€/año)</label><input id="vet" type="number" min="0" step="5" inputmode="numeric"></div>
  <div class="field"><label for="acc">Rascadores, juguetes, camas (€/año)</label><input id="acc" type="number" min="0" step="5" inputmode="numeric"></div>
  <div class="field"><label for="seguro">Seguro (€/año)</label><input id="seguro" type="number" min="0" step="5" inputmode="numeric"></div>
  <div class="field"><label for="otros">Otros: residencia, cuidador… (€/año)</label><input id="otros" type="number" min="0" step="5" inputmode="numeric"></div>
</div>
<div class="result" aria-live="polite">
  <div class="big" id="r-mes">–</div>
  <div class="sub" id="r-ano"></div>
  <table id="r-tabla"></table>
</div>
<p class="note">Los valores iniciales son estimaciones orientativas para España. Cámbialos por lo que pagas tú para obtener tu cifra real.</p>
""",
    "js": r"""
const C={seco:20,mixto:35,humedo:55};
const BASE={arena:12,para:8,premios:5,vet:150,acc:60,seguro:0,otros:0};
const N={comida:'Comida',arena:'Arena',para:'Antiparasitarios',premios:'Premios',vet:'Veterinario y vacunas',acc:'Accesorios',seguro:'Seguro',otros:'Otros'};
const MES=['comida','arena','para','premios'];
const eur=v=>Math.round(v).toLocaleString('es-ES')+' €';
function fill(first){const t=document.querySelector('input[name=tipo]:checked').value;document.getElementById('comida').value=C[t];if(first)for(const k in BASE)document.getElementById(k).value=BASE[k];calc();}
function calc(){
  let rows=[],anual=0;
  for(const k in N){const v=+document.getElementById(k).value||0;const a=MES.includes(k)?v*12:v;anual+=a;if(a>0)rows.push([N[k],a]);}
  rows.sort((x,y)=>y[1]-x[1]);
  document.getElementById('r-mes').textContent=eur(anual/12)+' al mes';
  document.getElementById('r-ano').textContent=eur(anual)+' al año · unos '+eur(anual*15)+' en 15 años de vida';
  document.getElementById('r-tabla').innerHTML=rows.map(r=>`<tr><td>${r[0]}</td><td>${eur(r[1]/12)}/mes</td></tr>`).join('');
}
document.querySelectorAll('input[name=tipo]').forEach(e=>e.addEventListener('change',()=>fill(false)));
document.querySelectorAll('input[type=number]').forEach(e=>e.addEventListener('input',calc));
fill(true);
""",
    "article": """
<h2>Los gastos de tener un gato</h2>
<h3>Comida</h3>
<p>La comida húmeda es más cara que el pienso seco, pero aporta agua, algo importante en los gatos porque suelen beber poco. Muchos dueños combinan ambas.</p>
<h3>Arena</h3>
<p>Es un gasto fijo que muchos olvidan. Las arenas aglomerantes o de sílice duran más que las básicas, así que a veces salen más baratas al mes aunque el paquete cueste más.</p>
<h3>Veterinario</h3>
<p>Revisión anual y vacunas. El primer año suma además la esterilización, el microchip y las vacunas de gatito. A partir de los 11 años conviene hacer revisiones cada 6 meses (consulta nuestra <a href="/edad-gato-anos-humanos/">calculadora de edad de gato</a>).</p>
<h3>Accesorios</h3>
<p>Rascador, cama, transportín, comederos y juguetes. Un buen rascador protege tus muebles y dura años.</p>
""",
    "faq": [
        ("¿Es más barato un gato que un perro?", "Por lo general sí: un gato come menos, no necesita paseos, peluquería ni guardería, y muchos de sus gastos son menores. El gasto propio del gato es la arena."),
        ("¿Cuánto cuesta un gato el primer año?", "El primer año es el más caro porque incluye vacunas de gatito, microchip, esterilización y todos los accesorios iniciales. Súmalos en el campo 'Otros' para calcularlo."),
    ],
}
