PAGE = {
    "order": 4,
    "slug": "calculadora-embarazo-perra",
    "related": ["cuanto-pienso-dar-cachorro", "peso-adulto-cachorro", "calculadora-embarazo-gata", "edad-perro-anos-humanos", "cuanto-cuesta-mantener-perro"],
    "animal": "perro",
    "icon": "🍼",
    "title": "Calculadora de embarazo de perra: fecha probable de parto",
    "desc": "Calcula la fecha probable de parto de tu perra a partir del día de la monta, con el calendario semana a semana de la gestación.",
    "h1": "Calculadora de embarazo de perra",
    "card": "Fecha probable de parto y calendario de la gestación.",
    "lead": "Introduce la fecha de la monta y te diremos cuándo es más probable que nazcan los cachorros y qué esperar cada semana.",
    "calc": """
<div class="field"><label for="f">Fecha de la monta</label>
  <input id="f" type="date">
  <div class="hint">Si hubo varias montas, pon la primera.</div></div>
<div class="result" aria-live="polite">
  <div class="big" id="r-fecha">–</div>
  <div class="sub" id="r-sub"></div>
  <table id="r-tabla"></table>
</div>
<p class="note">La gestación de la perra dura unos 63 días desde la ovulación. Como la monta no siempre coincide con la ovulación, el parto puede adelantarse o retrasarse varios días. Tu veterinario puede afinar la fecha con una ecografía o análisis hormonales.</p>
""",
    "js": r"""
const el=document.getElementById('f');
const hoy=new Date();hoy.setHours(12,0,0,0);
const ini=new Date(hoy);ini.setDate(ini.getDate()-30);
const iso=d=>d.getFullYear()+'-'+String(d.getMonth()+1).padStart(2,'0')+'-'+String(d.getDate()).padStart(2,'0');
el.value=iso(ini);
const fmt=d=>d.toLocaleDateString('es-ES',{day:'numeric',month:'long',year:'numeric'});
const add=(d,n)=>{const x=new Date(d);x.setDate(x.getDate()+n);return x;};
function calc(){
  if(!el.value) return;
  const [y,m,d]=el.value.split('-').map(Number);const m0=new Date(y,m-1,d,12);
  const dia=Math.round((hoy-m0)/864e5);
  document.getElementById('r-fecha').textContent=fmt(add(m0,63));
  document.getElementById('r-sub').textContent='Fecha probable de parto (rango normal: del '+fmt(add(m0,58))+' al '+fmt(add(m0,68))+').'+(dia>=0&&dia<=70?' Hoy es el día '+dia+' de gestación.':'');
  const hitos=[[25,'Desde aquí, la ecografía puede confirmar el embarazo'],[35,'El aumento de apetito y de barriga empieza a notarse'],[45,'Una radiografía permite contar los cachorros'],[56,'Prepara la paridera en un sitio tranquilo'],[58,'Empieza a tomarle la temperatura: suele bajar antes del parto']];
  document.getElementById('r-tabla').innerHTML=hitos.map(h=>`<tr><td>${h[1]}</td><td>${add(m0,h[0]).toLocaleDateString('es-ES',{day:'numeric',month:'short'})}</td></tr>`).join('');
}
el.addEventListener('input',calc);calc();
""",
    "article": """
<h2>¿Cuánto dura el embarazo de una perra?</h2>
<p>La gestación de la perra dura alrededor de <strong>63 días</strong>, es decir, unas 9 semanas. Contando desde la monta, lo normal es que el parto llegue entre los días 58 y 68, porque los espermatozoides pueden sobrevivir varios días esperando a la ovulación.</p>
<h2>El embarazo semana a semana</h2>
<table>
<tr><th>Semana</th><th>Qué pasa</th></tr>
<tr><td>1-3</td><td>Fecundación e implantación. Casi no hay cambios visibles.</td></tr>
<tr><td>4</td><td>El veterinario ya puede confirmar el embarazo con una ecografía.</td></tr>
<tr><td>5-6</td><td>La barriga crece, las mamas aumentan y suele comer más.</td></tr>
<tr><td>7</td><td>Desde el día 45, la radiografía permite contar los cachorros.</td></tr>
<tr><td>8</td><td>Busca un rincón para hacer el nido. Prepara la paridera.</td></tr>
<tr><td>9</td><td>Parto. La temperatura suele bajar en las horas previas.</td></tr>
</table>
<h2>Alimentación durante el embarazo</h2>
<p>Durante las primeras semanas puede seguir con su ración normal. En el último tercio de la gestación sus necesidades aumentan, y muchos veterinarios recomiendan cambiar poco a poco a un pienso de cachorro, más energético. Consulta con tu veterinario la cantidad adecuada.</p>
<h2>Cuándo llamar al veterinario</h2>
<p>Contacta con tu veterinario si la perra empuja con fuerza durante más de media hora sin que salga ningún cachorro, si pasan varias horas entre cachorros, si hay sangrado abundante o flujo de color verde oscuro antes del primer cachorro, o si se pasa claramente de fecha.</p>
<p>¿Estás pensando en los gastos de los cachorros? Mira la <a href="/cuanto-cuesta-mantener-perro/">calculadora de lo que cuesta un perro</a>.</p>
""",
    "faq": [
        ("¿Cuántos días está preñada una perra?", "Unos 63 días desde la ovulación. Contando desde la monta, el parto suele llegar entre los días 58 y 68."),
        ("¿Cuándo se puede saber si una perra está preñada?", "Con una ecografía, a partir de unos 25 días después de la monta. Los cambios físicos suelen notarse a partir de la quinta semana."),
        ("¿Cómo saber cuántos cachorros va a tener?", "La forma más fiable es una radiografía a partir del día 45 de gestación, cuando los huesos de los cachorros ya se ven."),
    ],
}
