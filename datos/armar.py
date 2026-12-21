# -*- coding: utf-8 -*-
"""Arma clase-2/index.html: taller 2 del curso «IA generativa para entornos laborales» (módulos 2 y 3,
aprendizajes esperados 5 a 12), 4 horas, lunes 7-12-2026.

Uso (desde clase-2):  python datos/armar.py
Después:              python "%USERPROFILE%/.claude/skills/presentacion-web-clase/scripts/iconos.py" .

Toma algunas láminas del taller 1 (clase-1/index.html: equipo, acuerdos, Gemini, roles, receso, ticket, gracias),
las láminas de datos/l_*.py y las experiencias interactivas de datos/lamina-*.html (una por experiencia).
"""
import json
import re
import sys
from pathlib import Path

AQUI = Path(__file__).resolve().parent
sys.path.insert(0, str(AQUI))
from comunes import RAIZ, PLAN, C1  # noqa: E402
import l_apertura  # noqa: E402
import l_m2  # noqa: E402
import l_m3  # noqa: E402
import l_salas_cierre as lsc  # noqa: E402
from referencias import laminas_referencias, normalizar_citas  # noqa: E402
import acotada  # noqa: E402
import v3  # noqa: E402

# Versión acotada (lineamientos del 01-12-2026: menos láminas y tres hacks). False arma las 92 láminas originales.
ACOTADA = True
# Versión 3 (revisión lámina por lámina del 03-12-2026, datos/v3.py). False deja la versión acotada.
V3 = True

EXPERIENCIAS = ['curso', 'portada', 'audiencias', 'depura', 'planilla', 'privacidad']


# Las experiencias citan con las letras de cada tema del curso; aquí pasan a las de la lista de esta clase.
ARREGLOS_FUENTES = [
    (r'Google \(s\. f\.(?:-[a-j])?\),\s*«?SUMAR\.SI»?', 'Google (s. f.), «SUMAR.SI»'),
    (r'Microsoft \(s\. f\.(?:-[a-j])?\),\s*«?(?:Cambiar entre )?referencias relativas, absolutas y mixtas»?',
     'Microsoft (s. f.), «Cambiar entre referencias relativas, absolutas y mixtas»'),
    (r'Microsoft \(s\. f\.(?:-[a-j])?\),\s*«?[Ss]ugerencias para (?:crear y ofrecer )?una presentación eficaz»?',
     'Microsoft (s. f.), «Sugerencias para crear y ofrecer una presentación eficaz»'),
    (r'Hirst y Jepeal \(s\. f\.\),\s*«?MIT CommKit»?', 'Hirst y Jepeal (s. f.), «Slide design»'),
    (r'Google \(2026[a-j]?\),\s*«?Centro de privacidad de (?:las )?Apps con Gemini»?', 'Google (2026), «Centro de privacidad de las Apps con Gemini»'),
    (r'Ley 19\.628(?! \()', 'Ley 19.628 (1999)'),
    (r'Purdue University \(s\. f\.\),\s*Audience', 'Purdue University (s. f.), «Audience»'),
    (r'Carnegie Mellon University \(s\. f\.\),\s*Executive summaries', 'Carnegie Mellon University (s. f.), «Executive summaries»'),
]


def experiencia(nombre):
    """La lámina de una experiencia hecha aparte (datos/lamina-NOMBRE.html), o un aviso si todavía no está."""
    f = AQUI / f'lamina-{nombre}.html'
    if f.exists():
        s = f.read_text(encoding='utf-8')
        m = re.search(r'<section.*</section>', s, flags=re.S)
        s = m.group(0) if m else s

        def arreglar(mf):
            t = mf.group(0)
            for patron, nuevo in ARREGLOS_FUENTES:
                t = re.sub(patron, nuevo, t)
            return t
        return re.sub(r'<p class="fuente">.*?</p>', arreglar, s, flags=re.S)
    print(f'  falta datos/lamina-{nombre}.html: queda un aviso en su lugar')
    return ''


def cabecera():
    css = ['marca', 'motor', 'clase', 'reparos', 'equipo', 'experiencias', 'clase2']
    css += [f'exp-{n}' for n in EXPERIENCIAS if (RAIZ / 'css' / f'exp-{n}.css').exists()]
    css += ['v3', 'rendimiento']
    js = ['motor', 'experiencias'] + [f'exp-{n}' for n in EXPERIENCIAS if (RAIZ / 'js' / f'exp-{n}.js').exists()] + ['v3']
    enlaces = '\n'.join(f'<link rel="stylesheet" href="css/{c}.css">' for c in css)
    scripts = '\n'.join(f'<script src="js/{j}.js" defer></script>' for j in js)
    pref = '\n'.join(f'<link rel="prefetch" href="img/{i}">' for i in
                     ['etech-logo-latido-blanco.svg', 'etech-logo-encendido-blanco.svg'] +
                     [f'banner-modulo-{k}.jpg' for k in range(1, 7)])
    return f'''<!doctype html>
<html lang="es">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">
<title>Redactar e investigar con IA · Taller 2 · Módulos 2 y 3</title>
<meta name="description" content="Taller 2 del curso Inteligencia artificial (IA) generativa para entornos laborales (módulos 2 y 3, Empoderatech): redacción, prompting avanzado, presentaciones y planillas con IA; investigar, contrastar, informar y cuidar los datos, con las ocho prácticas evaluadas del aula.">
<meta name="theme-color" content="#00060F">
<meta property="og:title" content="Redactar e investigar con IA · Taller 2">
<meta property="og:description" content="Taller 2 · Módulos 2 y 3 · Empoderatech">
<meta property="og:image" content="img/og.jpg">
<link rel="icon" href="img/etech-isotipo.svg" type="image/svg+xml">
<link rel="preload" href="fonts/varela-round-latin-400-normal.woff2" as="font" type="font/woff2" crossorigin>
<link rel="preload" href="fonts/montserrat-latin-400-normal.woff2" as="font" type="font/woff2" crossorigin>
{enlaces}
{pref}
{scripts}
</head>'''


def config():
    cfg = {
        'id': 'taller-2-modulos-2-3',
        'titulo': 'Redactar e investigar con IA · Taller 2',
        'pie': {'logo': 'img/etech-logo-blanco.svg', 'alt': 'Empoderatech',
                'texto': 'IA generativa para entornos laborales · Módulos 2 y 3'},
        'plan': PLAN,
    }
    cuerpo = json.dumps(cfg, ensure_ascii=False, indent=2)
    # el plan, una línea por bloque (como en el taller 1)
    cuerpo = re.sub(r'\{\s+("bloque"[^{}]*?)\s+\}', lambda m: '{' + re.sub(r'\s*\n\s*', ' ', m.group(1)) + '}', cuerpo)
    return f'<script type="application/json" id="config-clase">\n{cuerpo}\n</script>'


def main():
    laminas = (l_apertura.laminas() + l_m2.laminas() + lsc.bloque_salas1() + l_m3.laminas()
               + lsc.bloque_salas2() + lsc.cierre())
    if ACOTADA:
        laminas = acotada.aplicar(laminas)
    if V3:
        laminas = v3.aplicar(laminas)
    salida = []
    for s in laminas:
        m = re.fullmatch(r'<!--EXP:([a-z-]+)-->', s.strip())
        if m:
            s = experiencia(m.group(1))
            if not s:
                continue
        salida.append(s)
    cuerpo = '\n\n'.join(salida)
    salida += laminas_referencias(cuerpo)
    cuerpo = '\n\n'.join(salida)
    cuerpo = normalizar_citas(cuerpo)

    # el contenedor y lo que va después de </main> salen del taller 1 (íconos y ventanas)
    i = C1.index('<main')
    abre = C1[i:C1.index('\n', C1.index('<div class="escenario"', i)) + 1]
    abre = abre.replace('Presentación: IA generativa y prompt básico, taller 1', 'Presentación: redactar e investigar con IA, taller 2')
    cola = C1[C1.index('</div>\n</main>'):] if '</div>\n</main>' in C1 else C1[C1.index('</main>'):]
    cola = re.sub(r'<template id="pop-[^"]+">.*?</template>\n?', '', cola, flags=re.S)
    if not V3:
        cola = cola.replace('</main>\n', '</main>\n\n' + l_apertura.POP_GANCHO + '\n', 1)
    cola = re.sub(r'<!--ICONOS-->.*?<!--/ICONOS-->', '<!--ICONOS--><!--/ICONOS-->', cola, flags=re.S)
    # íconos que solo usan las experiencias en su JavaScript (el armador de íconos lee solo este archivo)
    extra = []
    for n in EXPERIENCIAS:
        f = RAIZ / 'js' / f'exp-{n}.js'
        if f.exists():
            extra += re.findall(r'#i-([a-z0-9-]+)', f.read_text(encoding='utf-8'))
    extra = sorted(set(extra))
    comentario = ('<!-- Íconos que usan las experiencias desde su JavaScript: '
                  + ' '.join(f'<use href="#i-{x}"/>' for x in extra) + ' -->\n') if extra else ''

    body = f'''<body>
<!-- Taller 2 del curso «IA generativa para entornos laborales» (módulos 2 y 3, aprendizajes esperados 5 a 12), 4 horas.
     Se arma con datos/armar.py (no editar a mano lo que sale de ahí). Experiencias interactivas: js/experiencias.js
     (base) y js/exp-*.js. -->
{config()}

{abre}
{cuerpo}

{cola.replace('<svg width="0"', comentario + '<svg width="0"', 1)}'''
    html = cabecera() + '\n' + body
    import relator  # lámina de espera con EMPO, datos del relator en la portada y su ficha en el equipo (21-12)
    html = relator.aplicar(html)
    (RAIZ / 'index.html').write_text(html, encoding='utf-8')
    n = len(re.findall(r'<section class="slide', html))
    print(f'index.html armado: {n} láminas')
    # el sprite de íconos se vuelve a armar cada vez (armar.py deja el bloque vacío)
    import subprocess
    iconos = Path.home() / '.claude' / 'skills' / 'presentacion-web-clase' / 'scripts' / 'iconos.py'
    r = subprocess.run([sys.executable, str(iconos), str(RAIZ)], capture_output=True, text=True, encoding='utf-8')
    print((r.stdout or r.stderr).strip().splitlines()[0] if (r.stdout or r.stderr) else 'iconos: sin salida')


if __name__ == '__main__':
    main()
