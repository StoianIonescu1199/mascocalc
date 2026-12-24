PAGE = {
    "order": 12,
    "slug": "cuantos-premios-al-dia-perro-gato",
    "related": ["cuanto-pienso-dar-perro", "cuanta-comida-dar-gato", "peso-ideal-perro", "peso-ideal-gato", "cuanto-pienso-dar-cachorro"],
    "animal": "ambos",
    "icon": "🦴",
    "title": "¿Cuántos premios puedo darle al día? Calculadora de calorías de snacks para perros y gatos",
    "desc": "Calcula cuántos premios o snacks puede tomar tu perro o tu gato al día sin engordar, según su peso y las calorías de cada premio (regla del 10 %).",
    "h1": "Calculadora de premios y snacks al día",
    "card": "Cuántos premios puede tomar al día sin engordar.",
    "lead": "Los premios también cuentan. Indica el peso de tu mascota y las calorías de cada premio, y te diremos cuántos puede tomar al día sin pasarse.",
    "calc": """
<div class="field"><label for="animal">Animal</label>
  <select id="animal"><option value="perro" selected>Perro</option><option value="gato">Gato</option></select></div>
<div class="field"><label for="peso">Peso (kg)</label>
  <input id="peso" type="number" min="0.5" max="100" step="0.1" value="15" inputmode="decimal">
  <div class="hint">Si tiene sobrepeso, usa su peso ideal.</div></div>
<div class="field"><label for="etapa">Situación</label>
  <select id="etapa"></select></div>
<div class="field"><label for="kp">Calorías de cada premio (kcal)</label>
  <input id="kp" type="number" min="0.5" max="500" step="0.5" value="10" inputmode="decimal">
  <div class="hint">Búscalo en el envase ("kcal por unidad" o "energía metabolizable"). Si viene por 100 g o por kg, divide entre el número de premios que entran.</div></div>
<div class="result" aria-live="polite">
  <div class="big" id="r-n">–</div>
  <div class="sub" id="r-sub"></div>
  <table><tr><td>Calorías que necesita al día</td><td id="r-total"></td></tr>
  <tr><td>Máximo en premios (10 %)</td><td id="r-max"></td></tr></table>
</div>
<div class="tip" id="r-tip"></div>
<p class="note">Cálculo basado en la energía en reposo (70 × peso<sup>0,75</sup>) multiplicada por un factor según la etapa, y en la recomendación veterinaria habitual de que los premios no superen el 10 % de las calorías diarias. Si tu mascota tiene una enfermedad o sigue una dieta especial, pregunta a tu veterinario qué premios puede tomar.</p>
""",
    "js": r"""
const ETAPAS={
  perro:[['1.6','Adulto esterilizado',1],['1.8','Adulto sin esterilizar'],['1.3','Adulto poco activo o senior'],['1.0','Necesita perder peso'],['2.0','Cachorro de 4 meses a adulto'],['2.5','Muy activo (deporte, trabajo)']],
  gato:[['1.2','Adulto esterilizado',1],['1.4','Adulto sin esterilizar'],['1.0','Adulto de interior poco activo'],['0.8','Necesita perder peso'],['1.1','Senior (más de 11 años)']]
};
function fillEtapas(){
  const a=document.getElementById('animal').value,s=document.getElementById('etapa');
  s.innerHTML=ETAPAS[a].map(e=>'<option value="'+e[0]+'"'+(e[2]?' selected':'')+'>'+e[1]+'</option>').join('');
}
function calc(){
  const a=document.getElementById('animal').value;
  const kg=+document.getElementById('peso').value||0;
  const f=+document.getElementById('etapa').value;
  const kp=+document.getElementById('kp').value||0;
  const total=70*Math.pow(kg,0.75)*f, max=total*0.10;
  const big=document.getElementById('r-n'),sub=document.getElementById('r-sub');
  document.getElementById('r-total').textContent=kg?Math.round(total)+' kcal':'';
  document.getElementById('r-max').textContent=kg?Math.round(max)+' kcal':'';
  if(!kg||!kp){big.textContent='–';sub.textContent='Introduce el peso y las calorías del premio.';document.getElementById('r-tip').textContent='';return;}
  const n=Math.floor(max/kp);
  const nombre=a==='gato'?'tu gato':'tu perro';
  if(n<1){
    big.textContent='Menos de 1 premio al día';
    sub.textContent='Cada premio tiene '+kp+' kcal, más que el 10 % de lo que necesita '+nombre+' ('+Math.round(max)+' kcal). Pártelo en '+Math.ceil(kp/max)+' trozos o elige un premio más pequeño.';
  } else {
    big.textContent=n+(n===1?' premio al día como máximo':' premios al día como máximo');
    sub.textContent='Son '+Math.round(n*kp)+' kcal de las '+Math.round(total)+' que necesita '+nombre+' al día.';
  }
  document.getElementById('r-tip').textContent='💡 Si le das premios todos los días, réstalos de su comida: con esta cantidad de premios, reduce su ración de '+(a==='gato'?'comida':'pienso')+' alrededor de un 10 %.';
}
document.getElementById('animal').addEventListener('input',()=>{
  const p=document.getElementById('peso');
  p.value=document.getElementById('animal').value==='gato'?4:15;
  document.getElementById('kp').value=document.getElementById('animal').value==='gato'?2:10;
  fillEtapas();calc();
});
fillEtapas();
document.querySelectorAll('input,#etapa').forEach(e=>e.addEventListener('input',calc));calc();
""",
    "article": """
<h2>La regla del 10 %: cuántos premios son demasiados</h2>
<p>Los premios son una herramienta estupenda para educar y para reforzar el vínculo con tu mascota, pero tienen calorías, y es muy fácil pasarse sin darse cuenta. Por eso los veterinarios suelen recomendar una regla sencilla: <strong>los premios y snacks no deberían superar el 10 % de las calorías que tu perro o tu gato necesita al día</strong>. El 90 % restante debe venir de su comida principal, que es la que está equilibrada en proteínas, vitaminas y minerales.</p>
<p>El problema es que un premio que a nosotros nos parece pequeño puede suponer mucho para un animal pequeño. Un gato esterilizado de 4 kg necesita unas 240 kcal al día, así que su margen para premios es de solo unas 24 kcal. Un trozo de queso o de embutido puede gastar ese margen de golpe.</p>
<h3>Cómo calcula la calculadora</h3>
<ol>
<li>Estima las calorías que necesita tu mascota al día con la fórmula de energía en reposo (70 × peso<sup>0,75</sup>) multiplicada por un factor según su etapa y actividad, la misma que usan nuestras calculadoras de ración.</li>
<li>Calcula el 10 % de esa cantidad: es el máximo recomendable en premios.</li>
<li>Divide ese máximo entre las calorías de cada premio.</li>
</ol>
<h2>Calorías de algunos premios caseros</h2>
<p>Muchos premios comerciales indican las kcal por unidad en el envase. Si prefieres premios caseros, estos son valores de referencia de alimentos sin sal ni condimentos (calorías por 100 g según tablas de composición de alimentos):</p>
<table>
<tr><th>Alimento</th><th>kcal por 100 g</th><th>Apto para</th></tr>
<tr><td>Zanahoria cruda</td><td>≈ 41</td><td>Perros</td></tr>
<tr><td>Manzana sin semillas ni corazón</td><td>≈ 52</td><td>Perros</td></tr>
<tr><td>Judías verdes cocidas</td><td>≈ 35</td><td>Perros</td></tr>
<tr><td>Pechuga de pollo cocida, sin piel</td><td>≈ 165</td><td>Perros y gatos</td></tr>
</table>
<p>Algunos alimentos son tóxicos para perros y gatos aunque sea en poca cantidad, como las uvas y pasas, la cebolla, el ajo, el chocolate o el xilitol (un edulcorante de chicles y dulces). Ante la duda, no se lo des y pregunta a tu veterinario.</p>
<h2>Trucos para dar premios sin que engorde</h2>
<ul>
<li><strong>Pártelos:</strong> para tu mascota, un premio pequeño es tan premio como uno grande.</li>
<li><strong>Usa parte de su ración:</strong> aparta unas bolitas de su pienso diario y úsalas como premio durante los paseos o el adiestramiento.</li>
<li><strong>Réstalos de su comida:</strong> si un día ha tomado muchos premios, reduce un poco su ración. Calcula su ración con la <a href="/cuanto-pienso-dar-perro/">calculadora de pienso para perros</a> o la de <a href="/cuanta-comida-dar-gato/">comida para gatos</a>.</li>
<li><strong>Controla su peso:</strong> si empieza a engordar, revisa su condición corporal con la calculadora de <a href="/peso-ideal-perro/">peso ideal del perro</a> o de <a href="/peso-ideal-gato/">peso ideal del gato</a>.</li>
</ul>
""",
    "faq": [
        ("¿Cuántos premios puede comer un perro al día?", "Depende de su tamaño y de las calorías de cada premio. Como norma general, el total de premios no debería superar el 10 % de las calorías que necesita al día. Para un perro de 15 kg esterilizado son unas 85 kcal en premios."),
        ("¿Y un gato?", "Los gatos necesitan muchas menos calorías, así que su margen es pequeño: un gato esterilizado de 4 kg necesita unas 240 kcal al día, por lo que no debería tomar más de unas 24 kcal en premios."),
        ("¿Puedo usar su propio pienso como premio?", "Sí, y es una de las mejores opciones: si apartas unas bolitas de su ración diaria y se las das como premio, no añades calorías extra."),
        ("¿Los premios dentales también cuentan?", "Sí. Los snacks dentales suelen tener bastantes calorías, así que deben contarse dentro de ese 10 % diario."),
    ],
}
