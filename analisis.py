"""Regenera los gráficos de matrícula, permanencia, perfil y entorno desde data/."""
from pathlib import Path
import csv
from PIL import Image, ImageDraw, ImageFont

ROOT = Path(__file__).resolve().parent
DATA, CHARTS = ROOT / 'data', ROOT / 'graficos'
CHARTS.mkdir(exist_ok=True)
FONT = ImageFont.truetype('C:/Windows/Fonts/arial.ttf', 24)
BOLD = ImageFont.truetype('C:/Windows/Fonts/arialbd.ttf', 36)
SMALL = ImageFont.truetype('C:/Windows/Fonts/arial.ttf', 19)


def table(name):
    with (DATA / name).open(encoding='utf-8-sig', newline='') as file:
        return list(csv.DictReader(file))


def bars(filename, title, labels, values, source, pct=False):
    assert labels and len(labels) == len(values) and min(values) >= 0
    image = Image.new('RGB', (1500, 800), 'white')
    draw = ImageDraw.Draw(image)
    draw.text((55, 40), title, font=BOLD, fill='#154867')
    step = min(83, 525 // len(labels))
    scale = max(values) or 1
    for i, (label, value) in enumerate(zip(labels, values)):
        y = 135 + i * step
        draw.text((55, y), str(label)[:34], font=FONT, fill='#222222')
        end = 550 + round(715 * value / scale)
        draw.rectangle((550, y, end, y + 32), fill='#154867')
        draw.text((end + 15, y), f'{value:.1f}%' if pct else f'{value:,.0f}', font=FONT, fill='#222222')
    draw.text((55, 745), source, font=SMALL, fill='#555555')
    image.save(CHARTS / filename)


def line(filename, title, labels, values, source):
    assert len(labels) == len(values) >= 2
    image = Image.new('RGB', (1500, 800), 'white')
    draw = ImageDraw.Draw(image)
    draw.text((55, 40), title, font=BOLD, fill='#154867')
    low, high = min(values) - 5000, max(values) + 5000
    points = [(110 + i * 135, 630 - round((v - low) / (high - low) * 450)) for i, v in enumerate(values)]
    draw.line(points, fill='#154867', width=6)
    for (x, y), label, value in zip(points, labels, values):
        draw.ellipse((x-7, y-7, x+7, y+7), fill='#154867')
        draw.text((x-37, y-32), f'{value:,}', font=SMALL, fill='#222222')
        draw.text((x-33, 666), label, font=SMALL, fill='#222222')
    draw.text((55, 745), source, font=SMALL, fill='#555555')
    image.save(CHARTS / filename)


def main():
    m = table('matricula_2022_2026_conciliada.csv')
    assert len(m) == 10 and m[0]['semestre'] == '2022-10' and m[-1]['semestre'] == '2026-20'
    line('04_matricula_2022_2026.png', 'Matrícula por semestre, 2022 a 2026',
         [r['semestre'] for r in m], [int(r['matricula']) for r in m],
         'UASD, inscritos por semestre. El último corte (2026-20) es preliminar y anterior al retiro oficial.')
    movilidad = table('fuentes/movilidad_uasd_2025_10.csv')
    tiempo = [r for r in movilidad if r['variable'] == 'antiguedad_universidad']
    assert sum(float(r['porcentaje']) for r in tiempo) == 100
    bars('permanencia_encuestados_2025.png', 'Tiempo en la UASD de los estudiantes encuestados',
         [r['categoria'] for r in tiempo], [float(r['porcentaje']) for r in tiempo],
         'Brito, sede central, 2025-10. Encuesta a 646 estudiantes activos.', True)
    s = table('perfil_sexo.csv')
    bars('perfil_sexo.png', 'Sexo de quienes interrumpieron en UASD',
         [r['categoria'] for r in s], [float(r['Composición (%)']) for r in s],
         'ENHOGAR 2024, composición estimada; no es tasa por sexo.', True)
    a = table('perfil_edad.csv')
    a = [r for r in a if float(r['Porcentaje']) >= 1]
    bars('perfil_edad.png', 'Edad de estudiantes inscritos, 2025-10',
         [r['Edad'] for r in a], [float(r['Porcentaje']) for r in a],
         'UASD, inscritos. No representa la edad de quienes abandonaron.', True)
if __name__ == '__main__':
    main()
