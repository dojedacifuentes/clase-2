# -*- coding: utf-8 -*-
"""Noticias de IA de la semana: el botón discreto de la lámina 1 abre esta ventana.

Pedido del 07-12-2026: «un botón pequeño escondido que abra "noticias de IA" y salgan novedades de IA durante la
semana». Para sumar una noticia se agrega un diccionario a NOTICIAS (la más nueva, primero) y se corre armar.py.
Cada noticia: fecha, título, bajada, puntos (lo que importa, en frases cortas), ojo (opcional), fuentes
[(texto, enlace)] y visual (HTML propio, opcional). Solo hechos leídos en la fuente, con su enlace.
"""

SEMANA = 'Semana del 1 al 7 de diciembre de 2026'

# Ilustración propia (no son los personajes de OpenAI): tres dots de ejemplo y de dónde saca lo que sabe de ti.
DOTS = '''<div class="nt-dots" role="img" aria-label="Esquema: un dot con forma de nube y otros dos diseños; se alimenta de tus conversaciones anteriores, la memoria de ChatGPT y las aplicaciones que conectas, y te propone cómo ayudarte">
  <div class="nt-fila">
    <svg class="nt-dot" viewBox="0 0 120 100" aria-hidden="true"><path d="M60 16 104 86H16Z" fill="#8B6CFF" stroke="#8B6CFF" stroke-width="16" stroke-linejoin="round"/><ellipse cx="50" cy="62" rx="4.5" ry="6.5" fill="#14161C"/><ellipse cx="70" cy="62" rx="4.5" ry="6.5" fill="#14161C"/><path d="M46 88l14 6-14 6zM74 88l-14 6 14 6z" fill="#FFD166"/></svg>
    <svg class="nt-dot nt-nube" viewBox="0 0 150 110" aria-hidden="true"><ellipse cx="80" cy="18" rx="30" ry="11" fill="#FF6B8B"/><rect x="77" y="3" width="5" height="9" rx="2.5" fill="#FF6B8B"/><circle cx="46" cy="66" r="26" fill="#fff"/><circle cx="76" cy="50" r="33" fill="#fff"/><circle cx="108" cy="68" r="24" fill="#fff"/><rect x="34" y="62" width="88" height="32" rx="16" fill="#fff"/><ellipse cx="66" cy="66" rx="5" ry="7.5" fill="#14161C"/><ellipse cx="90" cy="66" rx="5" ry="7.5" fill="#14161C"/><path d="M70 80q8 6 16 0" fill="none" stroke="#14161C" stroke-width="3" stroke-linecap="round"/></svg>
    <svg class="nt-dot" viewBox="0 0 120 100" aria-hidden="true"><rect x="16" y="20" width="88" height="72" rx="34" fill="#2ED3A6"/><circle cx="46" cy="54" r="12" fill="none" stroke="#14161C" stroke-width="4"/><circle cx="76" cy="54" r="12" fill="none" stroke="#14161C" stroke-width="4"/><path d="M58 54h6" stroke="#14161C" stroke-width="4"/><circle cx="46" cy="55" r="4" fill="#14161C"/><circle cx="76" cy="55" r="4" fill="#14161C"/></svg>
  </div>
  <p class="nt-pie">Ilustración propia · cada dot se personaliza: forma, color, ojos, lentes y accesorios</p>
  <div class="nt-con"><span>Tus conversaciones anteriores</span><span>La memoria de ChatGPT</span><span>Las aplicaciones que conectas</span></div>
  <p class="nt-baja" aria-hidden="true">↓</p>
  <p class="nt-sug">Te propone cómo ayudarte, <b>antes de que se lo pidas</b></p>
</div>'''

NOTICIAS = [
    {
        'fecha': '2 de diciembre',
        'titulo': 'Llegaron los dots a ChatGPT',
        'bajada': 'Un asistente personal que vive dentro de ChatGPT y sigue trabajando cuando cierras el chat.',
        'puntos': [
            '<b>Qué es:</b> un agente con su propio computador en la nube. Vigila, investiga y te avisa.',
            '<b>Te conoce:</b> usa tus conversaciones anteriores, la memoria de ChatGPT y sus propias notas.',
            '<b>Te propone:</b> busca cómo ayudarte sin que lo pidas; para actuar, espera tu aprobación.',
            '<b>Desde el 2 de diciembre</b> llega al plan Plus, de a poco.',
        ],
        'ojo': 'tú eliges qué aplicaciones conecta. En «Actividad» ves lo que hace y lo detienes.',
        'fuentes': [
            ('OpenAI (2026, 2 de diciembre), «Bringing dots to more people in ChatGPT»', 'https://openai.com/index/bringing-dots-to-more-people-in-chatgpt/'),
            ('OpenAI (s. f.), «Meet dots»', 'https://learn.chatgpt.com/docs/dots.md'),
        ],
        'visual': DOTS,
    },
]


def boton():
    """El botón discreto de la lámina 1 (solo en la web)."""
    return ('<button type="button" class="v3-noticias solo-web no-pptx" data-popup="noticias" aria-label="Noticias de IA" '
            'title="Noticias de IA"><i aria-hidden="true"></i><span>Noticias de IA</span></button>')


def _noticia(n):
    puntos = ''.join(f'<li>{p}</li>' for p in n['puntos'])
    ojo = f'<p class="nt-ojo"><span aria-hidden="true">👀</span><span><b>Ojo:</b> {n["ojo"]}</span></p>' if n.get('ojo') else ''
    fts = ' · '.join(f'<a href="{u}" target="_blank" rel="noopener">{t}</a>' for t, u in n.get('fuentes', []))
    fts = f'<p class="nt-fuente">Fuentes: {fts}.</p>' if fts else ''
    vis = f'<div class="nt-vis">{n["visual"]}</div>' if n.get('visual') else ''
    cls = 'nt' if vis else 'nt nt-sola'
    return f'''<article class="{cls}">
  <div class="nt-txt">
    <p class="nt-fecha">{n['fecha']}</p>
    <h3>{n['titulo']}</h3>
    <p class="nt-bajada">{n['bajada']}</p>
    <ul>{puntos}</ul>
    {ojo}
    {fts}
  </div>
  {vis}
</article>'''


def ventana():
    """La ventana con las noticias (el motor la abre con data-popup="noticias")."""
    cuerpo = '\n'.join(_noticia(n) for n in NOTICIAS)
    return f'''<template id="pop-noticias"><div class="pop-ancho nts">
  <p class="kicker">Noticias de IA · {SEMANA}</p>
  {cuerpo}
</div></template>'''


def para_notas():
    return ('Abajo a la izquierda hay un punto discreto: abre «Noticias de IA» (' + '; '.join(n['titulo'] for n in NOTICIAS) +
            '). Úsalo mientras se conectan o para abrir la conversación.')
