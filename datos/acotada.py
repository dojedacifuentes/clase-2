# -*- coding: utf-8 -*-
"""Versión acotada del taller 2 (lineamientos del 01-12-2026): menos láminas, más conversación y tres hacks de IA.

No borra láminas de los l_*.py: las saca de la lista al armar (DESCARTAR), cambia el lead de las portadillas por la
pregunta que antes iba sola (la portadilla abre la conversación) e inserta los hacks. La versión completa queda en
el historial (commit cbbf643) y vuelve con ACOTADA = False en armar.py.
"""
import re

import l_hacks

DESCARTAR = {
    # Apertura: los aprendizajes ya están en «¿Dónde estamos?»; las reglas pasan a «Hoy te llevas ocho entregas»
    'Objetivos de la clase', 'Aprendizajes esperados del módulo 2', 'Aprendizajes esperados del módulo 3',
    'Reglas de las entregas', 'Acuerdos de la sesión',
    # Las preguntas solas pasan a ser el lead de su portadilla
    '¿Le escribes igual a todos?', '¿Te responde lo mismo?', '¿Qué hace que una presentación aburra?',
    '¿Cómo sabes que una suma está bien?', '¿Dónde buscas primero?', '¿Ya está comprobado?',
    '¿Qué lee primero tu jefatura?', '¿Qué nunca pegarías?',
    # Módulo 2: queda un concepto, la experiencia o la participación, y la entrega
    'Cómo pedirle un texto a la IA', 'Antes de enviar, revisa', 'Una plantilla que se reutiliza',
    'De la versión 1 a la versión 2', 'Una historia en seis láminas', 'Dos caminos gratuitos',
    'Dos funciones y un signo', 'Comprueba antes de confiar',
    # Módulo 3
    'Del tema a la pregunta específica', 'Registra la fuente, no la herramienta', 'Coincidir no basta',
    'Resumir no es sintetizar', 'Del tema al mensaje', 'Evalúa la respuesta: tres preguntas',
    'Personal, sensible o confidencial',
    # Salas, plenarias y cierre
    'Entregas del módulo 2', 'Entregas del módulo 3', 'Cómo trabajan en la sala',
    '¿Dónde se suben las entregas del módulo 2?', '¿Dónde se suben las entregas del módulo 3?',
    'Con la rúbrica: módulo 2', 'Con la rúbrica: módulo 3', 'Lo que queda de los módulos 2 y 3',
    # Cierre de 5 minutos (02-12): la fecha del taller 3 pasa al encargo
    'La próxima clase',
}

PREGUNTA = {
    'Redacción y comunicación con IA': '¿Le escribes igual a tu jefatura que a un proveedor?',
    'Prompting avanzado para textos': 'Si le pides lo mismo dos veces, ¿te responde lo mismo?',
    'Presentaciones con IA': '¿Qué hace que una presentación te aburra?',
    'Planillas de cálculo con IA': '¿Cómo sabes que una suma de tu planilla está bien?',
    'Herramientas de IA para investigar': '¿Dónde buscas primero cuando necesitas averiguar algo?',
    'Recopilar, validar y sintetizar': 'Si tres páginas dicen lo mismo, ¿ya está comprobado?',
    'Organizar y presentar información': 'Tu jefatura tiene dos minutos: ¿qué debería leer primero?',
    'Análisis crítico y privacidad': '¿Qué nunca pegarías en un chat de IA?',
}

# Con salas de una hora (02-12-2026), los hacks de cada módulo se muestran al abrir su sala, después de la
# demostración en vivo: cada persona los usa en sus entregas. Los temas quedan en 10 minutos.
DESPUES_DE = {
    'Demostración en vivo: módulo 2': ('m2', 's1'),
    'Demostración en vivo: módulo 3': ('m3', 's2'),
    'Lo que nos llevamos': 'resumen',
}


def _despues(t):
    clave = DESPUES_DE[t]
    if clave == 'resumen':
        return [l_hacks.resumen()]
    from comunes import B
    mod, sala = clave
    return [l_hacks.hack(h[0], parte=B[sala]) for h in l_hacks.HACKS if h[1].startswith(mod)]


def titulo(s):
    m = re.search(r'data-titulo="([^"]*)"', s)
    return m.group(1) if m else ''


def _portadilla(s):
    t = titulo(s)
    if 'class="slide seccion"' not in s or t not in PREGUNTA:
        return s
    s = re.sub(r'<p class="lead anim" style="--d:3">.*?</p>',
               f'<p class="lead sec-pregunta anim" style="--d:3">{PREGUNTA[t]}</p>'
               f'<p class="ps-chat sec-chat anim" style="--d:4"><svg class="i"><use href="#i-message-circle"/></svg><span>Responde en el chat</span></p>',
               s, count=1, flags=re.S)
    return s.replace('<aside class="notas">',
                     '<aside class="notas"><p><b>Abre con la pregunta:</b> que respondan en el chat y conversa un par de minutos antes de explicar.</p>', 1)


def _ajustes(s):
    t = titulo(s)
    if t == 'Lo que nos llevamos':
        s = s.replace('El taller 3 parte con esta pregunta:', 'El taller 3 (lunes 14 de diciembre, 18:00, módulos 4 y 5) parte con esta pregunta:', 1)
    if t == 'Hoy te llevas ocho entregas':
        s = re.sub(r'<div class="banda anim" style="--d:9">.*?</div>',
                   '<div class="banda anim" style="--d:9"><span class="ico-b">📌</span><p><b>Las reglas de siempre:</b> PDF o Word (la planilla, .xlsx o enlace) · solo datos inventados · se aprueba con 60 puntos y tienes un reenvío.</p></div>',
                   s, count=1, flags=re.S)
        s = s.replace('<aside class="notas">', '<aside class="notas"><p>Son las reglas del módulo 1: rúbrica de tres criterios (45, 45 y 10 %), cada entrega en «Entrega y revisión docente» de su tema, nota y comentario en hasta 3 días hábiles. Con datos reales queda en 0 puntos y se reenvía.</p>', 1)
    if t.startswith('Abre tus plantillas'):
        mod = '2' if 'módulo 2' in t else '3'
        s = s.replace('</a>\n      <div class="acciones',
                      f'</a>\n      <p class="ds-pasos anim" style="--d:3">Se suben en el aula: <b>Módulo {mod} → su tema → «Entrega y revisión docente»</b> → «Agregar entrega» → «Guardar cambios».</p>\n      <div class="acciones', 1)
    if t == 'Misión: entregas del módulo 2':
        s = s.replace('</div>\n  </div>\n  \n',
                      '</div>\n  </div>\n  <p class="mis4-roles">En la sala: una persona facilita, otra comparte su avance y otra revisa con la rúbrica.</p>\n', 1)
    return s


def aplicar(laminas):
    salida = []
    for s in laminas:
        if s.strip().startswith('<!--EXP:'):
            salida.append(s)
            continue
        t = titulo(s)
        if t in DESCARTAR:
            continue
        s = _ajustes(_portadilla(s))
        salida.append(s)
        if t in DESPUES_DE:
            salida.extend(_despues(t))
    return salida
