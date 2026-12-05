from pathlib import Path

import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd


ROOT = Path(__file__).resolve().parent
DATA = ROOT / 'data'
CHARTS = ROOT / 'graficos'


def save(fig, name, source):
    fig.text(.04, .025, source, fontsize=9, color='#555555')
    fig.savefig(CHARTS / name, dpi=160, bbox_inches='tight')
    plt.close(fig)


def bars(name, title, labels, values, source):
    values = np.asarray(values, dtype=float)
    assert len(labels) == len(values) and len(values) > 0 and np.isfinite(values).all()
    fig, ax = plt.subplots(figsize=(12, 6.4))
    y = np.arange(len(values))
    ax.barh(y, values, color='#154867', height=.54)
    ax.set_yticks(y, labels)
    ax.invert_yaxis()
    ax.set_xlim(0, values.max() * 1.22)
    for position, value in zip(y, values):
        ax.text(value + values.max() * .015, position, f'{value:.1f}%', va='center')
    ax.set_title(title, loc='left', fontsize=18, fontweight='bold', color='#154867')
    ax.set_xlabel('Porcentaje')
    ax.spines[['top', 'right']].set_visible(False)
    ax.grid(axis='x', alpha=.15)
    ax.set_axisbelow(True)
    fig.subplots_adjust(left=.27, bottom=.16, top=.88)
    save(fig, name, source)


def main():
    CHARTS.mkdir(exist_ok=True)
    matricula = pd.read_csv(DATA / 'matricula_2022_2026_conciliada.csv', encoding='utf-8-sig')
    assert len(matricula) == 10 and matricula['semestre'].iloc[[0, -1]].tolist() == ['2022-10', '2026-20']
    values = matricula['matricula'].to_numpy(dtype=int)
    fig, ax = plt.subplots(figsize=(12, 6.4))
    x = np.arange(len(matricula))
    ax.plot(x, values, marker='o', linewidth=2.5, color='#154867')
    ax.set_xticks(x, matricula['semestre'], rotation=35)
    ax.set_ylim(values.min() - 8000, values.max() + 8000)
    for position, value in zip(x, values):
        ax.annotate(f'{value:,}', (position, value), xytext=(0, 9), textcoords='offset points', ha='center', fontsize=9)
    ax.set_title('Matrícula por semestre, 2022 a 2026', loc='left', fontsize=18, fontweight='bold', color='#154867')
    ax.set_ylabel('Estudiantes inscritos')
    ax.spines[['top', 'right']].set_visible(False)
    ax.grid(axis='y', alpha=.15)
    fig.subplots_adjust(bottom=.18, top=.88)
    save(fig, '04_matricula_2022_2026.png', 'UASD. El corte 2026-20 es preliminar y anterior al retiro oficial.')

    movilidad = pd.read_csv(DATA / 'fuentes' / 'movilidad_uasd_2025_10.csv', encoding='utf-8-sig')
    tiempo = movilidad.loc[movilidad['variable'].eq('antiguedad_universidad')]
    assert np.isclose(tiempo['porcentaje'].sum(), 100)
    bars('permanencia_encuestados_2025.png', 'Tiempo en la UASD de los estudiantes encuestados',
         tiempo['categoria'], tiempo['porcentaje'], 'Brito, sede central 2025-10. Encuesta a 646 estudiantes activos.')

    sexo = pd.read_csv(DATA / 'perfil_sexo.csv', encoding='utf-8-sig')
    bars('perfil_sexo.png', 'Sexo de quienes interrumpieron en UASD',
         sexo['categoria'], sexo['Composición (%)'], 'ENHOGAR 2024. Composición estimada entre quienes indicaron procedencia UASD.')

    edad = pd.read_csv(DATA / 'perfil_edad.csv', encoding='utf-8-sig')
    edad = edad.loc[edad['Porcentaje'].ge(1)]
    bars('perfil_edad.png', 'Edad de estudiantes inscritos, 2025-10',
         edad['Edad'], edad['Porcentaje'], 'UASD, inscritos 2025-10. Distribución de quienes estaban matriculados.')


if __name__ == '__main__':
    main()
