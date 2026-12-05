"""Compara unidades académicas de UASD en 2025 y 2026."""
from pathlib import Path
import csv
from openpyxl import load_workbook
from PIL import Image, ImageDraw, ImageFont

ROOT = Path(__file__).resolve().parent
DATA, CHARTS = ROOT / 'data', ROOT / 'graficos'
FONT = 'C:/Windows/Fonts/arial.ttf'
BOLD = 'C:/Windows/Fonts/arialbd.ttf'


def unidades(archivo, nombre_columna, valor_columna, hoja_nombre=None):
    libro = load_workbook(DATA / 'fuentes' / archivo, read_only=True, data_only=True)
    hoja = libro[hoja_nombre] if hoja_nombre else libro.active
    filas = {}
    total = None
    for fila in hoja.values:
        if len(fila) <= max(nombre_columna, valor_columna):
            continue
        nombre, valor = fila[nombre_columna], fila[valor_columna]
        if nombre == 'Total general' and isinstance(valor, (int, float)):
            total = int(valor)
        if isinstance(nombre, str) and (nombre.startswith('Facultad de ') or nombre.startswith('Organismos Acad')):
            assert nombre not in filas and isinstance(valor, (int, float))
            filas[nombre] = int(valor)
    assert len(filas) == 10 and sum(filas.values()) == total, archivo
    libro.close()
    return filas


def lienzo(titulo, nota):
    im = Image.new('RGB', (1500, 800), 'white')
    d = ImageDraw.Draw(im)
    d.text((55, 35), titulo, fill='#15384f', font=ImageFont.truetype(BOLD, 36))
    d.text((55, 745), nota, fill='#555555', font=ImageFont.truetype(FONT, 19))
    return im, d


def nuevo_ingreso():
    ruta = DATA / 'fuentes' / 'Estudiantes-de-Nuevo-Ingreso-por-Unidad-Academica-2026-10.xlsx'
    libro = load_workbook(ruta, read_only=True, data_only=True)
    datos = {nombre: n for nombre, n in libro['Nuevo Ingreso'].values if isinstance(n, int)}
    libro.close()
    total = datos['Total general']
    valores = [datos['Ciclo Básico'], datos['Pre-Médica'],
               sum(n for nombre, n in datos.items() if nombre.startswith('Facultad de '))]
    assert sum(valores) == total and sum(valores[:2]) == datos['Organismos Académicos Comunes']
    im, d = lienzo('Nuevo ingreso por unidad académica, 2026-10',
                   'Fuente: UASD, Estudiantes de Nuevo Ingreso por Unidad Académica 2026-10.')
    d.text((60, 175), f'{total:,} estudiantes de nuevo ingreso', font=ImageFont.truetype(BOLD, 30), fill='#15384f')
    acumulado = 0
    for i, (nombre, n, color) in enumerate(zip(['Ciclo Básico', 'Pre-Médica', 'Ingreso directo a facultades'],
                                              valores, ['#154867', '#168779', '#d27a30'])):
        inicio = 60 + round(1360 * acumulado / total)
        acumulado += n
        fin = 60 + round(1360 * acumulado / total)
        if fin > inicio:
            d.rectangle((inicio, 260, fin-1, 355), fill=color)
        y = 435 + 73*i
        d.rectangle((60, y, 90, y+30), fill=color)
        d.text((115, y), f'{nombre}   {n:,} ({n/total:.1%})', font=ImageFont.truetype(FONT, 27), fill='#15384f')
    im.save(CHARTS / '08_nuevo_ingreso_2026.png')


def graficos():
    a = unidades('inscritos_2025-10.xlsx', 1, 3, 'Facultad y Sexo')
    b = unidades('inscritos_2026-10.xlsx', 0, 1, 'Facultad, escuela y carrera')
    c = unidades('inscritos_2026-20.xlsx', 0, 1, 'Facultad, escuela y carrera')
    assert set(a) == set(b) == set(c)
    with (DATA / 'matricula_unidades_2025_2026.csv').open('w', newline='', encoding='utf-8-sig') as f:
        w = csv.writer(f)
        w.writerow(['unidad', 'inscritos_2025_10', 'inscritos_2026_10', 'inscritos_2026_20'])
        w.writerows((k, a[k], b[k], c[k]) for k in a)

    etiquetas = sorted(c, key=c.get, reverse=True)
    im, d = lienzo('Matrícula por unidad académica, 2026-20',
                   'Fuente: UASD, inscritos 2026-20. Corte preliminar de septiembre, anterior al retiro oficial.')
    for i, k in enumerate(etiquetas):
        y = 128 + i * 55
        corto = k.replace('Facultad de ', '').replace('Organismos Académicos Comunes', 'Ciclo básico y pre-médica')
        x = 675 + round(540 * c[k] / max(c.values()))
        d.text((55, y-12), corto, fill='#202830', font=ImageFont.truetype(FONT, 22))
        d.line((675, y, x, y), fill='#9bb7c4', width=5)
        d.ellipse((x-10, y-10, x+10, y+10), fill='#154867' if i else '#d27a30')
        d.text((x+18, y-15), f'{c[k]:,}', fill='#202830', font=ImageFont.truetype(BOLD, 22))
    im.save(CHARTS / '06_unidades_2026.png')

    cambios = sorted(a, key=lambda k: b[k] - a[k])
    mayor = max(abs(b[k] - a[k]) for k in cambios)
    im, d = lienzo('Cambio por unidad: 2025-10 a 2026-10',
                   'Fuente: UASD, cortes comparables 2025-10 y 2026-10. La diferencia no mide deserción.')
    d.line((1050, 115, 1050, 700), fill='#7e8c94', width=2)
    for i, k in enumerate(cambios):
        y = 137 + i * 55
        corto = k.replace('Facultad de ', '').replace('Organismos Académicos Comunes', 'Ciclo básico y pre-médica')
        cambio = b[k] - a[k]
        x = 1050 + round(275 * cambio / mayor)
        d.text((55, y-13), corto, fill='#202830', font=ImageFont.truetype(FONT, 22))
        d.rectangle((min(1050, x), y-12, max(1050, x), y+13), fill='#b75b59' if cambio < 0 else '#168779')
        d.text((x-125 if cambio < 0 else x+12, y-15), f'{cambio:+,}', fill='#202830', font=ImageFont.truetype(BOLD, 21))
    im.save(CHARTS / '07_cambio_unidades_2025_2026.png')
    print('Unidades académicas verificadas:', len(a))


if __name__ == '__main__':
    CHARTS.mkdir(exist_ok=True)
    graficos()
    nuevo_ingreso()
