PAGE = {
    "order": 15,
    "slug": "cuantos-areneros-necesita-gato",
    "related": ["cuanta-comida-dar-gato", "cuanta-agua-debe-beber-perro-gato", "peso-ideal-gato", "cuanto-cuesta-mantener-gato", "tamano-transportin-perro-gato"],
    "animal": "gato",
    "icon": "🪣",
    "title": "¿Cuántos areneros necesita mi gato y de qué tamaño? Calculadora",
    "desc": "Calcula cuántos areneros necesitas según el número de gatos, el tamaño mínimo del arenero según lo que mide tu gato y cuántos litros de arena hacen falta para llenarlo.",
    "h1": "Calculadora de areneros para gatos: cuántos, de qué tamaño y cuánta arena",
    "card": "Número de areneros, tamaño mínimo y litros de arena para llenarlos.",
    "lead": "Indica cuántos gatos tienes y cuánto mide el más grande. Te diremos cuántos areneros conviene tener según las guías veterinarias de medicina felina, qué largo mínimo deberían tener y cuántos litros de arena necesitas para llenar los tuyos.",
    "calc": """
<div class="field"><label for="ngatos">Número de gatos en casa</label>
  <input id="ngatos" type="number" min="1" max="20" step="1" value="1" inputmode="numeric"></div>
<div class="field"><label for="grupos">¿Cómo se llevan?</label>
  <select id="grupos">
    <option value="0" selected>No lo sé / solo tengo un gato</option>
    <option value="1">Todos forman un mismo grupo (duermen juntos, se lamen, se frotan)</option>
    <option value="2">Hay 2 grupos que se evitan entre sí</option>
    <option value="3">Hay 3 grupos que se evitan entre sí</option>
  </select>
  <div class="hint">Los gatos que duermen pegados y se acicalan entre sí suelen formar un "grupo social". Si no lo tienes claro, deja la primera opción.</div></div>
<div class="field"><label for="largo">Largo del gato más grande, de la nariz a la punta de la cola (cm)</label>
  <input id="largo" type="number" min="20" max="140" step="1" value="70" inputmode="numeric">
  <div class="hint">Mídelo tumbado y relajado, con una cinta métrica a lo largo del lomo.</div></div>
<div class="field"><label for="al">Tu arenero: largo × ancho por dentro (cm)</label>
  <div style="display:flex;gap:8px"><input id="al" type="number" min="20" max="200" step="1" value="50" inputmode="numeric" aria-label="Largo del arenero en cm">
  <input id="aa" type="number" min="15" max="150" step="1" value="38" inputmode="numeric" aria-label="Ancho del arenero en cm"></div></div>
<div class="field"><label for="prof">Altura de arena que quieres poner (cm)</label>
  <input id="prof" type="number" min="1" max="15" step="0.5" value="5" inputmode="decimal"></div>
<div class="result" aria-live="polite">
  <div class="big" id="r-n">–</div>
  <div class="sub" id="r-sub"></div>
  <table>
    <tr><td>Largo mínimo recomendado del arenero</td><td id="r-min"></td></tr>
    <tr><td>Tu arenero</td><td id="r-tuyo"></td></tr>
    <tr><td>Arena para llenar un arenero</td><td id="r-litros"></td></tr>
    <tr><td>Arena para llenar todos</td><td id="r-total"></td></tr>
  </table>
</div>
<div class="tip" id="r-tip"></div>
<p class="note">El número de areneros sigue la regla de las guías de medicina felina de la AAHA y la AAFP (2021) y de la AAFP y la ISFM sobre eliminación inadecuada (2014): un arenero por gato más uno, o uno por grupo social más uno. El largo mínimo es 1,5 veces el largo del gato de la nariz a la punta de la cola, como recomiendan esas mismas guías. Los litros son un cálculo de volumen (largo × ancho × altura de arena), no una recomendación de cantidad. Si tu gato deja de usar el arenero, consulta con tu veterinario: puede ser un problema de salud.</p>
""",
    "js": r"""
const $=id=>document.getElementById(id);
const f1=v=>(Math.round(v*10)/10).toString().replace('.',',');
function calc(){
  const n=Math.max(1,Math.round(+$('ngatos').value||1));
  const g=+$('grupos').value;
  const L=+$('largo').value||0;
  const al=+$('al').value||0, aa=+$('aa').value||0, p=+$('prof').value||0;
  const usaGrupos=g>0 && n>1 && g<=n;
  const base=usaGrupos?g:n;
  const cajas=base+1;
  $('r-n').textContent=cajas+(cajas===1?' arenero':' areneros');
  let sub;
  if(n===1) sub='Con un solo gato, lo recomendable son 2 areneros en dos sitios distintos de la casa.';
  else if(usaGrupos) sub='Uno por cada grupo de gatos que conviven ('+g+') más uno de reserva, repartidos por la casa.';
  else sub='Uno por gato ('+n+') más uno de reserva, repartidos en sitios distintos de la casa.';
  $('r-sub').textContent=sub;
  const min=L*1.5;
  $('r-min').textContent=L?Math.round(min)+' cm de largo':'–';
  const litros=al*aa*p/1000;
  $('r-tuyo').textContent=al&&aa?al+' × '+aa+' cm'+(L?(al>=min?' ✅ suficiente':' ⚠️ le faltan '+Math.round(min-al)+' cm de largo'):''):'–';
  $('r-litros').textContent=litros?'≈ '+f1(litros)+' litros':'–';
  $('r-total').textContent=litros?'≈ '+f1(litros*cajas)+' litros ('+cajas+' areneros)':'–';
  let tip;
  if(L && al && al<min) tip='La mayoría de areneros de tienda son más pequeños de lo que recomiendan las guías veterinarias. Una alternativa habitual es usar una caja de almacenaje de plástico grande y baja, recortando una entrada si los bordes son altos.';
  else if(n>=3 && !usaGrupos) tip='Con varios gatos, no pongas todos los areneros juntos en la misma habitación: para ellos cuenta como uno solo. Repártelos para que ningún gato pueda bloquear el paso a otro.';
  else tip='Coloca los areneros en sitios tranquilos, lejos de la comida y el agua y con una vía de escape. Retira los excrementos a diario y limpia el arenero con agua caliente, sin productos de olor fuerte.';
  $('r-tip').textContent='💡 '+tip;
}
document.querySelectorAll('input,select').forEach(e=>{e.addEventListener('input',calc);e.addEventListener('change',calc);});calc();
""",
    "article": """
<h2>Cuántos areneros necesita un gato</h2>
<p>La regla que usan los veterinarios especializados en gatos es sencilla: <strong>un arenero por cada gato, más uno</strong>. Con un gato, dos areneros; con dos gatos, tres; con tres gatos, cuatro. Así lo recogen las guías de etapas de vida felina de la AAHA y la AAFP (2021) y las guías de la AAFP y la ISFM para diagnosticar y resolver la eliminación fuera del arenero (2014). Si sabes cómo se organizan tus gatos, puedes contar por <strong>grupos sociales</strong> en lugar de por gatos: un arenero por grupo, más uno.</p>
<p>Puede parecer mucho, sobre todo en un piso pequeño, pero tiene una razón: muchos gatos prefieren no orinar y defecar en el mismo sitio, rechazan un arenero que ya está sucio y, en casas con varios gatos, uno puede impedir a otro el acceso al arenero sin que lo notes. Hacer pis o caca fuera del arenero es uno de los problemas de comportamiento más frecuentes en gatos y uno de los motivos por los que más gatos se abandonan, así que merece la pena prevenirlo.</p>
<table>
<tr><th>Gatos en casa</th><th>Areneros recomendados</th><th>Ejemplo de reparto</th></tr>
<tr><td>1</td><td>2</td><td>Baño y otra habitación</td></tr>
<tr><td>2</td><td>3</td><td>Uno por planta o zona de la casa y uno extra</td></tr>
<tr><td>3</td><td>4</td><td>En habitaciones distintas, no todos juntos</td></tr>
<tr><td>4</td><td>5</td><td>Varios sitios, con al menos uno lejos de las zonas de paso</td></tr>
</table>
<h3>Qué es un grupo social de gatos</h3>
<p>Los gatos que conviven no siempre son "amigos". Los que forman un mismo grupo duermen juntos, se acicalan entre sí y se frotan unos con otros. Los que pertenecen a grupos distintos se toleran, pero se evitan, se miran fijamente o se bloquean el paso. Si tienes dos parejas de gatos que no se mezclan, son dos grupos: con la regla por grupos necesitarías tres areneros como mínimo. Si no estás seguro, cuenta por gatos.</p>
<h2>De qué tamaño debe ser el arenero</h2>
<p>Las mismas guías recomiendan que el arenero mida <strong>al menos 1,5 veces el largo del gato</strong>, medido desde la nariz hasta la punta de la cola. Para un gato que mide 70 cm en total, eso son unos 105 cm de largo. Las propias guías reconocen que la mayoría de areneros comerciales no llegan a ese tamaño y sugieren usar recipientes más grandes, como cajas de almacenaje de plástico.</p>
<p>Si no puedes conseguir un arenero tan grande, elige el más grande que te quepa y fíjate en que el gato pueda entrar, girarse y escarbar sin tocar los bordes. Para gatitos y gatos mayores o con artrosis, los bordes deben ser bajos para que entren y salgan sin esfuerzo.</p>
<h2>Cuánta arena poner</h2>
<p>La calculadora te dice cuántos litros de arena caben en tu arenero con la altura que elijas: es un simple cálculo de volumen (largo × ancho × altura). Muchas personas ponen unos pocos centímetros, pero cada gato tiene sus preferencias: algunos escarban mucho y otros casi nada. Si tu gato saca la arena o parece incómodo, prueba con otra altura. Recuerda que los sacos de arena se venden por litros o por kilos, y el peso por litro cambia mucho según el tipo de arena, así que mira la etiqueta.</p>
<h2>Consejos para que tu gato use el arenero</h2>
<ul>
<li><strong>Ubicación:</strong> en sitios tranquilos y fáciles de alcanzar, lejos de la comida y el agua, de la lavadora y de las zonas de mucho paso.</li>
<li><strong>Una vía de escape:</strong> evita rincones donde otro gato, un perro o un niño pueda acorralarlo.</li>
<li><strong>Limpieza:</strong> retira los excrementos cada día y lava el arenero con agua caliente; evita jabones y productos de olor fuerte.</li>
<li><strong>Tipo de arena:</strong> los gatos tienen preferencias. Si quieres probar una nueva, ponla en un arenero aparte en vez de cambiarla de golpe.</li>
<li><strong>Nunca lo castigues</strong> por hacer sus necesidades fuera: no sirve y aumenta su estrés.</li>
</ul>
<p>Si un gato que usaba bien el arenero deja de hacerlo, entra y sale muchas veces o hace fuerza sin que salga orina, <strong>llévalo al veterinario cuanto antes</strong>: puede tratarse de una cistitis o de una obstrucción urinaria, que es una urgencia. Asegúrate también de que bebe lo suficiente con la <a href="/cuanta-agua-debe-beber-perro-gato/">calculadora de agua</a> y de que su ración es la adecuada con la <a href="/cuanta-comida-dar-gato/">calculadora de comida para gatos</a>.</p>
""",
    "faq": [
        ("¿Cuántos areneros necesito para 2 gatos?", "La recomendación veterinaria es un arenero por gato más uno: para 2 gatos, 3 areneros, colocados en sitios distintos de la casa."),
        ("¿Un solo gato necesita dos areneros?", "Sí, lo ideal es tener dos en dos sitios distintos. Muchos gatos prefieren orinar en uno y defecar en otro, y así siempre tienen uno limpio disponible."),
        ("¿Puedo poner todos los areneros juntos?", "No es buena idea: varios areneros en el mismo rincón funcionan para el gato como uno solo, y un gato puede bloquear el acceso a todos a la vez. Repártelos por la casa."),
        ("¿Qué tamaño de arenero necesita mi gato?", "Las guías veterinarias recomiendan que mida al menos 1,5 veces el largo del gato, desde la nariz hasta la punta de la cola. Muchos areneros de tienda son más pequeños; una caja de almacenaje grande y baja es una buena alternativa."),
        ("¿Es mejor un arenero cerrado o abierto?", "Depende del gato: en general no se ha visto una preferencia clara, pero algunos gatos rechazan los cerrados. Si usas uno cerrado, límpialo a diario, porque concentra el olor. Si tu gato no lo usa bien, prueba a ofrecerle uno abierto."),
        ("¿Cada cuánto hay que limpiar el arenero?", "Los excrementos y los grumos de orina se retiran a diario, y el arenero se vacía y se lava con agua caliente de forma regular, sin productos de olor fuerte."),
    ],
}
