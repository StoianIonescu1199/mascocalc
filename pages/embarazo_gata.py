PAGE = {
    "order": 13,
    "slug": "calculadora-embarazo-gata",
    "related": ["cuanta-comida-dar-gato", "edad-gato-anos-humanos", "calculadora-embarazo-perra", "cuanto-cuesta-mantener-gato", "peso-ideal-gato"],
    "animal": "gato",
    "icon": "🍼",
    "title": "Calculadora de embarazo de gata: fecha probable de parto",
    "desc": "Calcula cuándo dará a luz tu gata a partir de la fecha del cruce, con el calendario de la gestación y las señales del parto.",
    "h1": "Calculadora de embarazo de gata",
    "card": "Cuándo nacerán los gatitos y qué esperar cada semana.",
    "lead": "Introduce la fecha del cruce y te diremos cuándo es más probable que nazcan los gatitos.",
    "calc": """
<div class="field"><label for="f">Fecha del cruce</label>
  <input id="f" type="date">
  <div class="hint">Si no la sabes con seguridad, pon la fecha aproximada en que estuvo en celo.</div></div>
<div class="result" aria-live="polite">
  <div class="big" id="r-fecha">–</div>
  <div class="sub" id="r-sub"></div>
  <table id="r-tabla"></table>
</div>
<p class="note">La gestación de la gata dura de media unos 65 días, aunque es normal que varíe varios días. El veterinario puede confirmar el embarazo y calcular mejor la fecha con una ecografía.</p>
""",
    "js": r"""
const el=document.getElementById('f');
const hoy=new Date();hoy.setHours(12,0,0,0);
const ini=new Date(hoy);ini.setDate(ini.getDate()-25);
const iso=d=>d.getFullYear()+'-'+String(d.getMonth()+1).padStart(2,'0')+'-'+String(d.getDate()).padStart(2,'0');
el.value=iso(ini);
const fmt=d=>d.toLocaleDateString('es-ES',{day:'numeric',month:'long',year:'numeric'});
const add=(d,n)=>{const x=new Date(d);x.setDate(x.getDate()+n);return x;};
function calc(){
  if(!el.value) return;
  const [y,m,d]=el.value.split('-').map(Number);const m0=new Date(y,m-1,d,12);
  const dia=Math.round((hoy-m0)/864e5);
  document.getElementById('r-fecha').textContent=fmt(add(m0,65));
  document.getElementById('r-sub').textContent='Fecha probable de parto (rango habitual: del '+fmt(add(m0,61))+' al '+fmt(add(m0,69))+').'+(dia>=0&&dia<=72?' Hoy es el día '+dia+' de gestación.':'');
  const hitos=[[18,'Los pezones se ponen más rosados y grandes'],[21,'La ecografía puede confirmar el embarazo'],[35,'La barriga empieza a notarse claramente'],[45,'Una radiografía permite contar los gatitos'],[58,'Prepárale un nido tranquilo (una caja con mantas)']];
  document.getElementById('r-tabla').innerHTML=hitos.map(h=>`<tr><td>${h[1]}</td><td>${add(m0,h[0]).toLocaleDateString('es-ES',{day:'numeric',month:'short'})}</td></tr>`).join('');
}
el.addEventListener('input',calc);calc();
""",
    "article": """
<h2>¿Cuánto dura el embarazo de una gata?</h2>
<p>La gestación de la gata dura de media unos <strong>65 días</strong>, algo más de nueve semanas. Es normal que el parto se adelante o se retrase unos días, sobre todo porque muchas veces no se conoce la fecha exacta del cruce.</p>
<h2>Señales de que tu gata está embarazada</h2>
<ul>
<li><strong>Pezones rosados:</strong> hacia la tercera semana se vuelven más rosados y grandes. Es una de las primeras señales.</li>
<li><strong>Más apetito</strong> y aumento de peso progresivo.</li>
<li><strong>Barriga redondeada</strong> a partir de la quinta semana.</li>
<li><strong>Comportamiento:</strong> más cariñosa o más tranquila, y al final busca un sitio escondido para el nido.</li>
</ul>
<h2>Semana a semana</h2>
<table>
<tr><th>Semana</th><th>Qué pasa</th></tr>
<tr><td>1-2</td><td>Fecundación e implantación, sin cambios visibles.</td></tr>
<tr><td>3</td><td>Pezones rosados; el veterinario puede confirmar con ecografía.</td></tr>
<tr><td>4-6</td><td>Los gatitos crecen deprisa y la barriga se nota.</td></tr>
<tr><td>7</td><td>Con radiografía se pueden contar los gatitos.</td></tr>
<tr><td>8-9</td><td>Busca nido, está inquieta y prepara el parto.</td></tr>
</table>
<h2>Cuidados durante el embarazo</h2>
<p>Una gata gestante necesita más energía, sobre todo en la segunda mitad. Muchos veterinarios recomiendan pasar a una comida de gatito, más nutritiva, y mantenerla durante la lactancia. Para saber cuánto come normalmente, usa la <a href="/cuanta-comida-dar-gato/">calculadora de comida para gatos</a> y consulta los ajustes con tu veterinario.</p>
<p>Avisa al veterinario si pasa mucho tiempo empujando sin que salga ningún gatito, si hay sangrado abundante o si la gata parece muy decaída.</p>
""",
    "faq": [
        ("¿Cuántos días dura el embarazo de una gata?", "De media unos 65 días, aunque es normal que el parto llegue unos días antes o después."),
        ("¿Cuántos gatitos suele tener una gata?", "Lo más habitual son camadas de 3 a 5 gatitos, aunque puede variar bastante. Las gatas primerizas suelen tener menos."),
        ("¿Cuándo se nota que una gata está preñada?", "Los pezones rosados suelen aparecer hacia la tercera semana y la barriga empieza a notarse a partir de la quinta."),
    ],
}
