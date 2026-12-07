# -*- coding: utf-8 -*-
"""Referencias del taller 2 en APA 7 y letras para autor y año repetidos.

En las láminas, las fuentes de un mismo autor y año se escriben con el título entre comillas, sin letra:
«Google (s. f.), «SUMAR.SI»». normalizar_citas() les pone la letra que les toca en esta lista.
"""
import re

from comunes import B

# (autor y año tal como se cita, título corto con que se cita en las láminas, referencia completa en HTML)
REFS = [
    ('Bibliotecas Duoc UC (2023)', None, 'Bibliotecas Duoc UC. (2023, 21 de julio). <i>¿Cómo formular una necesidad de información?</i> https://bibliotecas.duoc.cl/busqueda-de-informacion/formular-necesidad-de-informacion'),
    ('Bibliotecas UC (2026)', 'Guía de normas APA 7', 'Bibliotecas UC. (2026{L}, 20 de octubre). <i>Guía de normas APA 7</i>. Pontificia Universidad Católica de Chile. https://guiastematicas.bibliotecas.uc.cl/c.php?g=992585&amp;p=7181600'),
    ('Bibliotecas UC (2026)', 'IA: citar y referenciar', 'Bibliotecas UC. (2026{L}, 13 de agosto). <i>IA: citar y referenciar</i>. Pontificia Universidad Católica de Chile. https://guiastematicas.bibliotecas.uc.cl/ia/citar'),
    ('Carnegie Mellon University (s. f.)', None, 'Carnegie Mellon University. (s. f.). <i>Executive summaries</i>. Student Academic Success Center. https://www.cmu.edu/student-success/other-resources/handouts/comm-supp-pdfs/executive-summaries.pdf'),
    ('Caulfield (2019)', None, 'Caulfield, M. (2019, 19 de junio). <i>SIFT (The four moves)</i>. Hapgood. https://hapgood.us/2019/06/19/sift-the-four-moves/'),
    ('Diario Constitucional (2026)', None, 'Diario Constitucional. (2026, 28 de noviembre). <i>Se publica ley que posterga la entrada en vigencia de la Ley de Protección de Datos Personales al 15 de octubre de 2027 y amplía el consejo directivo de la agencia</i>. https://www.diarioconstitucional.cl/estudios-juridicos/se-publica-ley-que-posterga-la-entrada-en-vigencia-de-la-ley-de-proteccion-de-datos-personales-al-15'),
    ('Gamma (s. f.)', None, 'Gamma. (s. f.). <i>Planes y precios</i>. https://gamma.app/es/pricing'),
    ('Google (s. f.)', 'BUSCARV', 'Google. (s. f.{L}). <i>BUSCARV</i>. Ayuda de Editores de Documentos. https://support.google.com/docs/answer/3093318?hl=es'),
    ('Google (s. f.)', 'Cómo escribir instrucciones eficaces', 'Google. (s. f.{L}). <i>Cómo escribir instrucciones eficaces</i>. Google Workspace. https://workspace.google.com/intl/es-419/resources/ai/writing-effective-prompts/'),
    ('Google (s. f.)', 'Información sobre Gemini Notebook', 'Google. (s. f.{L}). <i>Información sobre Gemini Notebook</i>. Ayuda de Gemini Notebook. https://support.google.com/gemininotebook/answer/16164461?hl=es'),
    ('Google (s. f.)', 'Límites de las aplicaciones de Gemini', 'Google. (s. f.{L}). <i>Límites de las aplicaciones de Gemini y cambios a planes superiores</i>. Ayuda de Aplicaciones con Gemini. https://support.google.com/gemini/answer/16275805?hl=es'),
    ('Google (s. f.)', 'Planes Google AI', 'Google. (s. f.{L}). <i>Planes Google AI</i>. Google One. https://one.google.com/intl/es-419_cl/about/google-ai-plans/'),
    ('Google (s. f.)', 'SUMAR.SI', 'Google. (s. f.{L}). <i>SUMAR.SI</i>. Ayuda de Editores de Documentos. https://support.google.com/docs/answer/3093583?hl=es'),
    ('Google (s. f.)', 'Ver fuentes relacionadas de las aplicaciones de Gemini', 'Google. (s. f.{L}). <i>Ver fuentes relacionadas de las aplicaciones de Gemini</i>. Ayuda de Aplicaciones con Gemini. https://support.google.com/gemini/answer/14143489?hl=es'),
    ('Google (s. f.)', 'Create docs, apps & more with Canvas', 'Google. (s. f.{L}). <i>Create docs, apps &amp; more with Canvas</i>. Ayuda de Aplicaciones con Gemini. https://support.google.com/gemini/answer/16047321'),
    ('Google (s. f.)', 'Escribir y editar con la voz', 'Google. (s. f.{L}). <i>Escribir y editar con la voz</i>. Ayuda de Editores de Documentos de Google. https://support.google.com/docs/answer/4492226?hl=es'),
    ('Google (s. f.)', 'Generate Audio Overview in NotebookLM', 'Google. (s. f.{L}). <i>Generate Audio Overview in NotebookLM</i>. Ayuda de NotebookLM. https://support.google.com/notebooklm/answer/16212820'),
    ('Google (s. f.)', 'Get started with Gems in Gemini Apps', 'Google. (s. f.{L}). <i>Get started with Gems in Gemini Apps</i>. Ayuda de Aplicaciones con Gemini. https://support.google.com/gemini/answer/15235603'),
    ('Google (s. f.)', 'Learn more about a web page', 'Google. (s. f.{L}). <i>Learn more about a web page</i>. Ayuda de la Búsqueda de Google. https://support.google.com/websearch/answer/11127743'),
    ('Google (s. f.)', 'Use Deep Research in Gemini Apps', 'Google. (s. f.{L}). <i>Use Deep Research in Gemini Apps</i>. Ayuda de Aplicaciones con Gemini. https://support.google.com/gemini/answer/15719111'),
    ('Google (s. f.)', 'Usa las Apps con Gemini', 'Google. (s. f.{L}). <i>Usa las Apps con Gemini</i>. Ayuda de Aplicaciones con Gemini. https://support.google.com/gemini/answer/13275745?hl=es-419'),
    ('Google (2026)', 'Centro de privacidad de las Apps con Gemini', 'Google. (2026{L}, 19 de noviembre). <i>Centro de privacidad de las Apps con Gemini</i>. Ayuda de Aplicaciones con Gemini. https://support.google.com/gemini/answer/13594961?hl=es-419'),
    ('Google (2026)', 'Prompt design strategies', 'Google. (2026{L}, 13 de octubre). <i>Prompt design strategies</i>. Google AI for Developers. https://ai.google.dev/gemini-api/docs/prompting-strategies'),
    ('Hirst y Jepeal (s. f.)', None, 'Hirst, C. y Jepeal, S. (s. f.). <i>Slide design (CommKit)</i>. MIT Nuclear Science and Engineering Communication Lab. https://mitcommlab.mit.edu/nse/commkit/slide-design'),
    ('Instituto Nacional de Ciberseguridad (2018)', None, 'Instituto Nacional de Ciberseguridad. (2018, 7 de diciembre). <i>Para proteger la información de tu empresa, primero clasifícala</i>. INCIBE. https://www.incibe.es/empresas/blog/proteger-informacion-tu-empresa-primero-clasificala'),
    ('International Development Research Centre (s. f.)', None, 'International Development Research Centre. (s. f.). <i>How to write a policy brief</i>. https://idrc-crdi.ca/en/funding/resources-idrc-grantees/how-write-policy-brief'),
    ('Kranzberg (1986)', None, 'Kranzberg, M. (1986). Technology and history: «Kranzberg\'s laws». <i>Technology and Culture, 27</i>(3), 544–560. https://doi.org/10.2307/3105385'),
    ('Ley 19.628 (1999)', None, 'Ley 19.628. (1999, 28 de agosto). <i>Sobre protección de la vida privada</i>. Biblioteca del Congreso Nacional de Chile. https://www.bcn.cl/leychile/navegar?idNorma=141599'),
    ('Ley 21.719 (2024)', None, 'Ley 21.719. (2024, 13 de diciembre). <i>Regula la protección y el tratamiento de los datos personales y crea la Agencia de Protección de Datos Personales</i>. Biblioteca del Congreso Nacional de Chile. https://www.bcn.cl/leychile/navegar?idNorma=1209272'),
    ('Ley 21.855 (2026)', None, 'Ley 21.855. (2026, 23 de noviembre). [Posterga la entrada en vigencia de la Ley 21.719 y amplía el consejo directivo de la Agencia de Protección de Datos Personales]. Biblioteca del Congreso Nacional de Chile. https://www.bcn.cl/leychile/navegar?idNorma=1230520'),
    ('LibreTexts Español (2022)', None, 'LibreTexts Español. (2022, 30 de octubre). <i>Sintetizar fuentes (Introducción a la composición universitaria, 17.5)</i>. https://espanol.libretexts.org/Bookshelves/Humanidades/Humanidades/Composicion/Composicion_Introductoria/Libro%3A_Introduccion_a_la_composicion_universitaria_(Lumen)/03%3A_Investigaci%C3%B3n/17%3A_An%C3%A1lisis_de_fuente/17.5%3A_Sintetizar_fuentes'),
    ('Meriam Library (2010)', None, 'Meriam Library. (2010). <i>Evaluating information: Applying the CRAAP test</i>. California State University, Chico. https://library.csuchico.edu/sites/default/files/craap-test.pdf'),
    ('Microsoft (s. f.)', 'Cambiar entre referencias relativas, absolutas y mixtas', 'Microsoft. (s. f.{L}). <i>Cambiar entre referencias relativas, absolutas y mixtas</i>. Microsoft Support. https://support.microsoft.com/es-es/office/cambiar-entre-referencias-relativas-absolutas-y-mixtas-dfec08cd-ae65-4f56-839e-5f0d8d0baca9'),
    ('Microsoft (s. f.)', 'Detectar errores en las fórmulas', 'Microsoft. (s. f.{L}). <i>Detectar errores en las fórmulas</i>. Microsoft Support. https://support.microsoft.com/es-es/office/detectar-errores-en-las-fórmulas-3a8acca5-1d61-4702-80e0-99a36a2822c1'),
    ('Microsoft (s. f.)', 'Sugerencias para crear y ofrecer una presentación eficaz', 'Microsoft. (s. f.{L}). <i>Sugerencias para crear y ofrecer una presentación eficaz</i>. Microsoft Support. https://support.microsoft.com/es-es/office/sugerencias-para-crear-y-presentar-una-presentación-eficaz-f43156b0-20d2-4c51-8345-0c337cefb88b'),
    ('Microsoft (2026)', None, 'Microsoft. (2026). <i>Introducción a la escritura de indicaciones en Microsoft Copilot</i>. Microsoft Support. https://support.microsoft.com/es-es/topic/learn-about-copilot-prompts-f6c3b467-f07c-4db1-ae54-ffac96184dd5'),
    ('National Institute of Standards and Technology (2024)', None, 'National Institute of Standards and Technology. (2024). <i>Artificial intelligence risk management framework: Generative artificial intelligence profile (NIST AI 600-1)</i>. https://doi.org/10.6028/NIST.AI.600-1'),
    ('Okuda Benavides y Gómez-Restrepo (2005)', None, 'Okuda Benavides, M. y Gómez-Restrepo, C. (2005). Métodos en investigación cualitativa: triangulación. <i>Revista Colombiana de Psiquiatría, 34</i>(1), 118-124. https://www.redalyc.org/pdf/806/80628403009.pdf'),
    ('OpenAI (s. f.)', None, 'OpenAI. (s. f.). <i>Prompt engineering</i>. OpenAI API Docs. https://developers.openai.com/api/docs/guides/prompt-engineering'),
    ('Panko (2000)', None, 'Panko, R. R. (2000). <i>Spreadsheet errors: What we know. What we think we can do</i>. arXiv. https://arxiv.org/abs/0802.3457'),
    ('Perplexity (s. f.)', 'How does Perplexity work?', 'Perplexity. (s. f.{L}). <i>How does Perplexity work?</i> Perplexity Help Center. https://www.perplexity.ai/help-center/en/articles/10352895-how-does-perplexity-work'),
    ('Purdue University (s. f.)', None, 'Purdue University. (s. f.). <i>Audience (Business writing for administrative and clerical staff)</i>. Purdue OWL. https://owl.purdue.edu/owl/subject_specific_writing/professional_technical_writing/business_writing_for_administrative_and_clerical_staff/audience.html'),
    ('Rodríguez-Rodríguez y García-Sánchez (s. f.)', None, 'Rodríguez-Rodríguez, M. N. y García-Sánchez, S. (s. f.). <i>Redacción del correo electrónico en español e inglés: breves recomendaciones</i>. Universidad de Las Palmas de Gran Canaria. https://iatext.ulpgc.es/sites/default/files/recomendaciones_correo_electronico_0.pdf'),
    ('Secretaría de Cultura, Recreación y Deporte (2018)', None, 'Secretaría de Cultura, Recreación y Deporte. (2018). <i>Instructivo para el manejo de reuniones efectivas (IT-02-CP-EST-COM, versión 02)</i>. https://mail.culturarecreacionydeporte.gov.co/sites/default/files/2023-04/instructivo_para_el_manejo_de_la_reuniones_efectivas_v2.pdf'),
    ('Senado de Chile (2025)', None, 'Senado de Chile. (2025). <i>Guía de lenguaje claro para el ámbito legislativo</i>. https://cdn.senado.cl/portal-senado-produccion/s3fs-public/2025-09/guia-de-lenguaje-claro-para-el-ambito-legislativo.pdf'),
]

CREDITO = ('Imágenes: fotogramas de los clips hechos con Google Flow para los videos de los módulos 2 y 3 del curso, y la '
           'imagen de las tres cajas del módulo 3; video de la portada generado con Gemini. Fotos del equipo, de su carpeta '
           'en Drive. Captura real del aula del curso (vista de estudiante). Resultados de los hacks: capturas reales de Gemini, Gemini Notebook y Hojas de cálculo de Google (cuenta del relator, 03-12-2026, datos ficticios). Portadillas de los ocho temas: imágenes generadas con Google Flow (Nano Banana 2.1) el 07-12-2026. EMPO, la mascota de Empoderatech, en sus imágenes oficiales. Salvo el logo de Empoderatech.')


_USADAS = None  # índices de REFS citados en las láminas (los fija laminas_referencias)


def _usadas_en(html):
    fuentes = ' '.join(re.findall(r'<p class="fuente">(.*?)</p>', html, flags=re.S))
    usadas = set()
    for k, (cita, corto, _) in enumerate(REFS):
        autor, anio = re.match(r'(.*) \((.*)\)$', cita).groups()
        if corto:
            patron = re.escape(f'{autor} (') + re.escape(anio) + r'(?:-?[a-t])?\), «' + re.escape(corto)
            if re.search(patron, fuentes):
                usadas.add(k)
        elif cita in fuentes or (autor == 'Kranzberg' and 'Kranzberg' in html):
            usadas.add(k)
    return usadas


def _letras():
    """Letra de cada referencia citada: solo cuando hay más de una del mismo autor y año (orden alfabético del título)."""
    grupos = {}
    for k, (cita, corto, _) in enumerate(REFS):
        if _USADAS is not None and k not in _USADAS:
            continue
        grupos.setdefault(cita, []).append(k)
    letra = {}
    for cita, ks in grupos.items():
        if len(ks) > 1:
            for n, k in enumerate(sorted(ks, key=lambda i: REFS[i][1].lower())):
                letra[k] = '-' + 'abcdefghijklmnopqrst'[n] if '(s. f.)' in cita else 'abcdefghijklmnopqrst'[n]
    return letra


def normalizar_citas(html):
    """«Google (s. f.), «SUMAR.SI»» → «Google (s. f.-f), «SUMAR.SI»», según la lista."""
    letra = _letras()
    for k, (cita, corto, _) in enumerate(REFS):
        if corto is None:
            continue
        autor, anio = re.match(r'(.*) \((.*)\)$', cita).groups()
        nueva = f'{autor} ({anio}{letra.get(k, "")})'
        # sin letra o con una letra cualquiera, seguida del título entre comillas
        patron = re.escape(f'{autor} (') + re.escape(anio) + r'(?:-?[a-t])?\), «' + re.escape(corto)
        html = re.sub(patron, lambda m: f'{nueva}, «{corto}', html)
    return html


def laminas_referencias(html=None):
    """Las láminas de referencias, solo con lo que se cita en html (o todas, si no se pasa)."""
    global _USADAS
    _USADAS = _usadas_en(html) if html is not None else None
    letra = _letras()
    items = []
    for k, (cita, corto, ref) in enumerate(REFS):
        if _USADAS is not None and k not in _USADAS:
            continue
        items.append(f'<li>{ref.replace("{L}", letra.get(k, ""))}</li>')
    items.append(f'<li>{CREDITO}</li>')
    por = 13
    trozos = [items[i:i + por] for i in range(0, len(items), por)]
    n = len(trozos)
    salida = []
    for i, t in enumerate(trozos, 1):
        salida.append(f'''<section class="slide" data-titulo="Referencias ({i} de {n})" data-parte="{B['ci']}">
  <header class="cab"><p class="kicker">Fuentes · {i} de {n}</p><h1>Referencias</h1></header>
  <ul class="refs">
    {chr(10).join('    ' + x for x in t).lstrip()}
  </ul>
</section>''')
    return salida
