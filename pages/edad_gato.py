PAGE = {
    "order": 10,
    "slug": "edad-gato-anos-humanos",
    "related": ["edad-perro-anos-humanos", "peso-ideal-gato", "cuanta-comida-dar-gato", "cuanto-cuesta-mantener-gato", "calculadora-embarazo-gata"],
    "animal": "gato",
    "icon": "🎂",
    "title": "Edad de un gato en años humanos: calculadora y tabla",
    "desc": "¿Cuántos años humanos tiene tu gato? Calcúlalo al momento y descubre en qué etapa de su vida está y qué cuidados necesita.",
    "h1": "Calculadora de edad de gato en años humanos",
    "card": "Convierte la edad de tu gato a años humanos.",
    "lead": "Introduce la edad de tu gato y descubre a cuántos años humanos equivale y qué cuidados necesita en su etapa actual.",
    "calc": """
<div class="row">
  <div class="field"><label for="anos">Edad del gato (años)</label>
    <input id="anos" type="number" min="0" max="30" step="1" value="4" inputmode="numeric"></div>
  <div class="field"><label for="meses">Meses extra</label>
    <input id="meses" type="number" min="0" max="11" step="1" value="0" inputmode="numeric"></div>
</div>
<div class="result" aria-live="polite">
  <div class="big" id="r-edad">–</div>
  <div class="sub" id="r-etapa"></div>
</div>
<p class="note">Estimación basada en la tabla de equivalencias de edad felina de uso habitual en veterinaria.</p>
""",
    "js": r"""
function humanos(y){
  if(y<=0) return 0;
  if(y<=1) return 15*y;
  if(y<=2) return 15+9*(y-1);
  return 24+4*(y-2);
}
function etapa(y){
  if(y<0.5) return 'Gatito';
  if(y<3) return 'Junior';
  if(y<7) return 'Adulto en plenitud';
  if(y<11) return 'Maduro';
  if(y<15) return 'Senior: revisiones veterinarias cada 6 meses';
  return 'Geriátrico: necesita cuidados y revisiones frecuentes';
}
function calc(){
  const y=(+document.getElementById('anos').value||0)+(+document.getElementById('meses').value||0)/12;
  document.getElementById('r-edad').textContent=Math.round(humanos(y))+' años humanos';
  document.getElementById('r-etapa').textContent='Etapa: '+etapa(y);
}
document.querySelectorAll('input').forEach(e=>e.addEventListener('input',calc));calc();
""",
    "article": """
<h2>Cómo se calcula la edad de un gato</h2>
<p>Los gatos crecen muy deprisa: con un año equivalen a una persona de unos 15 años y con dos años a unos 24. A partir de ahí, cada año de gato suma aproximadamente cuatro años humanos.</p>
<table>
<tr><th>Edad del gato</th><th>Años humanos</th><th>Etapa</th></tr>
<tr><td>6 meses</td><td>≈ 8</td><td>Gatito</td></tr>
<tr><td>1 año</td><td>15</td><td>Junior</td></tr>
<tr><td>2 años</td><td>24</td><td>Junior</td></tr>
<tr><td>5 años</td><td>36</td><td>Adulto</td></tr>
<tr><td>8 años</td><td>48</td><td>Maduro</td></tr>
<tr><td>12 años</td><td>64</td><td>Senior</td></tr>
<tr><td>15 años</td><td>76</td><td>Geriátrico</td></tr>
<tr><td>18 años</td><td>88</td><td>Geriátrico</td></tr>
</table>
<h2>Cuidados según la edad</h2>
<ul>
<li><strong>Gatito y junior:</strong> vacunas, desparasitación, esterilización y mucho juego.</li>
<li><strong>Adulto:</strong> revisión anual, control del peso y agua siempre fresca (las fuentes ayudan a que beban más).</li>
<li><strong>Senior y geriátrico:</strong> revisiones cada 6 meses, vigilar riñones, dientes y movilidad.</li>
</ul>
""",
    "faq": [
        ("¿Cuántos años humanos tiene un gato de 1 año?", "Unos 15 años humanos. El primer año es cuando más rápido maduran."),
        ("¿Cuánto vive un gato?", "Un gato de interior bien cuidado suele vivir entre 12 y 18 años, y algunos superan los 20."),
        ("¿A qué edad es senior un gato?", "Se suele considerar senior a partir de los 11 años, y geriátrico a partir de los 15."),
    ],
}
