# -*- coding: utf-8 -*-
"""Planilla guiada de la entrega del módulo 2, tema 4 («Una fórmula para tu planilla, comprobada»).

    python plantillas/hacer_planilla_m24.py     # deja entrega-m2-4.xlsx en esta carpeta (va después de hacer_plantillas.py)

Es la misma hoja que arma la página en línea (encabezados en la fila 12, datos de la 13 a la 20, resultado en B29),
con lo que la hace más fácil:
- celdas para escribir en amarillo; el resto bloqueado, sin contraseña, para que no se desarme;
- tabla de prueba ya armada con datos inventados, que se pueden cambiar;
- el pedido para la IA se arma solo con la pregunta y las columnas;
- un semáforo compara el resultado de la fórmula con el cálculo a mano;
- una pestaña «Ejemplo» resuelta, con el caso de Camila.
El mismo archivo se sube a Drive como Google Sheets para el enlace «Hacer una copia».
"""
from pathlib import Path

from openpyxl import Workbook
from openpyxl.formatting.rule import FormulaRule
from openpyxl.styles import Alignment, Border, Font, PatternFill, Protection, Side
from openpyxl.worksheet.protection import SheetProtection

AQUI = Path(__file__).parent
NOCHE, FRAMBUESA, GRIS, FONDO = '0B1F3A', 'BE3455', '5E6B7D', 'EEF2F7'
AMARILLO, AMARILLO_BORDE = 'FFF6C7', 'E0B400'
PESOS = '"$" #,##0'
COLS = 'ABCDEF'

fino = Side(style='thin', color='9AA5B4')
borde = Border(left=fino, right=fino, top=fino, bottom=fino)
amarillo_borde = Side(style='thin', color=AMARILLO_BORDE)
borde_amarillo = Border(left=amarillo_borde, right=amarillo_borde, top=amarillo_borde, bottom=amarillo_borde)


def relleno(c):
    return PatternFill('solid', fgColor=c)


class Hoja:
    def __init__(self, ws):
        self.ws = ws
        ws.sheet_view.showGridLines = False
        ws.column_dimensions['A'].width = 24
        for c in 'BCDEF':
            ws.column_dimensions[c].width = 19
        ws.column_dimensions['G'].width = 3
        ws.column_dimensions['H'].width = 16
        ws.column_dimensions['I'].width = 16

    def alto(self, fila, pt):
        self.ws.row_dimensions[fila].height = pt

    def texto(self, ref, valor, *, tam=10, negrita=False, color=NOCHE, cursiva=False, fondo=None, hasta=None, wrap=True,
              v='top', h='left'):
        ws = self.ws
        if hasta:
            ws.merge_cells(f'{ref}:{hasta}')
        c = ws[ref]
        c.value = valor
        c.font = Font(name='Arial', size=tam, bold=negrita, italic=cursiva, color=color)
        c.alignment = Alignment(wrap_text=wrap, vertical=v, horizontal=h)
        if fondo:
            for fila in ws[f'{ref}:{hasta or ref}']:
                for x in fila:
                    x.fill = relleno(fondo)
        return c

    def escribir(self, ref, valor=None, *, hasta=None, numero=False, centro=False, negrita=False):
        """Celda amarilla para escribir: se desbloquea."""
        ws = self.ws
        if hasta:
            ws.merge_cells(f'{ref}:{hasta}')
        for fila in ws[f'{ref}:{hasta or ref}']:
            for x in fila:
                x.fill = relleno(AMARILLO)
                x.border = borde_amarillo
                x.protection = Protection(locked=False)
        c = ws[ref]
        if valor is not None:
            c.value = valor
        c.font = Font(name='Arial', size=10, bold=negrita, color=NOCHE)
        c.alignment = Alignment(wrap_text=True, vertical='center' if centro or numero else 'top',
                                horizontal='center' if centro else 'left')
        if numero:
            c.number_format = PESOS
        return c

    def seccion(self, fila, numero, titulo, nota=None):
        self.texto(f'A{fila}', f'{numero} · {titulo}', tam=11.5, negrita=True, color=FRAMBUESA, hasta=f'F{fila}', v='bottom')
        self.alto(fila, 24)
        if nota:
            self.texto(f'A{fila + 1}', nota, tam=9, color=GRIS, hasta=f'F{fila + 1}')
            self.alto(fila + 1, 26 if len(nota) < 130 else 38)

    def rotulo(self, ref, valor, hasta=None):
        c = self.texto(ref, valor, negrita=True, fondo=FONDO, hasta=hasta, v='center')
        c.border = borde
        return c


def armar(ws, *, ejemplo):
    """ejemplo: None para «Tu entrega», o el diccionario del caso resuelto."""
    H = Hoja(ws)
    E = ejemplo or {}

    H.texto('A1', 'Taller 2 · Módulo 2 · Tema 4 · IA generativa para entornos laborales', tam=9, negrita=True,
            color=FRAMBUESA, hasta='F1', v='bottom')
    H.texto('A2', 'Una fórmula para tu planilla, comprobada' + (' · EJEMPLO RESUELTO' if ejemplo else ''), tam=15,
            negrita=True, hasta='F2', v='center')
    H.alto(2, 26)
    if ejemplo:
        aviso = ('Así quedó la entrega de Camila, asistente administrativa en una constructora (caso ficticio). '
                 'Úsala de guía; tu entrega va en la pestaña «Tu entrega».')
    else:
        aviso = ('Escribe solo en las celdas amarillas. Si te trabas, mira la pestaña «Ejemplo» (abajo): '
                 'es la misma planilla, ya resuelta.')
    H.texto('A3', aviso, tam=10, negrita=True, color=NOCHE, fondo=AMARILLO, hasta='F3', v='center')
    H.alto(3, 36)

    H.rotulo('A4', 'Nombre')
    H.escribir('B4', E.get('nombre'), hasta='C4')
    H.rotulo('D4', 'Cargo')
    H.escribir('E4', E.get('cargo'), hasta='F4')
    H.alto(4, 22)

    # 1 · Pregunta
    H.seccion(6, 1, 'Tu pregunta', 'En una línea: algo que hoy respondes a mano, como cuánto suma un tipo de gasto o '
              'cuántas unidades quedan.')
    H.escribir('A8', E.get('pregunta'), hasta='F8')
    H.alto(8, 34)

    # 2 · Tabla de prueba
    nota_tabla = ('Ya trae datos inventados: úsalos o cámbialos por columnas y datos de tu trabajo, siempre inventados. '
                  'Encabezados en la fila 12 y datos de la fila 13 a la 20 (de 5 a 8 filas).')
    H.seccion(10, 2, 'Tabla de prueba', E.get('nota_tabla', nota_tabla))
    encabezados, filas = E.get('tabla', TABLA_ENTREGA)
    for j, col in enumerate(COLS):
        c = H.escribir(f'{col}12', encabezados[j] if j < len(encabezados) else None, negrita=True, centro=True)
    H.alto(12, 22)
    for k in range(8):
        fila = filas[k] if k < len(filas) else []
        for j, col in enumerate(COLS):
            valor = fila[j] if j < len(fila) else None
            es_monto = isinstance(valor, int) and valor >= 1000 and encabezados[j] in ('Monto', 'Total')
            H.escribir(f'{col}{13 + k}', valor, numero=es_monto, centro=isinstance(valor, int) and not es_monto)
            if j < len(encabezados) and encabezados[j] in ('Monto', 'Total'):
                ws[f'{col}{13 + k}'].number_format = PESOS
        H.alto(13 + k, 18)

    # Ejemplo: criterio al lado de la tabla (H12:H14)
    for ref, valor in E.get('extra', {}).items():
        if ref.startswith('!'):
            H.texto(ref[1:], valor, negrita=True, fondo=FONDO, v='center', h='center').border = borde
        else:
            H.escribir(ref, valor, centro=True)

    # 3 · Comprobación a mano
    H.seccion(22, 3, 'Tu comprobación a mano', 'Antes de pedir la fórmula: calcula el resultado sin fórmulas. Escribe el '
              'número en B24 y, al lado, cómo lo sacaste.')
    H.rotulo('A24', 'Resultado a mano')
    H.escribir('B24', E.get('a_mano'), numero=True)
    H.escribir('C24', E.get('como'), hasta='F24')
    H.alto(24, 34)

    # 4 · Pedido a la IA, armado solo
    H.seccion(25, 4, 'Pide la fórmula a la IA')
    H.alto(25, 24)
    prompt = ('="Uso [Excel / Hojas de cálculo de Google] en español, con punto y coma como separador. '
              'Mi tabla tiene los encabezados en la fila 12 y los datos de la fila 13 a la 20. Columnas: "'
              '&"A = "&IF(A12="","[columna]",A12)&", B = "&IF(B12="","[columna]",B12)&", C = "&IF(C12="","[columna]",C12)'
              '&IF(D12="","",", D = "&D12)&IF(E12="","",", E = "&E12)&IF(F12="","",", F = "&F12)'
              '&". Quiero responder: "&IF(A8="","[tu pregunta]",A8)'
              '&" Necesito una fórmula para la celda B29. Entrega la fórmula y explica cada argumento."')
    c = H.texto('A26', prompt, tam=10, color=NOCHE, fondo='E3F0FB', hasta='F26', v='center')
    c.font = Font(name='Consolas', size=10, color=NOCHE)
    for x in ws['A26:F26'][0]:
        x.border = borde
    H.alto(26, 104)
    H.texto('A27', 'El pedido se arma solo con tu pregunta y tus columnas: copia la celda de arriba (Ctrl + C), pégala en '
            'Gemini y cambia lo que está entre [corchetes]. La fórmula que te dé, pégala aquí con un apóstrofo (\') al '
            'inicio para que se vea como texto:', tam=9, color=GRIS, hasta='F27')
    H.alto(27, 38)
    H.rotulo('A28', 'Fórmula de la IA, tal cual')
    c = H.escribir('B28', E.get('formula_ia'), hasta='F28')
    if E.get('formula_ia'):
        c.data_type = 's'   # se ve como texto, sin calcularse
    H.alto(28, 24)

    # 5 · Resultado y semáforo
    H.rotulo('A29', 'Resultado de la fórmula')
    c = H.escribir('B29', E.get('resultado'), numero=True)
    c.font = Font(name='Arial', size=11, bold=True, color=NOCHE)
    semaforo = ('=IF(OR(B24="",B29=""),"← Pega la fórmula en B29 (la celda amarilla) y escribe tu cálculo a mano en B24",'
                'IFERROR(IF(ABS(B29-B24)<0.5,"✓ Coincide con tu cálculo a mano",'
                '"✗ No coincide con tu cálculo a mano: revisa el rango, el criterio o tu cálculo"),'
                '"✗ La fórmula da error o no es un número: revísala"))')
    H.texto('C29', semaforo, tam=10, negrita=True, hasta='F29', v='center')
    H.alto(29, 30)
    ws.conditional_formatting.add('C29:F29', FormulaRule(formula=['LEFT($C$29,1)="✓"'], fill=relleno('D8F2DF'),
                                                         font=Font(color='13703A', bold=True)))
    ws.conditional_formatting.add('C29:F29', FormulaRule(formula=['LEFT($C$29,1)="✗"'], fill=relleno('FBE0E5'),
                                                         font=Font(color='A3213D', bold=True)))

    # 6 · Error
    H.seccion(31, 5, 'El error que encontraste o corregiste', 'Cambia un dato y mira si el resultado cambia como '
              'esperabas, o lee la fórmula en una celda copiada. Si no hallas ninguno, quita los signos $, copia la '
              'fórmula y corrige lo que cambió.')
    for fila, (rot, clave) in enumerate([('Qué estaba mal', 'mal'), ('Cómo lo detectaste', 'como_detectaste'),
                                         ('Qué cambiaste', 'cambiaste')], start=33):
        H.rotulo(f'A{fila}', rot)
        H.escribir(f'B{fila}', E.get(clave), hasta=f'F{fila}')
        H.alto(fila, 36)

    H.texto('A37', 'Antes de subir: solo datos inventados, sin nombres, RUT, montos ni documentos reales. En Excel, guarda '
            'y sube este .xlsx. En Google Sheets: Archivo → Descargar → Microsoft Excel (.xlsx), o comparte tu copia como '
            '«Cualquier persona con el enlace: Lector» y pega el enlace. Se sube en el aula: Módulo 2 → Tema 4 → '
            '«Entrega y revisión docente».', tam=9, cursiva=True, color=FRAMBUESA, hasta='F37')
    H.alto(37, 50)

    # Bloqueo sin contraseña: solo se escribe en lo amarillo
    ws.protection = SheetProtection(sheet=True, formatColumns=False, formatRows=False, selectLockedCells=False,
                                    selectUnlockedCells=False)
    ws.page_setup.orientation = 'portrait'
    ws.page_setup.fitToWidth = 1
    ws.page_setup.fitToHeight = 0
    ws.sheet_properties.pageSetUpPr.fitToPage = True
    ws.print_area = 'A1:F37'


TABLA_ENTREGA = (
    ['Pedido', 'Área', 'Insumo', 'Cantidad', 'Monto', 'Estado'],
    [
        ['P-201', 'Contabilidad', 'Resmas de papel', 10, 32000, 'Entregado'],
        ['P-202', 'Bodega', 'Cajas de archivo', 25, 47500, 'Pendiente'],
        ['P-203', 'Recepción', 'Tóner de impresora', 2, 118000, 'Entregado'],
        ['P-204', 'Contabilidad', 'Carpetas', 40, 22000, 'Pendiente'],
        ['P-205', 'Bodega', 'Cinta de embalaje', 30, 27000, 'Entregado'],
        ['P-206', 'Recepción', 'Lápices', 50, 15000, 'Pendiente'],
    ],
)

EJEMPLO = {
    'nombre': 'Camila Soto (ficticia)',
    'cargo': 'Asistente administrativa, constructora',
    'pregunta': '¿Cuánto suman las facturas que todavía están pendientes de pago?',
    'nota_tabla': 'Sus columnas y seis facturas inventadas. Al lado, en las columnas H e I, los estados que quiere sumar y su total.',
    'tabla': (
        ['Factura', 'Proveedor', 'Tipo', 'Monto', 'Estado'],
        [
            [1101, 'Áridos del Sur', 'Materiales', 850000, 'Pagada'],
            [1102, 'Ferretería Central', 'Materiales', 120000, 'Pendiente'],
            [1103, 'Hormigones Norte', 'Materiales', 2300000, 'Pendiente'],
            [1104, 'Aseo Total', 'Servicios', 95000, 'Pagada'],
            [1105, 'Transportes Lira', 'Servicios', 410000, 'Pendiente'],
            [1106, 'Ferretería Central', 'Materiales', 64000, 'Pagada'],
        ],
    ),
    'extra': {'!H12': 'Estado', '!I12': 'Total', 'H13': 'Pendiente', 'H14': 'Pagada',
              'I13': '=SUMIF($E$13:$E$18,H13,$D$13:$D$18)', 'I14': '=SUMIF($E$13:$E$18,H14,$D$13:$D$18)'},
    'a_mano': 2830000,
    'como': 'Sumé a mano las tres facturas pendientes: 120.000 + 2.300.000 + 410.000.',
    'formula_ia': '=SUMAR.SI(E13:E18;H13;D13:D18)',
    'resultado': '=SUMIF($E$13:$E$18,H13,$D$13:$D$18)',
    'mal': 'Al copiar la fórmula de la IA a la celda de abajo (Pagada), los rangos bajaron una fila (E14:E19 y D14:D19) '
           'y el total dio 159.000 en vez de 1.009.000.',
    'como_detectaste': 'Comparé con mi cálculo a mano y leí la fórmula de la celda copiada en la barra de fórmulas.',
    'cambiaste': 'Fijé los rangos con $ y dejé el estado relativo: =SUMAR.SI($E$13:$E$18;H13;$D$13:$D$18).',
}


def crear(ruta):
    wb = Workbook()
    ws = wb.active
    ws.title = 'Tu entrega'
    armar(ws, ejemplo=None)
    ej = wb.create_sheet('Ejemplo')
    ej.sheet_properties.tabColor = FRAMBUESA
    ws.sheet_properties.tabColor = AMARILLO_BORDE
    armar(ej, ejemplo=EJEMPLO)
    for x in ('I13', 'I14'):
        ej[x].number_format = PESOS
    ws['B4'].parent.sheet_view.selection[0].activeCell = 'B4'
    ws.sheet_view.selection[0].sqref = 'B4'
    wb.active = 0
    wb.properties.title = 'Una fórmula para tu planilla, comprobada'
    wb.properties.creator = 'Empoderatech'
    wb.save(ruta)


if __name__ == '__main__':
    destino = AQUI / 'entrega-m2-4.xlsx'
    crear(destino)
    print('Planilla guiada:', destino)
