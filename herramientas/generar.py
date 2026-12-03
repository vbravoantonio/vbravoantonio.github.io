#!/usr/bin/env python3
"""Genera las páginas HTML del sitio a partir de los datos de abajo.

Uso (desde la raíz del repo):  python3 herramientas/generar.py
Para cambiar un texto o agregar un proyecto, edita PROYECTOS y vuelve a correrlo.
"""
from html import escape as e
from pathlib import Path

RAIZ = Path(__file__).resolve().parent.parent

CATEGORIAS = [
    ("01", "diseño", "industrial"),
    ("02", "diseño de", "indumentaria"),
    ("03", "diseño de", "packaging"),
    ("04", "diseño de", "comunicación visual"),
]

# Galería: lista de (título del grupo o "", [(n° de imagen, clase, texto alternativo), ...])
# clase: "" cuadrada · "ancha" doble · "completa" ancho total
PROYECTOS = [
    dict(slug="cubo-doble-material", cat=0, titulo="Cubo Doble Material", pag="05",
         ramo="Diseño Industrial", meta="Madera y textil",
         texto=["Cubo vacío elaborado a partir de dos materiales: textil elasticado y madera cepillada. Ambos se unen sin utilizar piezas adicionales.",
                "Las piezas de madera son construidas a partir de tres láminas. En cada esquina se genera un encaje Sashimono, mientras que entre las láminas de madera se mantiene un vacío que permite incorporar el elástico. Este genera una tensión constante que refuerza y mantiene inmóvil la estructura."],
         chico="Herramientas utilizadas: Sierra Banda",
         alt="Cubo de madera cepillada con elásticos negros",
         galeria=[("Detalles constructivos", [(2, "", "Encaje Sashimono en la esquina"), (3, "", "Unión entre madera y elástico"), (4, "", "Detalle de la estructura"), (5, "", "Elástico entre las láminas de madera")])]),
    dict(slug="esfera-doble-material", cat=0, titulo="Esfera Doble Material", pag="06",
         ramo="Manufactura y Materiales", meta="Plástico fundido y aluminio",
         texto=["Esfera vacía elaborada a partir de dos materiales: plástico fundido para crear una lámina uniforme y metal de aluminio. Ambos materiales se unen mediante perno, tuerca y golilla.",
                "Proyecto elaborado en la asignatura de Manufactura y Materiales."],
         chico="Programas utilizados: Photoshop",
         alt="Esfera de aluminio y plástico fundido",
         galeria=[("Detalles constructivos", [(2, "", "Esfera vista desde otro ángulo"), (3, "", "Pieza de aluminio"), (4, "", "Pieza de aluminio"), (5, "", "Unión con perno"), (6, "", "Detalle de la unión")])]),
    dict(slug="prototipo-silla", cat=0, titulo="Prototipo de Silla", pag="07",
         ramo="Prototipos Análogos", meta="Modelado 3D",
         texto=["Elaborado a partir de una silla existente como referente, para luego desarrollar una propuesta conceptual mediante el uso de software de modelado 3D, con el objetivo de verificar sus proporciones.",
                "Proyecto elaborado en la asignatura de Prototipos Análogos."],
         chico="Programas utilizados: Rhinoceros 8",
         alt="Render de silla de listones de madera",
         galeria=[("Silla modelado 3D", [(2, "", "Vista lateral del modelo"), (3, "", "Vista trasera del modelo"), (4, "", "Estructura del modelo")])]),
    dict(slug="estuche-lentes", cat=1, titulo="Estuche de Lentes", pag="09", espejo=True,
         ramo="Procesos de Producción", meta="Ecocuero y gamuza",
         texto=["Estuche elaborado a partir de ecocuero y gamuza, pensado desde el orden y la optimización de las piezas necesarias para su fabricación. Se desarrollaron moldes utilizando la menor cantidad de piezas posible, considerando su elaboración tanto para venta al por menor como al por mayor.",
                "Proyecto elaborado en la asignatura de Procesos de Producción."],
         chico="",
         alt="Estuche de lentes de ecocuero café abierto y cerrado",
         galeria=[("Detalles constructivos", [(2, "", "Costura del ecocuero"), (3, "", "Broche magnético"), (4, "", "Interior de gamuza con broche"), (5, "", "Detalle del forro")])]),
    dict(slug="silla-textil", cat=1, titulo="Silla de Textil", pag="10", espejo=True,
         ramo="Experimentación y Configuración con Textiles", meta="Membrana textil",
         texto=["Membrana textil configurada como silla, diseñada para soportar el peso de una persona mediante la experimentación con la tensión del material y distintos métodos de costura. Está elaborada a partir de una estructura modular que permite experimentar con diferentes dimensiones.",
                "Proyecto elaborado en la asignatura de Experimentación y Configuración con Textiles, en conjunto con Francisco Cáceres, Catalina Carrasco e Isidora Troncoso."],
         chico="Herramientas utilizadas: Máquina de coser",
         alt="Silla de membrana textil sobre estructura modular de madera",
         galeria=[("Uso y pruebas de uniones", [(2, "", "Persona sentada en la silla textil"), (3, "", "Prueba de unión y costura")])]),
    dict(slug="packaging-entrelagos", cat=2, titulo="Packaging Entrelagos", pag="12",
         ramo="Práctica Inicial", meta="Línea Gastronomie",
         texto=["Packaging para la línea Gastronomie de Entrelagos, diseñado para almacenar sus productos mediante una estructura resistente y funcional para los usuarios.",
                "Se inspira en la idea de regalo y souvenir característicos de Entrelagos. Se plantea un sistema de cierre mediante una cinta que envuelve y asegura la estructura, permitiendo que el packaging pueda regresar a su estado original.",
                "Proyecto elaborado en la asignatura de Práctica Inicial."],
         chico="Programas utilizados: Photoshop, Illustrator y Figma",
         alt="Caja burdeo Gastronomie Valdivia con cinta",
         galeria=[("Vistas adicionales", [(2, "", "Caja cerrada sin cinta"), (3, "ancha", "Caja abierta con productos"), (4, "", "Productos envueltos"), (5, "", "Bombones envueltos con cinta"), (6, "", "Chocolate con palito"), (7, "", "Chocolate con palito"), (8, "", "Reverso de la caja")])]),
    dict(slug="packaging-soprole", cat=2, titulo="Packaging Soprole", pag="14", espejo=True,
         ramo="Mercado, Producto y Diseño", meta="Desafío CMPC · cartón corrugado",
         texto=["Elaborado para el desafío de CMPC, utilizando cartón corrugado para configurar una propuesta que responde a los requisitos funcionales de protección y resistencia. Considera su impacto en la cadena logística y busca diferenciar el producto a través del packaging en su destino final, incorporando una transformación que permita darle una segunda vida al material.",
                "Proyecto elaborado en la asignatura de Mercado, Producto y Diseño."],
         chico="Programas utilizados: Photoshop, Illustrator y Figma",
         alt="Packaging de cartón corrugado para Soprole Uno",
         galeria=[("Vistas y lámina gráfica", [(2, "", "Cara frontal del packaging"), (3, "", "Packaging abierto con productos"), (4, "", "Packaging abierto vacío"), (5, "", "Lámina gráfica del proyecto")]),
                  ("Visualización en escenarios con el usuario", [(6, "ancha", "Usuario abriendo el packaging"), (7, "ancha", "Niño armando el macetero de cartón")]),
                  ("Resultado de transformación a la segunda vida del packaging", [(8, "", "Macetero de cartón con planta"), (9, "", "Macetero de cartón con planta"), (10, "", "Macetero de cartón con planta")])]),
    dict(slug="visualizacion-informacion", cat=3, titulo="Visualización de Información", pag="17",
         ramo="Visualización de Información", meta="Sistema visual de datos",
         texto=["Se aborda un tema que cuenta con suficientes datos para desarrollar un sistema visual que permita organizar y facilitar una lectura detenida del contenido.",
                "Tema basado en el registro de la Red Chilena contra la Violencia hacia las Mujeres, correspondiente a los años 2019 a 2023.",
                "Proyecto elaborado en la asignatura de Visualización de Información."],
         chico="Programas utilizados: Photoshop y Figma",
         alt="Visualización de datos con ilustraciones de flores",
         galeria=[("", [(2, "completa", "Lámina completa de la visualización"), (3, "", "Versión para celular"), (4, "", "Publicación en redes sociales")])]),
    dict(slug="marca-ciudad-humedal", cat=3, titulo="Marca Ciudad Humedal", pag="19", espejo=True,
         ramo="Identidad y Cultura", meta="Isologotipo para Valdivia",
         texto=["La creación de un isologotipo que representa a Valdivia como un símbolo de conservación y biodiversidad, integrando su identidad natural y geográfica mediante la representación visual de su fauna emblemática y su río característicos.",
                "Proyecto elaborado en la asignatura de Identidad y Cultura."],
         chico="Programas utilizados: Photoshop, Illustrator y Figma",
         alt="Isologotipo Valdivia Ciudad Humedal con garza y cisne",
         galeria=[("", [(2, "ancha", "Papelería de la marca"), (3, "ancha", "Pendones roller de la marca"), (4, "ancha", "Folleto de la marca"), (5, "ancha", "Pendones en la calle")])]),
]


def cabeza(titulo, base, activo, descripcion="Portafolio de Valentina Bravo Antonio, diseñadora de la Universidad Austral de Chile."):
    def link(href, txt, key):
        cur = ' aria-current="page"' if key == activo else ""
        return f'<a href="{base}{href}"{cur}>{txt}</a>'
    return f"""<!DOCTYPE html>
<html lang="es">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{e(titulo)}</title>
<meta name="description" content="{e(descripcion)}">
<link rel="preload" href="{base}fuentes/inter-tight-latin-600-italic.woff2" as="font" type="font/woff2" crossorigin>
<link rel="stylesheet" href="{base}css/estilos.css">
</head>
<body>
<header class="nav{' nav--sobre' if activo == 'inicio' else ''}">
  <a class="nav__nombre" href="{base}index.html">Valentina Bravo</a>
  <nav class="nav__links">
    {link('index.html', 'Proyectos', 'proyectos')}
    {link('sobre-mi.html', 'Sobre mí', 'sobre')}
    {link('contacto.html', 'Contacto', 'contacto')}
  </nav>
</header>
"""


def pie(izq="Portafolio 2026", der=""):
    return f"""<footer class="pie"><span class="etiqueta">{e(izq)}</span><span>{e(der)}</span></footer>
</body>
</html>
"""


def nombre_cat(i, html=True):
    n, a, b = CATEGORIAS[i]
    return f'<span class="rosa">{e(a)}</span> {e(b)}' if html else f"{a} {b}".capitalize()


def inicio():
    out = [cabeza("Valentina Bravo — Portafolio 2026", "", "inicio")]
    out.append("""<main>
  <section class="portada">
    <div class="portada__bloque">
      <h1 class="cursiva">Portafolio</h1>
      <div class="portada__pie"><span class="etiqueta" style="font-size:clamp(14px,1.6vw,20px)">Valentina Bravo Antonio</span><span class="anio">2026</span></div>
    </div>
  </section>
""")
    for i, (n, a, b) in enumerate(CATEGORIAS):
        out.append(f"""  <section class="categoria" aria-labelledby="cat{n}">
    <div class="categoria__cabeza"><span class="numero" aria-hidden="true">{n}</span><h2 class="categoria__nombre cursiva" id="cat{n}">{nombre_cat(i)}</h2></div>
    <div class="grilla">
""")
        for p in [p for p in PROYECTOS if p["cat"] == i]:
            out.append(f"""      <a class="tarjeta" href="proyectos/{p['slug']}.html">
        <div class="tarjeta__img"><img src="img/proyectos/{p['slug']}/01.webp" alt="{e(p['alt'])}" loading="lazy"></div>
        <p class="tarjeta__titulo cursiva">{e(p['titulo'])}</p>
        <p class="tarjeta__meta">{e(p['meta'])}</p>
      </a>
""")
        out.append("    </div>\n  </section>\n")
    out.append("</main>\n")
    out.append(pie("Portafolio 2026", "Valdivia, Chile"))
    return "".join(out)


def proyecto(idx):
    p = PROYECTOS[idx]
    base = "../"
    cat = nombre_cat(p["cat"], html=False)
    texto = "".join(f"<p>{e(t)}</p>" for t in p["texto"])
    chico = f'<p class="chico">{e(p["chico"])}</p>' if p["chico"] else ""
    espejo = " lamina--espejo" if p.get("espejo") else ""
    out = [cabeza(f"{p['titulo']} — Valentina Bravo", base, "proyectos", f"{p['titulo']}: {p['texto'][0]}")]
    out.append(f"""<main>
  <p class="etiqueta etiqueta--linea">{e(cat)}</p>
  <article class="lamina{espejo}">
    <div class="lamina__img"><img src="{base}img/proyectos/{p['slug']}/01.webp" alt="{e(p['alt'])}"></div>
    <div class="lamina__texto">
      <h1 class="cursiva">{e(p['titulo'])}</h1>
      <div class="barra">{texto}{chico}</div>
    </div>
  </article>
""")
    for titulo, imgs in p["galeria"]:
        h2 = f"<h2>{e(titulo)}</h2>" if titulo else ""
        figs = "".join(
            f'<figure class="{c}"><img src="{base}img/proyectos/{p["slug"]}/{n:02d}.webp" alt="{e(alt)}" loading="lazy"></figure>'
            for n, c, alt in imgs)
        out.append(f'  <section class="galeria">{h2}<div class="galeria__grilla">{figs}</div></section>\n')
    ant = PROYECTOS[idx - 1] if idx > 0 else None
    sig = PROYECTOS[idx + 1] if idx < len(PROYECTOS) - 1 else None
    a = f'<a href="{ant["slug"]}.html">← {e(ant["titulo"])}</a>' if ant else '<a href="../index.html">← Todos los proyectos</a>'
    s = f'<a href="{sig["slug"]}.html">{e(sig["titulo"])} →</a>' if sig else '<a href="../index.html">Todos los proyectos →</a>'
    out.append(f'  <nav class="paginacion" aria-label="Otros proyectos">{a}{s}</nav>\n</main>\n')
    out.append(pie("Portafolio 2026", p["pag"]))
    return "".join(out)


def sobre_mi():
    return cabeza("Sobre mí — Valentina Bravo", "", "sobre") + """<main>
  <section class="sobre">
    <h1 class="cursiva">Hola!</h1>
    <div>
      <img class="foto" src="img/valentina.webp" alt="Retrato de Valentina Bravo">
      <p>Soy Valentina Bravo, futura diseñadora que busca participar en el diseño desde una perspectiva de bienestar y funcionalidad, con el propósito de mejorar la experiencia de las personas en su entorno sociocultural.</p>
      <p>Me interesan los proyectos que integran la experimentación con materiales y su configuración, junto con una comunicación coherente que permita potenciar su propósito y significado.</p>
    </div>
    <div>
      <h2>Habilidades</h2>
      <ul>
        <li>Conceptualización</li><li>Análisis e investigación</li><li>Prototipado de materiales</li><li>Fotografía y registro</li><li>Gestión de proyectos</li><li>Comunicación visual</li><li>Adaptabilidad</li>
      </ul>
      <ul>
        <li>Confección utilizando máquina de coser</li><li>Construcción utilizando máquinas de corte en madera</li>
      </ul>
      <h2>Formación académica</h2>
      <ul class="linea-tiempo">
        <li><b>2023 – actual</b>Diseño, Universidad Austral de Chile</li>
        <li><b>2023 – 2025</b>Bachillerato de Diseño, Universidad Austral de Chile</li>
        <li><b>2013 – 2022</b>Hampton College, Valdivia</li>
      </ul>
    </div>
    <div>
      <h2>Programas</h2>
      <ul><li>Figma</li><li>Illustrator</li><li>Photoshop</li><li>InDesign</li><li>Rhinoceros</li></ul>
      <h2>Idiomas</h2>
      <ul><li>Español: lengua materna</li><li>Inglés: avanzado</li></ul>
      <h2>Contacto</h2>
      <ul><li><a href="mailto:valentina.bravo01@alumnos.uach.cl">valentina.bravo01@alumnos.uach.cl</a></li><li><a href="https://www.instagram.com/valespooks/">@valespooks</a></li></ul>
    </div>
  </section>
</main>
""" + pie("Portafolio 2026", "02")


def contacto():
    mail = '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.5" aria-hidden="true"><rect x="3" y="5" width="18" height="14" rx="2"/><path d="m3 7 9 6 9-6"/></svg>'
    ig = '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.5" aria-hidden="true"><rect x="3" y="3" width="18" height="18" rx="5"/><circle cx="12" cy="12" r="4"/><circle cx="17.5" cy="6.5" r=".8" fill="currentColor"/></svg>'
    return cabeza("Contacto — Valentina Bravo", "", "contacto") + f"""<main>
  <section class="contacto">
    <div class="contacto__bloque">
      <h1>Muchas gracias por su atención</h1>
      <ul>
        <li>{mail}<a href="mailto:valentina.bravo01@alumnos.uach.cl">valentina.bravo01@alumnos.uach.cl</a></li>
        <li>{ig}<a href="https://www.instagram.com/valespooks/">@valespooks</a></li>
      </ul>
      <p class="cierre cursiva">Entremos en contacto!</p>
    </div>
  </section>
</main>
""" + pie("Portafolio 2026", "21")


def escribir(ruta, html):
    destino = RAIZ / ruta
    destino.parent.mkdir(parents=True, exist_ok=True)
    destino.write_text(html, encoding="utf-8")


if __name__ == "__main__":
    escribir("index.html", inicio())
    escribir("sobre-mi.html", sobre_mi())
    escribir("contacto.html", contacto())
    for i, p in enumerate(PROYECTOS):
        escribir(f"proyectos/{p['slug']}.html", proyecto(i))
    print("Listo:", 3 + len(PROYECTOS), "páginas")
