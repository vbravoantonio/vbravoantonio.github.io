# Sistema de diseño — valentinabravo.cl

Basado en el portafolio impreso de Valentina (PORTAFOLIO 2026).

## Color
- Rosa acento `#ff2991`: palabra "diseño", estado activo de la navegación, contornos de números.
- Rosa claro `#ff99ca`: líneas, barra del texto, títulos de galería.
- Café `#362315`: títulos y texto. Gris café `#7a6e66`: texto secundario.
- Degradado de portada y contacto: rosa pálido → blanco (`#f9dbe8 → #faf8fb`).
- Fondo de páginas: blanco.

## Tipografía
- Títulos: Inter Tight cursiva 600 (lo más parecido libre a los títulos del PDF).
- Texto: Instrument Sans 400/500.
- Números de categoría: contorno rosa, sin relleno.
- Fuentes guardadas en `fuentes/` (no dependen de Google).

## Layout
- Inicio: portada con degradado "PORTAFOLIO 2026" + 4 categorías (01–04), cada una con grilla de 4 columnas (2 en celular) de objetos recortados sobre blanco.
- Proyecto = lámina: etiqueta de categoría con línea, imagen principal, título en cursiva y texto con barra rosa (se alterna izquierda/derecha como en el PDF), luego galerías con título rosa, y abajo "Portafolio 2026" + número de página.
- Sobre mí = página "HOLA!" del PDF. Contacto = última página del PDF.

## Cómo editar
Los textos y la lista de proyectos están en `herramientas/generar.py`. Después de cambiarlos:
`python3 herramientas/generar.py`
Imágenes en `img/proyectos/<proyecto>/01.webp, 02.webp…` (01 = portada).
