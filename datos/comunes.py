# -*- coding: utf-8 -*-
"""Piezas comunes del armador del taller 2 (clase-2). Las usan l_*.py y armar.py."""
import re
from pathlib import Path

RAIZ = Path(__file__).resolve().parent.parent
C1 = (RAIZ.parent / 'clase-1' / 'index.html').read_text(encoding='utf-8')
# Sin la lámina de espera de EMPO (21-12), para que los números de c1() sigan siendo los del taller 1.
C1S = [s for s in re.findall(r'(<section[^>]*>.*?</section>)', C1, flags=re.S) if 'class="slide espera"' not in s]


def c1(n):
    """La lámina n del taller 1 (clase-1/index.html), tal cual."""
    return C1S[n - 1]


AULA = 'https://formacion.empoderatech.com/course/view.php?id=2'
GEMINI = 'https://gemini.google.com/app'

# Bloques del plan: el texto de data-parte tiene que ser idéntico al del plan.
B = {
    'ap': 'Apertura',
    'm2t1': 'M2 · Tema 1 · Redacción y comunicación con IA',
    'm2t2': 'M2 · Tema 2 · Prompting avanzado para textos',
    'm2t3': 'M2 · Tema 3 · Presentaciones con IA',
    'm2t4': 'M2 · Tema 4 · Planillas de cálculo con IA',
    's1': 'Salas 1 · Entregas del módulo 2',
    'p1': 'Plenaria 1',
    'rec': 'Receso',
    'm3t1': 'M3 · Tema 1 · Herramientas de IA para investigar',
    'm3t2': 'M3 · Tema 2 · Recopilar, validar y sintetizar',
    'm3t3': 'M3 · Tema 3 · Organizar y presentar información',
    'm3t4': 'M3 · Tema 4 · Análisis crítico y privacidad',
    's2': 'Salas 2 · Entregas del módulo 3',
    'p2': 'Plenaria 2',
    'ci': 'Cierre',
}

PLAN = [
    {"bloque": B['ap'], "min": 10},
    {"bloque": B['m2t1'], "min": 9, "corto": "M2 · Tema 1"},
    {"bloque": B['m2t2'], "min": 9, "color": "p2", "corto": "M2 · Tema 2"},
    {"bloque": B['m2t3'], "min": 8, "color": "p4", "corto": "M2 · Tema 3"},
    {"bloque": B['m2t4'], "min": 8, "color": "p2", "corto": "M2 · Tema 4"},
    {"bloque": B['s1'], "min": 63, "color": "p3", "tipo": "actividad", "corto": "Salas 1"},
    {"bloque": B['p1'], "min": 4, "color": "p3", "corto": "Plenaria"},
    {"bloque": B['rec'], "min": 20, "tipo": "receso", "corto": "Receso"},
    {"bloque": B['m3t1'], "min": 9, "corto": "M3 · Tema 1"},
    {"bloque": B['m3t2'], "min": 8, "color": "p2", "corto": "M3 · Tema 2"},
    {"bloque": B['m3t3'], "min": 10, "color": "p4", "corto": "M3 · Tema 3"},
    {"bloque": B['m3t4'], "min": 10, "color": "p2", "corto": "M3 · Tema 4"},
    {"bloque": B['s2'], "min": 63, "color": "p3", "tipo": "actividad", "corto": "Salas 2"},
    {"bloque": B['p2'], "min": 4, "color": "p3", "corto": "Plenaria"},
    {"bloque": B['ci'], "min": 5},
]

# Las ocho entregas del día: (módulo, tema, nombre del tema, nombre de la práctica evaluada en el aula)
ENTREGAS = [
    (2, 1, 'Redacción y comunicación con IA', 'Un texto de tu semana, revisado antes de enviarlo'),
    (2, 2, 'Prompting avanzado para textos', 'Tu plantilla, versión 1 y versión 2'),
    (2, 3, 'Presentaciones con IA', 'Depura una presentación de tu trabajo'),
    (2, 4, 'Planillas de cálculo con IA', 'Una fórmula para tu planilla, comprobada'),
    (3, 1, 'Herramientas de IA para investigar', 'Una pregunta real de tu cargo'),
    (3, 2, 'Recopilar, validar y sintetizar', 'Contrasta lo que levantaste en tu trabajo'),
    (3, 3, 'Organizar y presentar información', 'Un informe breve para tu jefatura'),
    (3, 4, 'Análisis crítico y privacidad', 'El mapa de la información de tu cargo'),
]


def ico(nombre):
    return f'<svg class="i"><use href="#i-{nombre}"/></svg>'


def notas(*parrafos):
    return '<aside class="notas">' + ''.join(f'<p>{p}</p>' for p in parrafos) + '</aside>'


def fuente(texto):
    return f'<p class="fuente">{texto}</p>'


def seccion(parte, num, kicker, titulo, lead, img, nts):
    return f'''<section class="slide seccion" data-titulo="{titulo}" data-parte="{parte}">
  <img class="fondo-img tenue" src="img/{img}" alt="">
  <div class="sec-cont">
    <p class="sec-num no-pptx anim" aria-hidden="true">{num}</p>
    <div class="sec-txt">
      <p class="kicker anim" style="--d:1">{kicker}</p>
      <h1 class="titulo-xl anim" style="--d:2">{titulo}</h1>
      <p class="lead anim" style="--d:3">{lead}</p>
    </div>
  </div>
  {nts}
</section>'''


def pregunta(parte, titulo, q, nts):
    return f'''<section class="slide pregunta-sola" data-titulo="{titulo}" data-parte="{parte}">
  <div class="ps">
    <p class="ps-signo no-pptx" aria-hidden="true">?</p>
    <h1 class="ps-q anim">{q}</h1>
    <p class="ps-chat anim" style="--d:1">{ico('message-circle')}<span>Responde en el chat</span></p>
  </div>
  {nts}
</section>'''


def tu_entrega(parte, mod, tema, nombre, texto, criterios, nts):
    """La práctica evaluada del tema: el texto de «Lo que entregas» del aula, tal cual, y su rúbrica resumida."""
    crit = '\n      '.join(f'<div class="criterio"><p class="peso">{p}</p><p>{t}</p></div>' for p, t in criterios)
    return f'''<section class="slide" data-titulo="Tu entrega: {nombre}" data-parte="{parte}">
  <header class="cab"><p class="kicker">Módulo {mod} · Tema {tema} · Lo usas en tu entrega</p><h1>Tu entrega: {nombre[0].lower() + nombre[1:]}</h1></header>
  <div class="dos-col crece" style="--cols:minmax(0,1.12fr) minmax(0,1fr);--gap:26px;--alinea:stretch">
    <article class="card col anim" style="--d:1">
      <p class="mini-et">Lo que entregas</p>
      <p class="entrega-txt">{texto}</p>
      <p class="donde-aula">{ico('upload')}<span>Aula · Módulo {mod} · Tema {tema} · Entrega y revisión docente</span></p>
    </article>
    <article class="card col anim" style="--d:2">
      <p class="mini-et">Cómo se evalúa</p>
      {crit}
    </article>
  </div>
  {nts}
</section>'''
