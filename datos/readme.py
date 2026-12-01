# -*- coding: utf-8 -*-
"""Escribe README.md de clase-2 con el recorrido y las láminas interactivas, leyendo index.html.
Uso (desde clase-2): python datos/readme.py
"""
import re
import sys
from pathlib import Path

AQUI = Path(__file__).resolve().parent
sys.path.insert(0, str(AQUI))
from comunes import RAIZ, PLAN  # noqa: E402

html = (RAIZ / 'index.html').read_text(encoding='utf-8')
secs = [(m.group(1), m.group(2)) for m in re.finditer(r'<section( class="slide[^>]*)>(.*?)(?=<section class="slide|</main>|\Z)', html, flags=re.S)]
partes = [re.search(r'data-parte="([^"]*)"', a).group(1) for a, _ in secs]
titulos = [re.search(r'data-titulo="([^"]*)"', a).group(1) for a, _ in secs]
exps = [(i + 1, re.findall(r'data-exp="([^"]*)"', b)) for i, (a, b) in enumerate(secs)]

DESCRIPCION_BLOQUE = {
    'Apertura': 'Apertura: bienvenida, equipo, encargo del taller 1, gancho, curso, aprendizajes, ruta y reglas',
    'Cierre': 'Cierre: síntesis, encargo, lo que queda en el aula, próxima clase, ticket y referencias',
}

# hora de inicio de cada bloque
filas = []
minuto = 18 * 60
for b in PLAN:
    nums = [i + 1 for i, p in enumerate(partes) if p == b['bloque']]
    rango = f'{nums[0]}–{nums[-1]}' if len(nums) > 1 else (str(nums[0]) if nums else '—')
    nombre = DESCRIPCION_BLOQUE.get(b['bloque'], b['bloque'])
    if b.get('tipo') == 'actividad':
        nombre += f' (una sola cuenta de {b["min"]} min)'
    filas.append(f'| {minuto // 60:02d}:{minuto % 60:02d} | {nombre} | {b["min"]} | {rango} |')
    minuto += b['min']

EXP = {
    'portada': 'Video del logo en loop, sin sonido. El logo de arriba late; al llegar se enciende, y con un clic en él o en el del video (o E) el interruptor se apaga y se vuelve a encender. En el PPTX van el primer cuadro del video y el logo fijo.',
    'curso': 'El curso en un vistazo: los seis módulos con sus 22 aprendizajes esperados, cada uno unido a su entrega en el aula. Hoy quedan marcados los módulos 2 y 3, y se abre primero el 2. Datos del aula al 06-11-2026.',
    'audiencias': 'Las notas de Camila sobre la reunión con el Sr. Vera se convierten en correo, minuta o informe ejecutivo, según quién lee; se mueven audiencia, registro y tono, y se marcan las partes que hacen la diferencia. Textos del curso (ficticios).',
    'depura': 'Una lámina sobrecargada, como un primer borrador (ejemplo ficticio): cada clic en un problema lo corrige en vivo y llena la nota de depuración (lo que había → lo que hice), como pide la entrega.',
    'planilla': '«El error que no avisa»: una planilla con cálculo real; la fórmula SUMAR.SI copiada sin $ corre el rango y da un número con buen aspecto pero equivocado; con $ coincide con el cálculo a mano. Se puede cambiar un dato y ver cómo cambia el resultado.',
    'privacidad': '«¿Puede entrar a la IA?»: tarjetas con información de Camila, Andrés y Rosa (ficticias) que se clasifican como pública, interna o confidencial, con sus datos personales o sensibles y si pueden entrar a una herramienta de IA gratuita.',
}
TECLAS = {
    'portada': 'E enciende',
    'curso': '1 a 6 abren un módulo · Enter pasa al siguiente',
    'audiencias': 'ver notas de la lámina',
    'depura': 'ver notas de la lámina',
    'planilla': 'ver notas de la lámina',
    'privacidad': 'ver notas de la lámina',
}
inter = []
for n, lista in exps:
    for e in lista:
        if e in EXP:
            inter.append(f'| {n} · {titulos[n - 1]} | {EXP[e]} | {TECLAS[e]} |')

total = len(secs)
texto = f'''# Redactar e investigar con IA · Taller 2 · Presentación web

Taller 2 del curso **Inteligencia artificial (IA) generativa para entornos laborales** (Empoderatech), para el
cliente Accenture: **módulos 2 y 3**, aprendizajes esperados 5 a 12. Lunes 7 de diciembre de 2026, de 18:00 a 22:00
(4 horas y {total} láminas). Relator: Diego Ojeda Cifuentes.

Publicada en https://clase-2-lac.vercel.app (Vercel despliega desde `main` de github.com/dojedacifuentes/clase-2); plantillas en https://clase-2-lac.vercel.app/plantillas/.

Todo el taller va orientado a que cada participante pueda hacer las **ocho prácticas evaluadas** del aula (una por
tema): cada tema termina en su entrega, y las salas sirven para avanzarlas. Contenidos, ejemplos, personajes (Camila,
Andrés y Rosa) y fuentes salen del aula del curso (repo `curso-ia-generativa-laboral`, carpetas `contenido/M2`,
`contenido/M3` y `actividades/`).

## Recorrido

| Hora | Bloque | Min | Láminas |
|---|---|---|---|
{chr(10).join(filas)}

El reloj de la clase sigue este plan (está en la configuración de `index.html`, que arma `datos/armar.py`).

## Cómo se presenta

Igual que el taller 1: → ← cambian de lámina; O muestra todas; N abre las notas del relator; F pantalla completa;
T inicia el temporizador de la lámina (contra el reloj o cuenta regresiva); P pausa el reloj de la clase y + − lo
ajustan un minuto. Con `?notas` se abre la ventana del relator, sincronizada con la principal.

**Una sola ventana de la presentación.** Las ventanas abiertas se sincronizan entre sí: una pestaña vieja abierta
hace saltar las láminas. Si algo no responde, cierra todas las pestañas de la presentación, abre una y recarga con
Ctrl + Shift + R.

## Láminas interactivas

Cada una tiene su versión original (la que va al PPTX, al PDF y al celular) y el botón «Ver lámina original». Las
teclas y lo que dice el relator están en las notas de cada lámina.

| Lámina | Qué hace | Teclas |
|---|---|---|
{chr(10).join(inter)}

Además, las piezas del motor: preguntas solas al chat, votaciones y «contra el reloj» con respuesta que aparece sola,
tarjetas que giran, paso a paso y cuentas regresivas de 40 minutos para las salas y de 15 para el receso.

## Plantillas en línea

`plantillas/` tiene las ocho entregas del día (`entrega-m2-1.html` a `entrega-m3-4.html`): se completan en el
navegador y se descargan en Word o PDF (la del módulo 2, tema 4, además en .xlsx). Lo que se escribe queda solo en el
navegador. Los textos coinciden con «Lo que entregas» de cada práctica evaluada del aula.

## Cómo se arma

Las láminas no se editan a mano en `index.html`: salen de `datos/armar.py`, que junta

- `datos/l_apertura.py`, `datos/l_m2.py`, `datos/l_m3.py` y `datos/l_salas_cierre.py` (las láminas de esta clase);
- algunas láminas del taller 1 (`clase-1/index.html`: equipo, acuerdos, Gemini, roles, receso, ticket y gracias);
- las experiencias interactivas de `datos/lamina-*.html`, con su `js/exp-*.js` y `css/exp-*.css`;
- las referencias de `datos/referencias.py` (APA 7; las letras de autor y año repetidos se ponen solas).

```
python datos/armar.py        # arma index.html y el sprite de íconos
python datos/readme.py       # este archivo
```

Verla en local: `python -m http.server 8000` en esta carpeta y abrir http://localhost:8000. Revisar y exportar con la
skill `presentacion-web-clase` (`revisar.py`, `probar_motor.py`, `exportar.py`).

## Archivos

| Archivo | Qué contiene |
|---|---|
| `index.html` | Las láminas, las ventanas emergentes y la configuración (título, pie y plan de tiempos). |
| `css/marca.css`, `css/motor.css`, `js/motor.js` | Marca y motor de la presentación: no se editan por clase. |
| `css/clase.css`, `css/reparos.css`, `css/equipo.css`, `css/rendimiento.css` | Estilos del taller 1 que se reutilizan. |
| `css/clase2.css` | Estilos propios de este taller. |
| `js/experiencias.js` y `css/experiencias.css` | La base de las láminas interactivas. |
| `js/exp-*.js` y `css/exp-*.css` | Cada experiencia interactiva. |
| `plantillas/` | Las plantillas en línea de las ocho entregas. |
| `img/` | Fotogramas de los clips de Flow de los videos de los módulos 2 y 3, banners del aula, fotos del equipo, capturas y QR. |
| `salida/` | PPTX, PDF y hoja de contactos (no se publican). |
'''
(RAIZ / 'README.md').write_text(texto, encoding='utf-8')
print('README.md escrito:', total, 'láminas,', len(inter), 'interactivas')
