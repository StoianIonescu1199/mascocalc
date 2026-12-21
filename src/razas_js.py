"""JS compartido por las calculadoras de peso ideal (perro y gato): selector de raza,
cruce, sexo y buscador. Los datos de razas vienen de data/razas_*.json."""
import json, pathlib

DATA = pathlib.Path(__file__).parent.parent / "data"


def datos(animal):
    return json.loads((DATA / f"razas_{animal}.json").read_text())


def js(animal, clases=None):
    """animal: 'perro' | 'gato'. clases: dict opcional {clave: [nombre, hembra_kg, macho_kg]}
    con complexiones (sin rango, solo media)."""
    return ("const RAZAS=" + json.dumps(datos(animal), ensure_ascii=False) + ";\n"
            + "const CLASES=" + json.dumps(clases or {}, ensure_ascii=False) + ";\n"
            + "const ANIMAL='" + animal + "';\n" + r"""
const fk=v=>v.toFixed(1).replace('.',',');
const esMacho=()=>+document.getElementById('sexo').value===1;
function opciones(vacio){
  let o='<option value="">'+vacio+'</option><optgroup label="Razas">'+RAZAS.map((r,i)=>'<option value="'+i+'" data-alt="'+r.alt+'">'+r.n+'</option>').join('')+'</optgroup>';
  const k=Object.keys(CLASES);
  if(k.length)o+='<optgroup label="Otra raza o gato común, según su complexión">'+k.map(c=>'<option value="c:'+c+'">'+CLASES[c][0]+'</option>').join('')+'</optgroup>';
  return o;
}
document.getElementById('raza').innerHTML=opciones(ANIMAL==='gato'?'— Sin indicar —':'— Sin indicar / mestizo —');
document.getElementById('raza2').innerHTML=opciones(ANIMAL==='gato'?'— Sin cruce —':'— Raza pura (sin cruce) —');
// Buscador: filtra por nombre en español o nombre original, sin tildes ni mayúsculas
function buscador(sel,ph){
  const box=document.createElement('div');box.className='buscar-box';
  const inp=document.createElement('input');inp.type='search';inp.placeholder=ph;inp.className='buscar';inp.setAttribute('aria-label',ph);inp.autocomplete='off';
  const no=document.createElement('div');no.className='hint buscar-no';no.textContent='No hay ninguna raza con ese nombre.';no.hidden=true;
  box.appendChild(inp);box.appendChild(no);sel.parentNode.insertBefore(box,sel);
  const orig=sel.innerHTML,norm=t=>(t||'').normalize('NFD').replace(/[\u0300-\u036f]/g,'').toLowerCase();
  inp.addEventListener('input',()=>{
    const q=norm(inp.value.trim()),prev=sel.value;
    sel.innerHTML=orig;
    if(q){
      [...sel.querySelectorAll('option')].forEach(o=>{if(o.value&&!norm(o.text+' '+(o.dataset.alt||'')).includes(q))o.remove();});
      sel.querySelectorAll('optgroup').forEach(g=>{if(!g.children.length)g.remove();});
      const first=[...sel.options].find(o=>o.value);
      if(first)first.selected=true;else sel.selectedIndex=0;
      no.hidden=!!first;
    } else {sel.value=prev;no.hidden=true;}
    calc();
  });
}
buscador(document.getElementById('raza'),'🔍 Buscar raza…');
buscador(document.getElementById('raza2'),'🔍 Buscar la otra raza del cruce…');
// Rango de peso de una opción para el sexo elegido
function info(v){
  const m=esMacho();
  if(v.startsWith('c:')){const c=CLASES[v.slice(2)],x=m?c[2]:c[1];return {n:c[0].toLowerCase(),lo:x,hi:x,media:true};}
  const r=RAZAS[+v],res={n:r.n};
  if(r.nd)return Object.assign(res,{nd:r.nd});
  const a=m?r.m:(r.h||r.m),comun=!r.h&&!!r.m;
  if(!a){return Object.assign(res,{nd:m?'Para los machos de esta raza la referencia no da un rango: solo indica que '+(r.mtxt||'pesan más que las hembras')+'.':'No hay referencia de peso para las hembras de esta raza.'});}
  return Object.assign(res,{lo:a[0],hi:a[1],hasta:a[0]===0,comun:comun,f:r.f});
}
function texto(x){return x.hasta?'hasta '+fk(x.hi)+' kg':(x.lo===x.hi?'≈ '+fk(x.hi)+' kg':fk(x.lo)+' – '+fk(x.hi)+' kg');}
function compara(ideal,lo,hi,hasta,aprox){
  const s='El peso ideal calculado ('+fk(ideal)+' kg) ';
  const bajo=hasta?false:(aprox?ideal<lo*0.85:ideal<lo*0.9), alto=aprox?ideal>hi*1.15:ideal>hi*1.1;
  if(!bajo&&!alto)return s+'encaja con lo habitual.';
  if(bajo)return s+'queda por debajo de lo habitual. Puede ser un ejemplar pequeño: lo que manda es su condición corporal, no la tabla.';
  return s+'queda por encima de lo habitual. Puede ser un ejemplar grande o un cruce: revisa bien su condición corporal y consulta con tu veterinario.';
}
function calcRaza(ideal){
  const v1=document.getElementById('raza').value,v2=document.getElementById('raza2').value;
  const box=document.getElementById('r-raza-box'),T=document.getElementById('r-raza-t'),B=document.getElementById('r-raza'),S=document.getElementById('r-raza-sub');
  const a=v1||v2,b=v1&&v2&&v1!==v2?v2:'';
  if(!a){box.style.display='none';return;}
  box.style.display='block';
  const sx=esMacho()?'macho':'hembra',x=info(a);
  if(!b){
    if(x.nd){T.textContent=x.n;B.textContent='Sin peso de referencia';S.textContent=x.nd+' Guíate por la condición corporal.';return;}
    T.textContent=x.media?'Peso medio de un gato de '+x.n+' ('+sx+') en su peso ideal':'Peso de '+x.n+' adulto ('+sx+')';
    B.textContent=x.media?'≈ '+fk(x.hi)+' kg':texto(x);
    let s=compara(ideal,x.lo,x.hi,x.hasta,x.lo===x.hi);
    if(x.comun&&!x.hasta&&x.lo!==x.hi)s+=' Esta referencia no distingue entre machos y hembras: los machos suelen estar en la parte alta del rango y las hembras en la baja.';
    S.textContent=s;return;
  }
  const y=info(b);
  T.textContent='Cruce de '+x.n+' y '+y.n+' ('+sx+'): referencia orientativa';
  if(x.nd||y.nd){const ok=x.nd?y:x,no=x.nd?x:y;
    if(ok.nd){B.textContent='Sin peso de referencia';S.textContent='Ninguna de las dos tiene un peso de referencia. Guíate por la condición corporal.';return;}
    B.textContent=ok.media?'≈ '+fk(ok.hi)+' kg':texto(ok);
    S.textContent='Solo tenemos referencia de '+ok.n+' ('+no.n+' no tiene un peso fijado), así que el cruce puede pesar bastante más o menos. Guíate sobre todo por la condición corporal.';return;}
  const lx=x.hasta?x.hi:x.lo,ly=y.hasta?y.hi:y.lo,hi=(x.hi+y.hi)/2,lo=Math.min((lx+ly)/2,hi);
  B.textContent=lo===hi?'≈ '+fk(hi)+' kg':'≈ '+fk(lo)+' – '+fk(hi)+' kg';
  const mn=Math.min(x.hasta?Infinity:x.lo,y.hasta?Infinity:y.lo),mx=Math.max(x.hi,y.hi);
  const rango=mn===Infinity?'no suele pasar de '+fk(mx)+' kg':(x.hasta||y.hasta?'puede ir desde menos de '+fk(Math.min(x.hasta?x.hi:99,y.hasta?y.hi:99))+' kg hasta '+fk(mx)+' kg':'puede estar en cualquier punto entre '+fk(mn)+' y '+fk(mx)+' kg');
  S.textContent='Es la media entre las dos. Un cruce puede parecerse más a uno de los padres: su peso adulto '+rango+'. '+compara(ideal,lo,hi,false,lo===hi);
}
""")
