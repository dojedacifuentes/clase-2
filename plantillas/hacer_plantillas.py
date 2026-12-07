"""Plantillas en blanco para las ocho entregas del taller 2 (módulos 2 y 3).

    python plantillas/hacer_plantillas.py      # deja entrega-m2-1.docx … entrega-m3-4.docx y entrega-m2-4.xlsx en esta carpeta

Las partes siguen el «Lo que entregas» de cada práctica evaluada del aula
(curso-ia-generativa-laboral/actividades/M2-AE*.md y M3-AE*.md). Son las mismas de entregas.js (formulario en línea
que descarga Word, PDF o la planilla): si cambias una, cambia la otra. ENTREGAS tiene la misma forma que
window.PLANTILLAS.entregas, así se pueden comparar las dos.

La entrega del tema 4 del módulo 2 se sube como planilla: su plantilla en blanco es entrega-m2-4.xlsx, armada con el
mismo XML que planilla.js (zip sin comprimir), no un Word.
"""
import math
import re
import unicodedata
import zipfile
from datetime import datetime, timezone
from pathlib import Path
from xml.sax.saxutils import escape

from docx import Document
from docx.enum.table import WD_TABLE_ALIGNMENT
from docx.oxml import OxmlElement
from docx.oxml.ns import qn
from docx.shared import Cm, Pt, RGBColor

AQUI = Path(__file__).resolve().parent
FRAMBUESA = RGBColor(0xBE, 0x34, 0x55)
NOCHE = RGBColor(0x0B, 0x1F, 0x3A)
GRIS = RGBColor(0x5E, 0x6B, 0x7D)
LETRA = 'Arial'

CURSO = 'IA generativa para entornos laborales'
DATOS = 'cambia nombres, RUT, montos y documentos por datos inventados.'
EN_EL_AULA = 'en «Entrega y revisión docente» de su tema.'
GUIA_PLANTILLA = ('ROL: …    TAREA: …    RESTRICCIONES (técnica 1): …    EJEMPLOS (técnica 2): …    '
                  'DATOS: [lo que cambia cada vez]')


def filas(nombre, cuantas, opcionales_desde=None):
    out = []
    for i in range(1, cuantas + 1):
        f = {'rotulo': f'{nombre} {i}'}
        if opcionales_desde and i >= opcionales_desde:
            f['opcional'] = True
        out.append(f)
    return out


def numeradas(nombre, cuantas, opcionales_desde=None):
    out = []
    for i, f in enumerate(filas(nombre, cuantas, opcionales_desde), start=1):
        g = {'rotulo': f'{i}.', 'nombre': f['rotulo']}
        if f.get('opcional'):
            g['opcional'] = True
        out.append(g)
    return out


ENTREGAS = [
    # ---------------- Módulo 2 ----------------
    {
        'id': 'm2-1', 'modulo': 2, 'tema': 1, 'temaNombre': 'Redacción y comunicación con IA',
        'titulo': 'Un texto de tu semana, revisado antes de enviarlo',
        'archivo': 'Texto-revisado',
        'bajada': 'Tu texto de esta semana (un correo, una minuta o un informe) en su versión final, con arriba para '
                  'quién es y abajo dos líneas: el tono y el registro que ajustaste, y lo que corregiste.',
        'partes': [
            {'tipo': 'caja', 'id': 'para-quien', 'alto': 0.9, 'titulo': 'Para quién es',
             'nota': 'quién lo va a leer, y si es un correo, una minuta o un informe'},
            {'tipo': 'caja', 'id': 'texto', 'alto': 13.4, 'titulo': 'Tu texto, en su versión final',
             'nota': 'el objetivo en las primeras líneas y cada dato igual a tus apuntes'},
            {'tipo': 'caja', 'id': 'tono', 'alto': 0.9, 'titulo': 'El tono y el registro que ajustaste',
             'nota': 'una línea: cómo suena y si va de usted o de tú'},
            {'tipo': 'caja', 'id': 'corregiste', 'alto': 0.9, 'titulo': 'Lo que corregiste',
             'nota': 'una línea: por ejemplo, un dato que agregó la IA'},
        ],
        'aviso': DATOS + ' Una página, en PDF o Word, ' + EN_EL_AULA + ' No subas los borradores.',
    },
    {
        'id': 'm2-2', 'modulo': 2, 'tema': 2, 'temaNombre': 'Prompting avanzado para textos',
        'titulo': 'Tu plantilla, versión 1 y versión 2',
        'archivo': 'Plantilla-version-1-y-2',
        'paginas': 2,
        'bajada': 'Tu plantilla para un texto que repites en tu trabajo, en versión 1 y versión 2, con 2 técnicas '
                  'marcadas (ejemplos, restricciones o encadenamiento de pasos), y el texto que generó cada versión.',
        'partes': [
            {'tipo': 'caja', 'id': 'texto-base', 'alto': 1.6, 'soloEnLinea': True, 'titulo': 'El texto que repites',
             'nota': 'tu punto de partida: qué texto es y a quién va; sobre él armas tu plantilla'},
            {'tipo': 'caja', 'id': 'version-1', 'alto': 4.6, 'guia': GUIA_PLANTILLA, 'titulo': 'Plantilla · versión 1',
             'nota': 'secciones separadas, corchetes en lo que cambia y el nombre de cada técnica donde la usaste'},
            {'tipo': 'caja', 'id': 'texto-1', 'alto': 3.7, 'titulo': 'Texto que generó la versión 1',
             'nota': 'en un chat nuevo, con datos inventados'},
            {'tipo': 'caja', 'id': 'version-2', 'alto': 4.6, 'guia': GUIA_PLANTILLA, 'titulo': 'Plantilla · versión 2',
             'nota': 'cambia una sola cosa de la versión 1 y deja marcadas las 2 técnicas'},
            {'tipo': 'caja', 'id': 'texto-2', 'alto': 3.7, 'titulo': 'Texto que generó la versión 2',
             'nota': 'en un chat nuevo y con los mismos datos: misma estructura, mismo tono y los datos pedidos'},
        ],
        'aviso': DATOS + ' De 1 a 2 páginas, en PDF o Word, ' + EN_EL_AULA,
    },
    {
        'id': 'm2-3', 'modulo': 2, 'tema': 3, 'temaNombre': 'Presentaciones con IA',
        'titulo': 'Depura una presentación de tu trabajo',
        'archivo': 'Guion-de-tu-presentacion',
        'paginas': 'tres',
        'bajada': 'El guion de tu presentación, en tres páginas: tu audiencia y tu mensaje clave, el texto de tus 6 láminas '
                  'ya depurado y tu nota de depuración. Lo subes a una IA (Gamma, Gemini Canvas, ChatGPT o Claude) para que arme '
                  'las láminas, y exportas la presentación a PDF: ese PDF es el que subes al aula.',
        'partes': [
            {'tipo': 'seccion', 'titulo': 'Página 1 · Antes de tus láminas', 'nota': 'será tu primera lámina'},
            {'tipo': 'caja', 'id': 'audiencia', 'alto': 1.6, 'titulo': 'Audiencia',
             'nota': 'quién va a ver tu presentación y qué le importa'},
            {'tipo': 'caja', 'id': 'mensaje', 'alto': 1.6, 'titulo': 'Mensaje clave',
             'nota': 'una oración con verbo que afirme algo; cada lámina debe apoyarlo'},
            {'tipo': 'seccion', 'salto': True, 'titulo': 'Página 2 · Tus 6 láminas', 'nota': 'la IA convierte cada fila en una lámina'},
            {'tipo': 'tabla', 'id': 'esquema', 'alto': 1.5, 'titulo': 'Tus 6 láminas, ya depuradas',
             'nota': 'un título que diga su conclusión y hasta 3 viñetas de una línea; la lámina 6 dice qué le pides a tu audiencia',
             'columnas': [
                 {'encabezado': '', 'ancho': 2.4, 'rotulo': True},
                 {'encabezado': 'Título (su conclusión)', 'ancho': 6.4},
                 {'encabezado': 'Viñetas (hasta 3, de una línea)', 'ancho': 8.7},
             ],
             'filas': filas('Lámina', 6)},
            {'tipo': 'seccion', 'salto': True, 'titulo': 'Página 3 · Después de tus láminas', 'nota': 'será tu última lámina'},
            {'tipo': 'tabla', 'id': 'depuracion', 'alto': 2.6, 'titulo': 'Nota de depuración',
             'nota': '3 cosas que arreglaste de lo que generó la IA, como un párrafo que pasaste a viñetas o una cifra sin respaldo que borraste',
             'columnas': [
                 {'encabezado': '', 'ancho': 2.4, 'rotulo': True},
                 {'encabezado': 'Lo que había', 'ancho': 7.55},
                 {'encabezado': 'Lo que hice', 'ancho': 7.55},
             ],
             'filas': filas('Arreglo', 3)},
        ],
        'aviso': DATOS + ' Este guion es para la IA: lo que subes al aula es tu presentación exportada a PDF, ' + EN_EL_AULA,
    },
    {
        'id': 'm2-4', 'modulo': 2, 'tema': 4, 'temaNombre': 'Planillas de cálculo con IA',
        'titulo': 'Una fórmula para tu planilla, comprobada',
        'archivo': 'Formula-comprobada',
        'formato': 'planilla',
        'bajada': 'Una planilla con una tabla de prueba de datos inventados y, en la misma hoja, tu pregunta, tu '
                  'comprobación a mano, la fórmula que propuso la IA y el error que encontraste o corregiste.',
        'partes': [
            {'tipo': 'caja', 'id': 'pregunta', 'alto': 0.9, 'titulo': 'Tu pregunta',
             'nota': 'en una línea: algo que hoy respondes a mano, como cuánto suma un tipo de gasto o cuántas unidades quedan'},
            {'tipo': 'planilla', 'id': 'tabla-prueba', 'columnas': 6, 'filas': 8, 'titulo': 'Tabla de prueba',
             'nota': 'de 5 a 8 filas, con tus columnas y datos inventados'},
            {'tipo': 'caja', 'id': 'a-mano', 'alto': 1.2, 'titulo': 'Tu comprobación a mano',
             'nota': 'el resultado que calculaste antes de pedir la fórmula, y cómo lo sacaste'},
            {'tipo': 'caja', 'id': 'formula', 'alto': 0.9, 'comoTexto': True, 'resultado': True,
             'titulo': 'La fórmula que propuso la IA',
             'nota': 'tal como te la dio; al pedirla, dile el programa, el separador, qué hay en cada columna, desde qué fila y en qué celda va'},
            {'tipo': 'tabla', 'id': 'error', 'alto': 1.2, 'sinEncabezado': True, 'titulo': 'El error que encontraste o corregiste',
             'nota': 'cambia un dato y mira si el resultado cambia como esperabas, o lee la fórmula en una celda copiada; '
                     'si no hallas ninguno, quita los signos $, copia la fórmula y corrige lo que cambió',
             'columnas': [
                 {'encabezado': '', 'ancho': 4, 'rotulo': True},
                 {'encabezado': '', 'ancho': 13.5},
             ],
             'filas': [{'rotulo': 'Qué estaba mal'}, {'rotulo': 'Cómo lo detectaste'}, {'rotulo': 'Qué cambiaste'}]},
        ],
        'aviso': 'usa solo datos inventados, sin nombres, RUT, montos ni documentos reales. Sube esta planilla .xlsx, '
                 'o el enlace de tu hoja abierto a cualquier persona con el enlace, ' + EN_EL_AULA,
    },

    # ---------------- Módulo 3 ----------------
    {
        'id': 'm3-1', 'modulo': 3, 'tema': 1, 'temaNombre': 'Herramientas de IA para investigar',
        'titulo': 'Una pregunta real de tu cargo',
        'archivo': 'Pregunta-real-de-tu-cargo',
        'bajada': 'Una pregunta real de tu cargo, convertida en dos preguntas específicas sobre un problema de tu '
                  'sector, y una tabla con 4 fuentes halladas con 2 herramientas de IA, con su cita.',
        'partes': [
            {'tipo': 'caja', 'id': 'pregunta', 'alto': 1.3, 'titulo': 'Tu pregunta real',
             'nota': 'sobre un problema de tu sector: algo que te conviene averiguar para tu trabajo'},
            {'tipo': 'tabla', 'id': 'especificas', 'alto': 1.2, 'sinEncabezado': True, 'titulo': 'Dos preguntas específicas',
             'nota': 'que acoten el tema, el lugar o el período y se respondan buscando información',
             'columnas': [
                 {'encabezado': '', 'ancho': 2.6, 'rotulo': True},
                 {'encabezado': '', 'ancho': 14.9},
             ],
             'filas': filas('Pregunta', 2)},
            {'tipo': 'tabla', 'id': 'fuentes', 'alto': 2.4, 'titulo': 'Cuatro fuentes, con su cita',
             'nota': 'halladas con 2 herramientas de IA distintas; anota la página de origen, no la herramienta',
             'columnas': [
                 {'encabezado': 'Título', 'ancho': 4.4, 'prefijo': True},
                 {'encabezado': 'Quién la publica', 'ancho': 3.3},
                 {'encabezado': 'Fecha', 'ancho': 2},
                 {'encabezado': 'Enlace', 'ancho': 4.6, 'enlace': True},
                 {'encabezado': 'Herramienta de IA', 'ancho': 3.2},
             ],
             'filas': numeradas('Fuente', 4)},
        ],
        'aviso': DATOS + ' Una página, en PDF o Word, ' + EN_EL_AULA + ' Abre cada fuente antes de anotarla.',
    },
    {
        'id': 'm3-2', 'modulo': 3, 'tema': 2, 'temaNombre': 'Recopilar, validar y sintetizar',
        'titulo': 'Contrasta lo que levantaste en tu trabajo',
        'archivo': 'Fuentes-contrastadas',
        'bajada': 'Una tabla con 3 fuentes sobre un tema de tu trabajo, evaluadas por autoría, fecha y respaldo, y '
                  'una síntesis de 5 a 8 líneas solo con lo que quedó respaldado.',
        'partes': [
            {'tipo': 'caja', 'id': 'pregunta', 'alto': 1, 'soloEnLinea': True, 'titulo': 'La pregunta que contrastas',
             'nota': 'un tema o problema de tu trabajo; te ayuda a enfocar la síntesis'},
            {'tipo': 'tabla', 'id': 'fuentes', 'alto': 3, 'titulo': 'Tres fuentes evaluadas',
             'nota': 'en cada aspecto, el dato y tu juicio; la confiabilidad debe calzar con lo que anotaste',
             'columnas': [
                 {'encabezado': 'Fuente: título y enlace', 'ancho': 4.6, 'prefijo': True, 'guia': 'Título    https://…'},
                 {'encabezado': 'Autoría: quién la escribe', 'ancho': 3.4},
                 {'encabezado': 'Fecha', 'ancho': 2.4},
                 {'encabezado': 'Respaldo: en qué se apoya', 'ancho': 4.4},
                 {'encabezado': 'Confiabilidad', 'ancho': 2.7, 'opciones': ['Alta', 'Media', 'Baja'], 'vacio': 'Alta · media · baja'},
             ],
             'filas': numeradas('Fuente', 3)},
            {'tipo': 'caja', 'id': 'sintesis', 'alto': 3.6, 'lineas': [5, 8], 'titulo': 'Síntesis de lo respaldado',
             'nota': 'de 5 a 8 líneas, por ideas: en qué coinciden o difieren las fuentes, con la fuente de cada afirmación entre paréntesis'},
        ],
        'aviso': DATOS + ' Una página, en PDF o Word, ' + EN_EL_AULA,
    },
    {
        'id': 'm3-3', 'modulo': 3, 'tema': 3, 'temaNombre': 'Organizar y presentar información',
        'titulo': 'Un informe breve para tu jefatura',
        'archivo': 'Informe-breve',
        'paginas': 2,
        'bajada': 'Un informe de 1 a 2 páginas sobre un tema o problema de tu trabajo, con sus cuatro partes en '
                  'orden: mensajes clave, hallazgos con su cita, recomendaciones y referencias.',
        'partes': [
            {'tipo': 'tabla', 'id': 'mensajes', 'alto': 1, 'sinEncabezado': True, 'titulo': 'Mensajes clave',
             'nota': 'uno por hallazgo: una frase completa que diga el resultado, no solo el tema',
             'columnas': [
                 {'encabezado': '', 'ancho': 2.6, 'rotulo': True},
                 {'encabezado': 'Mensaje clave', 'ancho': 14.9},
             ],
             'filas': filas('Hallazgo', 3, 3)},
            {'tipo': 'tabla', 'id': 'hallazgos', 'alto': 2.6, 'sinEncabezado': True, 'titulo': 'Hallazgos',
             'nota': 'lo que encontraste en las fuentes, con su cita en el texto, como (Autor, año)',
             'columnas': [
                 {'encabezado': '', 'ancho': 2.6, 'rotulo': True},
                 {'encabezado': 'Lo que encontraste', 'ancho': 14.9},
             ],
             'filas': filas('Hallazgo', 3, 3)},
            {'tipo': 'tabla', 'id': 'recomendaciones', 'alto': 1.5, 'titulo': 'Recomendaciones',
             'nota': 'al menos 2, que salgan de tus hallazgos',
             'columnas': [
                 {'encabezado': 'Qué hacer', 'ancho': 8.2, 'prefijo': True},
                 {'encabezado': 'Quién', 'ancho': 3.4},
                 {'encabezado': 'Cuándo', 'ancho': 3.4},
                 {'encabezado': 'Sale del hallazgo', 'ancho': 2.5},
             ],
             'filas': numeradas('Recomendación', 3, 3)},
            {'tipo': 'caja', 'id': 'referencias', 'alto': 3, 'guia': 'Autor. (año). Título. Sitio o editorial. https://…',
             'titulo': 'Referencias',
             'nota': 'en APA 7, todas las que citaste; un texto de IA se cita como chat de IA generativa'},
        ],
        'aviso': DATOS + ' De 1 a 2 páginas, en PDF o Word, ' + EN_EL_AULA,
    },
    {
        'id': 'm3-4', 'modulo': 3, 'tema': 4, 'temaNombre': 'Análisis crítico y privacidad',
        'titulo': 'El mapa de la información de tu cargo',
        'archivo': 'Mapa-de-la-informacion',
        'bajada': 'Una tabla con 5 tipos de información de tu cargo, su sensibilidad y si puede entrar a una '
                  'herramienta de IA, una respuesta de IA evaluada y una práctica de uso seguro.',
        'partes': [
            {'tipo': 'tabla', 'id': 'tipos', 'alto': 1.25, 'titulo': 'Cinco tipos de información de tu cargo',
             'nota': 'con nombres concretos, como «planilla de despachos», sin copiar su contenido',
             'columnas': [
                 {'encabezado': 'Tipo de información', 'ancho': 3.9, 'prefijo': True},
                 {'encabezado': 'Nivel', 'ancho': 3, 'opciones': ['Público', 'Interno', 'Confidencial'],
                  'vacio': 'Público · interno · confidencial'},
                 {'encabezado': 'Datos personales o sensibles', 'ancho': 3.1},
                 {'encabezado': '¿Puede entrar a una IA gratuita?', 'ancho': 2.8},
                 {'encabezado': 'Por qué: la regla que aplicas', 'ancho': 4.7},
             ],
             'filas': numeradas('Tipo', 5)},
            {'tipo': 'tabla', 'id': 'respuesta', 'alto': 1.2, 'sinEncabezado': True, 'titulo': 'Una respuesta de IA evaluada',
             'nota': 'pídele una respuesta breve sobre una tarea de tu cargo, sin datos reales',
             'columnas': [
                 {'encabezado': '', 'ancho': 3.6, 'rotulo': True},
                 {'encabezado': '', 'ancho': 13.9},
             ],
             'filas': [
                 {'rotulo': 'Lo que pediste y a qué IA', 'alto': 1.2},
                 {'rotulo': 'La respuesta', 'alto': 3},
                 {'rotulo': 'Un dato que comprobaste y su fuente', 'alto': 1.3},
                 {'rotulo': 'Un error, sesgo o riesgo', 'alto': 1.3},
             ]},
            {'tipo': 'caja', 'id': 'practica', 'alto': 1.3, 'titulo': 'Tu práctica de uso seguro',
             'nota': 'concreta: por ejemplo, cambiar nombres por roles o apagar el uso de tus chats para entrenar'},
        ],
        'aviso': DATOS + ' Una página, en PDF o Word, ' + EN_EL_AULA + ' Anota el nombre de cada tipo de información, no su contenido.',
    },
]


def cabecera(e):
    return f"Taller 2 · Módulo {e['modulo']} · Tema {e['tema']} · {CURSO}"


# ======================================================================
# Word (.docx): una plantilla de una página, o de dos, como el documento de documento.js
# ======================================================================
def base(e):
    d = Document()
    sec = d.sections[0]
    sec.page_width, sec.page_height = Cm(21.59), Cm(27.94)  # carta
    sec.left_margin = sec.right_margin = Cm(2)
    sec.top_margin, sec.bottom_margin = Cm(1.6), Cm(1.5)
    st = d.styles['Normal']
    st.font.name = LETRA
    st.font.size = Pt(10)
    st.element.rPr.rFonts.set(qn('w:eastAsia'), LETRA)
    st.paragraph_format.space_after = Pt(2)
    p = d.add_paragraph()
    r = p.add_run(cabecera(e))
    r.font.size, r.font.color.rgb, r.bold = Pt(8.5), FRAMBUESA, True
    p = d.add_paragraph()
    r = p.add_run(e['titulo'])
    r.font.size, r.bold, r.font.color.rgb = Pt(15), True, NOCHE
    p.paragraph_format.space_after = Pt(1)
    p = d.add_paragraph()
    r = p.add_run(e['bajada'])
    r.font.size, r.font.color.rgb = Pt(9), GRIS
    p = d.add_paragraph()
    r = p.add_run('Nombre: ____________________________    Cargo: ____________________________')
    r.font.size = Pt(9.5)
    p.paragraph_format.space_after = Pt(6)
    d.core_properties.title = f"Módulo {e['modulo']} · Tema {e['tema']} · {e['titulo']}"
    d.core_properties.subject = cabecera(e)
    d.core_properties.language = 'es-CL'
    return d


def titulo(d, texto, nota='', salto=False):
    p = d.add_paragraph()
    pf = p.paragraph_format
    pf.space_before = Pt(7)
    pf.space_after = Pt(2)
    pf.keep_with_next = True          # el título no queda solo al pie de una página
    if salto:
        pf.page_break_before = True   # lo que sigue va en una página nueva
    r = p.add_run(texto)
    r.bold, r.font.size, r.font.color.rgb = True, Pt(10.5), NOCHE
    if nota:
        r = p.add_run('  ' + nota)
        r.font.size, r.font.color.rgb = Pt(8.5), GRIS


def alto(fila, cm):
    trPr = fila._tr.get_or_add_trPr()
    h = OxmlElement('w:trHeight')
    h.set(qn('w:val'), str(int(cm * 567)))
    h.set(qn('w:hRule'), 'atLeast')
    trPr.append(h)


def fondo(celda, color='EEF2F7'):
    tcPr = celda._tc.get_or_add_tcPr()
    shd = OxmlElement('w:shd')
    shd.set(qn('w:val'), 'clear')
    shd.set(qn('w:color'), 'auto')
    shd.set(qn('w:fill'), color)
    tcPr.append(shd)


def caja(d, cm, guia=''):
    t = d.add_table(rows=1, cols=1)
    t.style = 'Table Grid'
    alto(t.rows[0], cm)
    if guia:
        r = t.cell(0, 0).paragraphs[0].add_run(guia)
        r.font.size, r.font.color.rgb = Pt(8.5), GRIS
    return t


def tabla(d, parte):
    """Tabla con encabezados (salvo sinEncabezado), rótulos o prefijos por fila y el texto de las listas para elegir."""
    cols, fs = parte['columnas'], parte['filas']
    con_encabezado = not parte.get('sinEncabezado')
    desde = 1 if con_encabezado else 0
    t = d.add_table(rows=desde + len(fs), cols=len(cols))
    t.style = 'Table Grid'
    t.alignment = WD_TABLE_ALIGNMENT.CENTER
    t.autofit = False                 # anchos fijos, como el Word que se descarga en línea
    if con_encabezado:
        trPr = t.rows[0]._tr.get_or_add_trPr()
        trPr.append(OxmlElement('w:tblHeader'))   # se repite si la tabla pasa de página
        for j, c in enumerate(cols):
            celda = t.cell(0, j)
            fondo(celda)
            p = celda.paragraphs[0]
            p.paragraph_format.keep_with_next = True
            if c['encabezado']:
                r = p.add_run(c['encabezado'])
                r.bold, r.font.size = True, Pt(9)
    for i, f in enumerate(fs):
        alto(t.rows[desde + i], f.get('alto') or parte['alto'])
        for j, c in enumerate(cols):
            negrita = bool(c.get('rotulo') or c.get('prefijo'))
            texto = f['rotulo'] if negrita else (c.get('vacio', '') if c.get('opciones') else '')
            if texto:
                r = t.cell(desde + i, j).paragraphs[0].add_run(texto)
                r.font.size, r.bold = Pt(9), negrita
    for j, c in enumerate(cols):
        t.columns[j].width = Cm(c['ancho'])
        for fila in t.rows:
            fila.cells[j].width = Cm(c['ancho'])
    return t


def aviso(d, texto):
    p = d.add_paragraph()
    p.paragraph_format.space_before = Pt(8)
    r = p.add_run('Antes de subir: ' + texto)
    r.font.size, r.font.color.rgb, r.italic = Pt(8.5), FRAMBUESA, True


def documento(e):
    d = base(e)
    salto = False
    for parte in e['partes']:
        if parte.get('soloEnLinea') or parte['tipo'] == 'planilla':
            continue                    # ayuda en línea (el esquema de las láminas): no va en el archivo
        if parte['tipo'] == 'seccion':
            salto = salto or bool(parte.get('salto'))
            continue
        titulo(d, parte['titulo'], parte.get('nota', ''), salto)
        salto = False
        if parte['tipo'] == 'caja':
            caja(d, parte['alto'], parte.get('guia', ''))
        else:
            tabla(d, parte)
    aviso(d, e['aviso'])
    ruta = AQUI / f"entrega-{e['id']}.docx"
    d.save(ruta)
    return ruta


# ======================================================================
# Planilla (.xlsx): la misma hoja que arma planilla.js, con el mismo XML
# ======================================================================
COLS = ['A', 'B', 'C', 'D', 'E', 'F']
S = {'normal': 0, 'cabecera': 1, 'titulo': 2, 'bajada': 3, 'etiqueta': 4, 'nota': 5, 'respuesta': 6, 'texto': 7,
     'encabezado': 8, 'celda': 9, 'rotulo': 10, 'resultado': 11, 'aviso': 12, 'campo': 13}


def redondear(x):
    return math.floor(x + 0.5)          # como Math.round de JavaScript


def alto_texto(texto, por_linea, alto_linea, minimo_pt):
    lineas = sum(max(1, math.ceil(len(linea) / por_linea)) for linea in str(texto or '').split('\n'))
    return max(minimo_pt, redondear(lineas * alto_linea + 4))


def minimo(cm):
    return max(20, redondear(cm * 34))


def frase(t):
    t = str(t or '')
    return t[:1].upper() + t[1:] + ('' if re.search(r'[.!?]$', t) else '.')


def limpio(v):
    return unicodedata.normalize('NFC', str(v or '')).replace('\r\n', '\n').replace('\r', '\n').strip()


def disenar_planilla(e, valores=None):
    """Lo mismo que disenar() de planilla.js: filas {n: {alto, celdas: {col: {s, texto}}}}, celdas combinadas e info."""
    valores = valores or {}

    def v(clave):
        return limpio(valores.get(clave, ''))

    filas_, combinadas, info = {}, [], {}

    def fila(n):
        return filas_.setdefault(n, {'alto': 0, 'celdas': {}})

    def celda(n, col, s, texto=''):
        fila(n)['celdas'][col] = {'s': s, 'texto': texto or ''}

    def poner_alto(n, pt):
        fila(n)['alto'] = pt

    def franja(n, desde, hasta, s, texto):
        i0, i1 = COLS.index(desde), COLS.index(hasta)
        for i in range(i0, i1 + 1):
            celda(n, COLS[i], s, texto if i == i0 else '')
        if i1 > i0:
            combinadas.append(f'{desde}{n}:{hasta}{n}')

    franja(1, 'A', 'F', S['cabecera'], cabecera(e)); poner_alto(1, 15)
    franja(2, 'A', 'F', S['titulo'], e['titulo']); poner_alto(2, 24)
    franja(3, 'A', 'F', S['bajada'], e['bajada']); poner_alto(3, alto_texto(e['bajada'], 110, 12.5, 26))
    celda(4, 'A', S['campo'], 'Nombre'); franja(4, 'B', 'C', S['respuesta'], re.sub(r'\s+', ' ', v('nombre')))
    celda(4, 'D', S['campo'], 'Cargo'); franja(4, 'E', 'F', S['respuesta'], re.sub(r'\s+', ' ', v('cargo')))
    poner_alto(4, 20)
    r = 6

    for parte in e['partes']:
        if parte.get('soloEnLinea') or parte['tipo'] == 'seccion':
            continue
        franja(r, 'A', 'F', S['etiqueta'], parte['titulo']); poner_alto(r, 18); r += 1

        if parte['tipo'] == 'planilla':
            enc = r + 1
            nota = (frase(parte['nota']) + f' Tus columnas van en la fila {enc} y tus datos, de la fila {enc + 1} '
                    f"a la {enc + parte['filas']}.")
            franja(r, 'A', 'F', S['nota'], nota); poner_alto(r, alto_texto(nota, 118, 12, 14)); r += 1
            for j, c in enumerate(COLS):
                celda(r, c, S['encabezado'], v(f"{parte['id']}.h.{j}"))
            poner_alto(r, 20); r += 1
            for k in range(parte['filas']):
                for j, c in enumerate(COLS):
                    celda(r, c, S['celda'], v(f"{parte['id']}.{k}.{j}"))
                poner_alto(r, 18); r += 1
            info['tabla'] = {'encabezado': enc, 'desde': enc + 1, 'hasta': enc + parte['filas']}
            r += 1
            continue

        if parte.get('nota'):
            n = frase(parte['nota'])
            franja(r, 'A', 'F', S['nota'], n); poner_alto(r, alto_texto(n, 118, 12, 14)); r += 1

        if parte['tipo'] == 'caja':
            texto = v(parte['id'])
            franja(r, 'A', 'F', S['texto'] if parte.get('comoTexto') else S['respuesta'], texto)
            poner_alto(r, alto_texto(texto, 100, 13.5, minimo(parte['alto'])))
            info.setdefault('primera', f'A{r}')
            r += 1
            if parte.get('resultado'):
                celda(r, 'A', S['rotulo'], 'Resultado de la fórmula')
                celda(r, 'B', S['resultado'])
                franja(r, 'C', 'F', S['nota'], f'Aplica aquí la fórmula (celda B{r}) o en la celda que le indicaste a la IA, '
                                               'y compara el resultado con tu comprobación a mano.')
                poner_alto(r, 30)
                info['resultado'] = f'B{r}'
                r += 1
            r += 1
            continue

        # Tabla de rótulo y respuesta: el rótulo en A y la respuesta en B:F
        j = [not c.get('rotulo') for c in parte['columnas']].index(True)
        for i, f in enumerate(parte['filas']):
            t = v(f"{parte['id']}.{i}.{j}")
            celda(r, 'A', S['rotulo'], f['rotulo'])
            franja(r, 'B', 'F', S['respuesta'], t)
            poner_alto(r, alto_texto(t, 80, 13.5, minimo(f.get('alto') or parte['alto'])))
            r += 1
        r += 1

    texto_aviso = 'Antes de subir: ' + e['aviso']
    franja(r, 'A', 'F', S['aviso'], texto_aviso); poner_alto(r, alto_texto(texto_aviso, 118, 12, 26))
    info['ultima'] = r
    return {'filas': filas_, 'combinadas': combinadas, 'info': info}


NS = 'http://schemas.openxmlformats.org/spreadsheetml/2006/main'
NS_R = 'http://schemas.openxmlformats.org/officeDocument/2006/relationships'
REL = 'http://schemas.openxmlformats.org/officeDocument/2006/relationships/'
DECL = '<?xml version="1.0" encoding="UTF-8" standalone="yes"?>\n'
COLOR = {'frambuesa': 'BE3455', 'noche': '0B1F3A', 'gris': '5E6B7D', 'fondo': 'EEF2F7'}

FUENTES = [
    {'sz': 10},
    {'sz': 9, 'b': True, 'color': COLOR['frambuesa']},
    {'sz': 15, 'b': True, 'color': COLOR['noche']},
    {'sz': 9.5, 'color': COLOR['gris']},
    {'sz': 10.5, 'b': True, 'color': COLOR['noche']},
    {'sz': 9, 'color': COLOR['gris']},
    {'sz': 10, 'b': True, 'color': COLOR['noche']},
    {'sz': 11, 'b': True, 'color': COLOR['noche']},
    {'sz': 9, 'i': True, 'color': COLOR['frambuesa']},
]
CELDAS = [
    {},
    {'font': 1, 'v': 'center'},
    {'font': 2, 'v': 'center'},
    {'font': 3, 'v': 'top', 'wrap': True},
    {'font': 4, 'v': 'bottom'},
    {'font': 5, 'v': 'top', 'wrap': True},
    {'borde': 1, 'v': 'top', 'wrap': True},
    {'num': 49, 'borde': 1, 'v': 'top', 'wrap': True},
    {'font': 6, 'fill': 2, 'borde': 1, 'v': 'center', 'wrap': True},
    {'borde': 1, 'v': 'top'},
    {'font': 6, 'fill': 2, 'borde': 1, 'v': 'top', 'wrap': True},
    {'font': 7, 'fill': 3, 'borde': 1, 'v': 'center', 'h': 'center'},
    {'font': 8, 'v': 'top', 'wrap': True},
    {'font': 6, 'v': 'center'},
]


def esc(s):
    s = re.sub('[\x00-\x08\x0b\x0c\x0e-\x1f￾￿]', '', str(s))
    return escape(s, {'"': '&quot;'})


def num(x):
    return str(int(x)) if float(x).is_integer() else str(x)   # 10 y 9.5, como los escribe JavaScript


def fuente(o):
    return ('<font>' + ('<b/>' if o.get('b') else '') + ('<i/>' if o.get('i') else '') + f'<sz val="{num(o["sz"])}"/>'
            + (f'<color rgb="FF{o["color"]}"/>' if o.get('color') else '') + '<name val="Arial"/><family val="2"/></font>')


def relleno(color):
    return f'<fill><patternFill patternType="solid"><fgColor rgb="FF{color}"/><bgColor indexed="64"/></patternFill></fill>'


def xf(o):
    al = o.get('wrap') or o.get('v') or o.get('h')
    x = (f'<xf numFmtId="{o.get("num", 0)}" fontId="{o.get("font", 0)}" fillId="{o.get("fill", 0)}" '
         f'borderId="{o.get("borde", 0)}" xfId="0"' + (' applyNumberFormat="1"' if o.get('num') else '')
         + (' applyFont="1"' if o.get('font') else '') + (' applyFill="1"' if o.get('fill') else '')
         + (' applyBorder="1"' if o.get('borde') else ''))
    if not al:
        return x + '/>'
    return (x + ' applyAlignment="1"><alignment' + (f' horizontal="{o["h"]}"' if o.get('h') else '')
            + (f' vertical="{o["v"]}"' if o.get('v') else '') + (' wrapText="1"' if o.get('wrap') else '') + '/></xf>')


BORDE = ('<border>' + ''.join(f'<{b} style="thin"><color rgb="FF9AA5B4"/></{b}>' for b in ('left', 'right', 'top', 'bottom'))
         + '<diagonal/></border>')
ESTILOS = (DECL + f'<styleSheet xmlns="{NS}">'
           + f'<fonts count="{len(FUENTES)}">' + ''.join(fuente(f) for f in FUENTES) + '</fonts>'
           + '<fills count="4"><fill><patternFill patternType="none"/></fill><fill><patternFill patternType="gray125"/></fill>'
           + relleno(COLOR['fondo']) + relleno('E3F0FB') + '</fills>'
           + '<borders count="2"><border><left/><right/><top/><bottom/><diagonal/></border>' + BORDE + '</borders>'
           + '<cellStyleXfs count="1"><xf numFmtId="0" fontId="0" fillId="0" borderId="0"/></cellStyleXfs>'
           + f'<cellXfs count="{len(CELDAS)}">' + ''.join(xf(c) for c in CELDAS) + '</cellXfs>'
           + '<cellStyles count="1"><cellStyle name="Normal" xfId="0" builtinId="0"/></cellStyles>'
           + '<dxfs count="0"/><tableStyles count="0" defaultTableStyle="TableStyleMedium2" defaultPivotStyle="PivotStyleLight16"/>'
           + '</styleSheet>')

TIPOS = (DECL + '<Types xmlns="http://schemas.openxmlformats.org/package/2006/content-types">'
         '<Default Extension="rels" ContentType="application/vnd.openxmlformats-package.relationships+xml"/>'
         '<Default Extension="xml" ContentType="application/xml"/>'
         '<Override PartName="/xl/workbook.xml" ContentType="application/vnd.openxmlformats-officedocument.spreadsheetml.sheet.main+xml"/>'
         '<Override PartName="/xl/worksheets/sheet1.xml" ContentType="application/vnd.openxmlformats-officedocument.spreadsheetml.worksheet+xml"/>'
         '<Override PartName="/xl/styles.xml" ContentType="application/vnd.openxmlformats-officedocument.spreadsheetml.styles+xml"/>'
         '<Override PartName="/xl/sharedStrings.xml" ContentType="application/vnd.openxmlformats-officedocument.spreadsheetml.sharedStrings+xml"/>'
         '<Override PartName="/docProps/core.xml" ContentType="application/vnd.openxmlformats-package.core-properties+xml"/>'
         '<Override PartName="/docProps/app.xml" ContentType="application/vnd.openxmlformats-officedocument.extended-properties+xml"/>'
         '</Types>')
RELS_PAQUETE = (DECL + '<Relationships xmlns="http://schemas.openxmlformats.org/package/2006/relationships">'
                f'<Relationship Id="rId1" Type="{REL}officeDocument" Target="xl/workbook.xml"/>'
                '<Relationship Id="rId2" Type="http://schemas.openxmlformats.org/package/2006/relationships/metadata/core-properties" Target="docProps/core.xml"/>'
                f'<Relationship Id="rId3" Type="{REL}extended-properties" Target="docProps/app.xml"/>'
                '</Relationships>')
LIBRO = (DECL + f'<workbook xmlns="{NS}" xmlns:r="{NS_R}"><workbookPr/>'
         '<bookViews><workbookView xWindow="0" yWindow="0" windowWidth="20000" windowHeight="12000"/></bookViews>'
         '<sheets><sheet name="Entrega" sheetId="1" r:id="rId1"/></sheets></workbook>')
RELS_LIBRO = (DECL + '<Relationships xmlns="http://schemas.openxmlformats.org/package/2006/relationships">'
              f'<Relationship Id="rId1" Type="{REL}worksheet" Target="worksheets/sheet1.xml"/>'
              f'<Relationship Id="rId2" Type="{REL}styles" Target="styles.xml"/>'
              f'<Relationship Id="rId3" Type="{REL}sharedStrings" Target="sharedStrings.xml"/>'
              '</Relationships>')
APP = (DECL + '<Properties xmlns="http://schemas.openxmlformats.org/officeDocument/2006/extended-properties">'
       '<Application>Plantillas del Taller 2 · Empoderatech</Application></Properties>')


def hoja_xml(d, indice):
    x = (DECL + f'<worksheet xmlns="{NS}" xmlns:r="{NS_R}">'
         '<sheetPr><pageSetUpPr fitToPage="1"/></sheetPr>'
         f'<dimension ref="A1:F{d["info"]["ultima"]}"/>'
         f'<sheetViews><sheetView workbookViewId="0"><selection activeCell="{d["info"]["primera"]}" '
         f'sqref="{d["info"]["primera"]}"/></sheetView></sheetViews>'
         '<sheetFormatPr defaultRowHeight="15"/>'
         '<cols><col min="1" max="1" width="24" customWidth="1"/><col min="2" max="6" width="17" customWidth="1"/></cols>'
         '<sheetData>')
    for n in sorted(d['filas']):
        f = d['filas'][n]
        x += f'<row r="{n}"' + (f' ht="{num(f["alto"])}" customHeight="1"' if f['alto'] else '') + '>'
        for c in COLS:
            cel = f['celdas'].get(c)
            if not cel:
                continue
            if not cel['texto']:
                x += f'<c r="{c}{n}" s="{cel["s"]}"/>'
            elif cel['s'] == S['celda'] and re.fullmatch(r'-?\d+(\.\d+)?', cel['texto']):
                x += f'<c r="{c}{n}" s="{cel["s"]}"><v>{cel["texto"]}</v></c>'   # monto de la tabla de prueba: número
            else:
                x += f'<c r="{c}{n}" s="{cel["s"]}" t="s"><v>{indice(cel["texto"])}</v></c>'
        x += '</row>'
    x += '</sheetData>'
    if d['combinadas']:
        x += f'<mergeCells count="{len(d["combinadas"])}">' + ''.join(f'<mergeCell ref="{m}"/>' for m in d['combinadas']) + '</mergeCells>'
    return (x + '<pageMargins left="0.5" right="0.5" top="0.6" bottom="0.6" header="0.3" footer="0.3"/>'
            '<pageSetup paperSize="1" orientation="portrait" fitToWidth="1" fitToHeight="0"/></worksheet>')


def planilla(e):
    d = disenar_planilla(e)
    lista, indices, usos = [], {}, [0]

    def indice(t):
        usos[0] += 1
        if t not in indices:
            indices[t] = len(lista)
            lista.append(t)
        return indices[t]

    hoja = hoja_xml(d, indice)
    textos = (DECL + f'<sst xmlns="{NS}" count="{usos[0]}" uniqueCount="{len(lista)}">'
              + ''.join(f'<si><t xml:space="preserve">{esc(t)}</t></si>' for t in lista) + '</sst>')
    ahora = datetime.now(timezone.utc).strftime('%Y-%m-%dT%H:%M:%SZ')
    core = (DECL + '<cp:coreProperties xmlns:cp="http://schemas.openxmlformats.org/package/2006/metadata/core-properties" '
            'xmlns:dc="http://purl.org/dc/elements/1.1/" xmlns:dcterms="http://purl.org/dc/terms/" '
            'xmlns:dcmitype="http://purl.org/dc/dcmitype/" xmlns:xsi="http://www.w3.org/2001/XMLSchema-instance">'
            f"<dc:title>{esc('Módulo ' + str(e['modulo']) + ' · Tema ' + str(e['tema']) + ' · ' + e['titulo'])}</dc:title>"
            f'<dc:subject>{esc(cabecera(e))}</dc:subject><dc:creator></dc:creator><cp:lastModifiedBy></cp:lastModifiedBy>'
            '<dc:language>es-CL</dc:language>'
            f'<dcterms:created xsi:type="dcterms:W3CDTF">{ahora}</dcterms:created>'
            f'<dcterms:modified xsi:type="dcterms:W3CDTF">{ahora}</dcterms:modified></cp:coreProperties>')
    ruta = AQUI / f"entrega-{e['id']}.xlsx"
    partes = [
        ('[Content_Types].xml', TIPOS), ('_rels/.rels', RELS_PAQUETE), ('docProps/core.xml', core),
        ('docProps/app.xml', APP), ('xl/workbook.xml', LIBRO), ('xl/_rels/workbook.xml.rels', RELS_LIBRO),
        ('xl/styles.xml', ESTILOS), ('xl/sharedStrings.xml', textos), ('xl/worksheets/sheet1.xml', hoja),
    ]
    with zipfile.ZipFile(ruta, 'w', zipfile.ZIP_STORED) as z:
        for nombre, contenido in partes:
            z.writestr(nombre, contenido.encode('utf-8'))
    return ruta


if __name__ == '__main__':
    hechas = [planilla(e) if e.get('formato') == 'planilla' else documento(e) for e in ENTREGAS]
    print('listo:', ', '.join(p.name for p in hechas))
    import hacer_planilla_m24   # la planilla del tema 4 se reemplaza por la guiada (ejemplo, semáforo, pedido a la IA)
    hacer_planilla_m24.crear(AQUI / 'entrega-m2-4.xlsx')
