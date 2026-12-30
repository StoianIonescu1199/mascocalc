#!/usr/bin/env python3
"""Generador estático de MascoCalc. Cada calculadora es un módulo en pages/.
Uso: python3 build.py  -> genera dist/"""
import json, shutil, importlib.util, pathlib, datetime, subprocess

ROOT = pathlib.Path(__file__).parent
DIST = ROOT / "dist"
CONF = json.loads((ROOT / "site.json").read_text())


def load_pages():
    pages = []
    for f in sorted((ROOT / "pages").glob("*.py")):
        spec = importlib.util.spec_from_file_location(f.stem, f)
        m = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(m)
        m.PAGE["_mod"] = git_date(f)
        pages.append(m.PAGE)
    return sorted(pages, key=lambda p: p.get("order", 99))


MESES = ["enero", "febrero", "marzo", "abril", "mayo", "junio", "julio", "agosto",
         "septiembre", "octubre", "noviembre", "diciembre"]


def git_date(*paths):
    """Fecha (AAAA-MM-DD) del último commit que tocó esos archivos; hoy si no están en git."""
    try:
        out = subprocess.run(["git", "log", "-1", "--format=%cs", "--", *map(str, paths)],
                             cwd=ROOT, capture_output=True, text=True).stdout.strip()
    except OSError:
        out = ""
    return out or datetime.date.today().isoformat()


def fecha_es(iso):
    y, m, d = map(int, iso.split("-"))
    return f"{d} de {MESES[m - 1]} de {y}"


def analytics():
    """Cloudflare Web Analytics (sin cookies). Se activa poniendo el token en site.json."""
    tok = CONF.get("cf_analytics_token", "").strip()
    if not tok:
        return ""
    return (f'<script defer src="https://static.cloudflareinsights.com/beacon.min.js" '
            f'data-cf-beacon=\'{{"token": "{tok}"}}\'></script>')


def layout(*, title, desc, body, depth, canonical, schema=None):
    up = "/"
    schemas = schema if isinstance(schema, list) else ([schema] if schema else [])
    sch = "".join(f'<script type="application/ld+json">{json.dumps(x, ensure_ascii=False)}</script>' for x in schemas)
    return f"""<!DOCTYPE html>
<html lang="es">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>{title}</title>
<meta name="claude:search" content="Web de calculadoras gratuitas para perros y gatos en español. Calcula la edad en años humanos, la ración diaria de pienso y el coste mensual de tener una mascota. Diseño limpio y claro, pensado para el móvil.">
<meta name="description" content="{desc}">
<link rel="canonical" href="{canonical}">
<meta property="og:title" content="{title}">
<meta property="og:description" content="{desc}">
<meta property="og:type" content="website">
<meta property="og:url" content="{canonical}">
<meta property="og:locale" content="es_ES">
<meta property="og:site_name" content="MascoCalc">
<link rel="icon" href="data:image/svg+xml,<svg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 100 100'><text y='.9em' font-size='90'>🐾</text></svg>">
<link rel="stylesheet" href="{up}styles.css">
{sch}
</head>
<body>
<header class="site"><div class="wrap">
<a class="logo" href="/">Masco<span>Calc</span> 🐾</a>
<nav class="top"><a href="/#perros">Perros</a><a href="/#gatos">Gatos</a></nav>
</div></header>
<main class="wrap">
{body}
</main>
<footer class="site"><div class="wrap">
<p>MascoCalc · Calculadoras gratuitas para el cuidado de perros y gatos.</p>
<p>Los resultados son orientativos y no sustituyen el consejo de tu veterinario.</p>
<p><a href="/sobre-mascocalc/">Sobre MascoCalc y fuentes</a> · <a href="/aviso-legal/">Aviso legal y privacidad</a></p>
</div></footer>
{analytics()}
<script defer src="/bg3d.js"></script>
</body>
</html>"""


def faq_schema(faqs):
    return {"@context": "https://schema.org", "@type": "FAQPage",
            "mainEntity": [{"@type": "Question", "name": q,
                            "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in faqs]}


def build_page(p, all_pages):
    base = CONF["base_url"].rstrip("/")
    by_slug = {o["slug"]: o for o in all_pages}
    related = [by_slug[s] for s in p.get("related", []) if s in by_slug]
    if not related:
        related = ([o for o in all_pages if o["slug"] != p["slug"] and o["animal"] == p["animal"]]
                   + [o for o in all_pages if o["animal"] != p["animal"]])[:5]
    rel = "".join(f'<li><a href="/{o["slug"]}/">{o["h1"]}</a></li>' for o in related)
    faqs = "".join(f"<h3>{q}</h3><p>{a}</p>" for q, a in p.get("faq", []))
    body = f"""<p class="crumbs"><a href="/">Inicio</a> › {p['h1']}</p>
<h1>{p['h1']}</h1>
<p class="lead">{p['lead']}</p>
<section class="calc">{p['calc']}</section>
<article>{p['article']}
{('<section class="faq"><h2>Preguntas frecuentes</h2>' + faqs + '</section>') if faqs else ''}
</article>
<p class="note">Última revisión: <time datetime="{p['_mod']}">{fecha_es(p['_mod'])}</time> · <a href="/sobre-mascocalc/">Cómo hacemos los cálculos y fuentes</a></p>
<section class="related"><h2>Calculadoras relacionadas</h2><ul>{rel}</ul></section>
<script>{p['js']}</script>"""
    html = layout(title=p["title"], desc=p["desc"], body=body, depth=1,
                  canonical=f"{base}/{p['slug']}/",
                  schema=[s for s in [
                      {"@context": "https://schema.org", "@type": "WebApplication", "name": p["h1"],
                       "url": f"{base}/{p['slug']}/", "applicationCategory": "UtilitiesApplication",
                       "operatingSystem": "Cualquiera", "inLanguage": "es",
                       "description": p["desc"], "dateModified": p["_mod"],
                       "offers": {"@type": "Offer", "price": "0", "priceCurrency": "EUR"}},
                      {"@context": "https://schema.org", "@type": "BreadcrumbList", "itemListElement": [
                          {"@type": "ListItem", "position": 1, "name": "Inicio", "item": f"{base}/"},
                          {"@type": "ListItem", "position": 2, "name": p["h1"], "item": f"{base}/{p['slug']}/"}]},
                      faq_schema(p["faq"]) if p.get("faq") else None] if s])
    out = DIST / p["slug"]
    out.mkdir(parents=True, exist_ok=True)
    (out / "index.html").write_text(html)


def build_index(pages):
    base = CONF["base_url"].rstrip("/")
    def cards(animal):
        return "".join(
            f'<a class="card" href="/{p["slug"]}/"><div class="ico">{p["icon"]}</div>'
            f'<strong>{p["h1"]}</strong> <small>{p["card"]}</small></a>'
            for p in pages if p["animal"] in (animal, "ambos"))
    body = f"""<section class="hero">
<h1>Calculadoras para perros y gatos</h1>
<p class="lead">Herramientas gratuitas y sencillas para cuidar mejor a tu mascota: su edad en años humanos, su peso ideal, cuánto debe comer y beber, cuándo dará a luz y cuánto cuesta tenerla. Cada cálculo usa fórmulas de nutrición veterinaria o datos de estudios publicados, que citamos en cada página.</p>
</section>
<h2 id="perros">🐶 Perros</h2><div class="grid">{cards('perro')}</div>
<h2 id="gatos">🐱 Gatos</h2><div class="grid">{cards('gato')}</div>"""
    html = layout(title="Calculadoras para perros y gatos gratis · MascoCalc",
                  desc="Calculadoras gratis para perros y gatos: edad en años humanos, peso ideal, cuánto pienso o agua darle, fecha de parto y coste al mes. Con fórmulas veterinarias.",
                  body=body, depth=0, canonical=f"{base}/",
                  schema={"@context": "https://schema.org", "@type": "WebSite", "name": "MascoCalc",
                          "url": f"{base}/", "inLanguage": "es"})
    (DIST / "index.html").write_text(html)


def build_legal():
    body = """<h1>Aviso legal y privacidad</h1>
<p>MascoCalc es un sitio web informativo con calculadoras gratuitas sobre el cuidado de mascotas.</p>
<h2>Exactitud de la información</h2>
<p>Los resultados de las calculadoras son estimaciones orientativas basadas en fórmulas de uso habitual en veterinaria y en precios medios aproximados. No sustituyen el diagnóstico ni el consejo de un veterinario.</p>
<h2>Datos personales</h2>
<p>Las calculadoras funcionan en tu navegador: los datos que introduces no se envían ni se guardan en ningún servidor.</p>
<p>Para saber cuántas visitas recibe la web usamos Cloudflare Web Analytics, que recoge estadísticas anónimas y agregadas, sin cookies y sin seguir a visitantes individuales.</p>
<h2>Enlaces</h2>
<p>Algunas páginas pueden incluir enlaces a tiendas. Si compras a través de ellos, podemos recibir una comisión sin coste adicional para ti.</p>"""
    html = layout(title="Aviso legal y privacidad · MascoCalc", desc="Aviso legal y política de privacidad de MascoCalc.",
                  body=body, depth=1, canonical=CONF["base_url"].rstrip("/") + "/aviso-legal/")
    (DIST / "aviso-legal").mkdir(parents=True, exist_ok=True)
    (DIST / "aviso-legal" / "index.html").write_text(html)


def build_about(pages):
    base = CONF["base_url"].rstrip("/")
    lista = "".join(f'<li><a href="/{p["slug"]}/">{p["h1"]}</a></li>' for p in pages)
    body = f"""<p class="crumbs"><a href="/">Inicio</a> › Sobre MascoCalc</p>
<h1>Sobre MascoCalc: cómo hacemos los cálculos</h1>
<p class="lead">MascoCalc reúne calculadoras gratuitas para el día a día con perros y gatos. Todas funcionan en tu navegador, sin registro y sin guardar tus datos.</p>
<article>
<h2>Nuestros criterios</h2>
<ul>
<li><strong>Fórmulas reconocidas:</strong> usamos ecuaciones de nutrición veterinaria y datos de estudios publicados, y decimos en cada página de dónde salen.</li>
<li><strong>Sin cifras inventadas:</strong> si un dato es una estimación (por ejemplo, los precios), lo indicamos como estimación orientativa.</li>
<li><strong>Sin consejos médicos:</strong> no damos dosis de medicamentos ni diagnósticos. Los resultados son orientativos y no sustituyen a tu veterinario.</li>
<li><strong>Revisión continua:</strong> cada calculadora muestra la fecha de su última revisión.</li>
</ul>
<h2>Fórmulas y fuentes principales</h2>
<ul>
<li><strong>Energía en reposo (RER):</strong> 70 × peso<sup>0,75</sup> kcal al día, multiplicada por un factor según la etapa de vida y la actividad. Es la fórmula estándar en nutrición clínica veterinaria. La usamos en las calculadoras de ración de perro y gato, agua y premios.</li>
<li><strong>Cachorros en crecimiento:</strong> ecuación del NRC, <em>Nutrient Requirements of Dogs and Cats</em> (National Research Council, 2006): 130 × peso<sup>0,75</sup> × 3,2 × (e<sup>−0,87p</sup> − 0,1), donde p es el peso actual dividido entre el peso adulto.</li>
<li><strong>Gatitos en crecimiento:</strong> ecuación del NRC (2006): 100 × peso<sup>0,67</sup> × 6,7 × (e<sup>−0,189p</sup> − 0,66), donde p es el peso actual dividido entre el peso adulto.</li>
<li><strong>Curvas de crecimiento:</strong> Hawthorne y colaboradores, <em>The Journal of Nutrition</em>, 2004 (173 cachorros de 12 razas pesados cada semana).</li>
<li><strong>Agua:</strong> regla veterinaria de aproximadamente 1 ml de agua por cada kcal de energía diaria.</li>
<li><strong>Premios:</strong> recomendación veterinaria habitual de que no superen el 10 % de las calorías diarias.</li>
<li><strong>Condición corporal:</strong> escala de 9 puntos usada en veterinaria.</li>
<li><strong>Pesos por raza de perro:</strong> tabla de pesos del American Kennel Club (AKC) y, para razas españolas, los estándares de la FCI y de la Real Sociedad Canina de España.</li>
<li><strong>Pesos por raza de gato:</strong> fichas de raza de TICA y GCCF; pesos por complexión de Kienzle y Moik, <em>British Journal of Nutrition</em>, 2011.</li>
<li><strong>Gestación:</strong> duración media de unos 63 días desde la ovulación en la perra y unos 65 días en la gata.</li>
<li><strong>Areneros:</strong> regla de un arenero por gato (o por grupo social) más uno, y largo mínimo de 1,5 veces el largo del gato de la nariz a la punta de la cola, de las guías AAHA/AAFP de etapas de vida felina (2021) y AAFP/ISFM sobre eliminación inadecuada (2014).</li>
<li><strong>Transportines:</strong> fórmula orientativa de la IATA para el tamaño interior del contenedor (largo A + ½ B, ancho C × 2, alto D + cama; un 10 % más para razas chatas).</li>
<li><strong>Costes:</strong> estimaciones orientativas para España que puedes cambiar por tus propios precios.</li>
</ul>
<h2>Todas las calculadoras</h2>
<ul>{{lista}}</ul>
<p>¿Has visto un error? Los resultados se revisan con regularidad y corregimos cualquier fallo en cuanto lo detectamos.</p>
</article>""".replace("{{lista}}", lista)
    html = layout(title="Sobre MascoCalc: fórmulas y fuentes de las calculadoras",
                  desc="Cómo calcula MascoCalc la edad, el peso ideal, la ración y las necesidades de perros y gatos: fórmulas veterinarias y estudios que usamos.",
                  body=body, depth=1, canonical=f"{base}/sobre-mascocalc/",
                  schema={"@context": "https://schema.org", "@type": "AboutPage", "name": "Sobre MascoCalc",
                          "url": f"{base}/sobre-mascocalc/", "inLanguage": "es"})
    (DIST / "sobre-mascocalc").mkdir(parents=True, exist_ok=True)
    (DIST / "sobre-mascocalc" / "index.html").write_text(html)


def build_404():
    body = """<h1>Página no encontrada</h1>
<p class="lead">La página que buscas no existe o ha cambiado de dirección.</p>
<p><a href="/">Ver todas las calculadoras para perros y gatos</a></p>"""
    html = layout(title="Página no encontrada · MascoCalc", desc="Página no encontrada.", body=body, depth=0,
                  canonical=CONF["base_url"].rstrip("/") + "/")
    (DIST / "404.html").write_text(html.replace('<meta name="description"', '<meta name="robots" content="noindex">\n<meta name="description"'))


def build_seo(pages):
    base = CONF["base_url"].rstrip("/")
    newest = max(p["_mod"] for p in pages)
    urls = ([(f"{base}/", max(newest, git_date("build.py")))]
            + [(f"{base}/{p['slug']}/", p["_mod"]) for p in pages]
            + [(f"{base}/sobre-mascocalc/", git_date("build.py")), (f"{base}/aviso-legal/", git_date("build.py"))])
    sm = "".join(f"<url><loc>{u}</loc><lastmod>{d}</lastmod></url>" for u, d in urls)
    (DIST / "sitemap.xml").write_text(
        f'<?xml version="1.0" encoding="UTF-8"?><urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">{sm}</urlset>')
    (DIST / "robots.txt").write_text(f"User-agent: *\nAllow: /\nSitemap: {base}/sitemap.xml\n")


def main():
    if DIST.exists():
        shutil.rmtree(DIST)
    DIST.mkdir()
    shutil.copy(ROOT / "src" / "styles.css", DIST / "styles.css")
    for f in (ROOT / "static").glob("*"):  # archivos sueltos: verificación de Google, etc.
        if f.is_file() and not f.name.startswith("."):
            shutil.copy(f, DIST / f.name)
    pages = load_pages()
    for p in pages:
        build_page(p, pages)
    build_index(pages)
    build_legal()
    build_about(pages)
    build_404()
    build_seo(pages)
    print(f"OK: {len(pages)} calculadoras -> {DIST}")


if __name__ == "__main__":
    main()
