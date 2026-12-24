PAGE = {
    "order": 1,
    "slug": "edad-perro-anos-humanos",
    "related": ["edad-gato-anos-humanos", "peso-ideal-perro", "cuanto-pienso-dar-perro", "peso-adulto-cachorro", "calculadora-embarazo-perra"],
    "animal": "perro",
    "icon": "🎂",
    "title": "Edad de un perro en años humanos: calculadora según su tamaño",
    "desc": "Calcula cuántos años humanos tiene tu perro según su edad y tamaño. Olvida la regla de multiplicar por 7: te explicamos por qué no funciona.",
    "h1": "Calculadora de edad de perro en años humanos",
    "card": "Descubre la edad real de tu perro según su tamaño.",
    "lead": "Introduce la edad de tu perro y su tamaño para saber a cuántos años humanos equivale y en qué etapa de su vida está.",
    "calc": """
<div class="row">
  <div class="field"><label for="anos">Edad del perro (años)</label>
    <input id="anos" type="number" min="0" max="25" step="1" value="5" inputmode="numeric"></div>
  <div class="field"><label for="meses">Meses extra</label>
    <input id="meses" type="number" min="0" max="11" step="1" value="0" inputmode="numeric"></div>
</div>
<div class="field"><label for="tam">Tamaño de adulto</label>
  <select id="tam">
    <option value="p">Pequeño (menos de 10 kg)</option>
    <option value="m" selected>Mediano (10–25 kg)</option>
    <option value="g">Grande (25–45 kg)</option>
    <option value="x">Gigante (más de 45 kg)</option>
  </select></div>
<div class="result" aria-live="polite">
  <div class="big" id="r-edad">–</div>
  <div class="sub" id="r-etapa"></div>
</div>
<p class="note">Estimación basada en las tablas de equivalencia por tamaño de uso habitual en veterinaria.</p>
""",
    "js": r"""
const inc={p:4,m:5,g:6,x:7};
function humanos(y,t){
  if(y<=0) return 0;
  if(y<=1) return 15*y;
  if(y<=2) return 15+9*(y-1);
  return 24+inc[t]*(y-2);
}
function etapa(y,t){
  const sen={p:10,m:8,g:7,x:6}[t];
  if(y<1) return 'Cachorro';
  if(y<3) return 'Adulto joven';
  if(y<sen) return 'Adulto';
  return 'Senior: conviene hacer revisiones veterinarias más a menudo';
}
function calc(){
  const y=(+document.getElementById('anos').value||0)+(+document.getElementById('meses').value||0)/12;
  const t=document.getElementById('tam').value;
  const h=Math.round(humanos(y,t));
  document.getElementById('r-edad').textContent=h+' años humanos';
  document.getElementById('r-etapa').textContent='Etapa: '+etapa(y,t);
}
document.querySelectorAll('input,select').forEach(e=>e.addEventListener('input',calc));calc();
""",
    "article": """
<h2>¿Por qué no sirve multiplicar por 7?</h2>
<p>La regla de "un año de perro son siete humanos" es un mito muy extendido. Los perros maduran muy rápido al principio: con un año ya son adultos, igual que una persona de unos 15 años. Después el envejecimiento se ralentiza, y a partir de ahí depende mucho del tamaño.</p>
<h2>El tamaño cambia todo</h2>
<p>Los perros grandes y gigantes envejecen más rápido que los pequeños. Un chihuahua de 10 años puede estar en plena forma, mientras que un gran danés de esa edad ya es un perro anciano.</p>
<table>
<tr><th>Edad del perro</th><th>Pequeño</th><th>Mediano</th><th>Grande</th><th>Gigante</th></tr>
<tr><td>1 año</td><td>15</td><td>15</td><td>15</td><td>15</td></tr>
<tr><td>2 años</td><td>24</td><td>24</td><td>24</td><td>24</td></tr>
<tr><td>5 años</td><td>36</td><td>39</td><td>42</td><td>45</td></tr>
<tr><td>8 años</td><td>48</td><td>54</td><td>60</td><td>66</td></tr>
<tr><td>10 años</td><td>56</td><td>64</td><td>72</td><td>80</td></tr>
<tr><td>12 años</td><td>64</td><td>74</td><td>84</td><td>94</td></tr>
<tr><td>15 años</td><td>76</td><td>89</td><td>102</td><td>–</td></tr>
</table>
<h2>Cuidados según la etapa</h2>
<ul>
<li><strong>Cachorro:</strong> vacunas, desparasitación, socialización y pienso específico de crecimiento.</li>
<li><strong>Adulto:</strong> una revisión veterinaria al año, ejercicio diario y controlar el peso.</li>
<li><strong>Senior:</strong> revisiones cada 6 meses, pienso senior y atención a articulaciones, dientes y vista.</li>
</ul>
""",
    "faq": [
        ("¿Cuántos años humanos tiene un perro de 1 año?", "Aproximadamente 15 años humanos, sea cual sea su tamaño. Es la etapa de maduración más rápida."),
        ("¿A qué edad se considera viejo a un perro?", "Depende del tamaño: los perros gigantes suelen ser senior hacia los 6 años, los grandes hacia los 7, los medianos hacia los 8 y los pequeños hacia los 10."),
        ("¿Los perros pequeños viven más?", "En general sí. Los perros pequeños suelen vivir más años que los grandes y gigantes."),
    ],
}
