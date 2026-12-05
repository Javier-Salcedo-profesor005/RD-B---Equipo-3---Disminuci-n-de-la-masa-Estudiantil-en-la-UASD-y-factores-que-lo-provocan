from pathlib import Path

import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd


ROOT = Path(__file__).resolve().parent
DATA = ROOT / 'data'
CHARTS = ROOT / 'graficos'


def units(file, sheet, name_column, value_column):
    table = pd.read_excel(DATA / 'fuentes' / file, sheet_name=sheet, header=None)
    names = table.iloc[:, name_column]
    values = pd.to_numeric(table.iloc[:, value_column], errors='coerce')
    selected = names.astype('string').str.startswith(('Facultad de ', 'Organismos Acad')).fillna(False)
    result = pd.Series(values[selected].to_numpy(dtype=int), index=names[selected].to_numpy())
    total = values[names.eq('Total general')].iloc[0]
    assert len(result) == 10 and result.index.is_unique and result.sum() == total, file
    return result


def save(fig, name, source):
    fig.text(.04, .025, source, fontsize=9, color='#555555')
    fig.savefig(CHARTS / name, dpi=160, bbox_inches='tight')
    plt.close(fig)


def new_students():
    table = pd.read_excel(DATA / 'fuentes' / 'Estudiantes-de-Nuevo-Ingreso-por-Unidad-Academica-2026-10.xlsx',
                          sheet_name='Nuevo Ingreso', header=None)
    counts = pd.to_numeric(table.iloc[:, 1], errors='coerce')
    names = table.iloc[:, 0].astype('string')
    by_name = pd.Series(counts.to_numpy(), index=names.to_numpy())
    total = int(by_name['Total general'])
    values = np.array([by_name['Ciclo Básico'], by_name['Pre-Médica'],
                       counts[names.str.startswith('Facultad de ').fillna(False)].sum()], dtype=int)
    assert values.sum() == total and values[:2].sum() == by_name['Organismos Académicos Comunes']
    labels = ['Ciclo Básico', 'Pre-Médica', 'Ingreso directo a facultades']
    colors = ['#154867', '#168779', '#d27a30']
    fig, ax = plt.subplots(figsize=(11, 4.8))
    y = np.arange(len(values))[::-1]
    ax.barh(y, values, color=colors, height=.52)
    ax.scatter(values[-1], y[-1], color=colors[-1], s=75, zorder=3)
    ax.set_yticks(y, labels)
    ax.set_xlim(0, 12500)
    ax.set_xticks(np.arange(0, 12501, 2500))
    ax.set_xlabel('Estudiantes nuevos')
    for position, value in zip(y, values):
        ax.text(max(value + 180, 350), position, f'{value:,}  ({value / total:.1%})', va='center', fontsize=11)
    fig.suptitle('Nuevo ingreso por unidad académica, 2026-10', x=.05, y=.96, ha='left', fontsize=18, fontweight='bold', color='#154867')
    fig.text(.3, .82, f'Total: {total:,} estudiantes', fontsize=13, color='#154867')
    ax.spines[['top', 'right', 'left']].set_visible(False)
    ax.tick_params(axis='y', length=0)
    ax.grid(axis='x', alpha=.15)
    ax.set_axisbelow(True)
    fig.subplots_adjust(left=.3, right=.94, bottom=.24, top=.73)
    save(fig, '08_nuevo_ingreso_2026.png', 'UASD, nuevo ingreso 2026-10, después del retiro oficial de asignaturas.')


def main():
    CHARTS.mkdir(exist_ok=True)
    year_2025 = units('inscritos_2025-10.xlsx', 'Facultad y Sexo', 1, 3)
    year_2026 = units('inscritos_2026-10.xlsx', 'Facultad, escuela y carrera', 0, 1)
    late_2026 = units('inscritos_2026-20.xlsx', 'Facultad, escuela y carrera', 0, 1)
    assert set(year_2025.index) == set(year_2026.index) == set(late_2026.index)
    year_2026 = year_2026.reindex(year_2025.index)
    late_2026 = late_2026.reindex(year_2025.index)
    table = pd.DataFrame({'unidad': year_2025.index, 'inscritos_2025_10': year_2025.values,
                          'inscritos_2026_10': year_2026.values, 'inscritos_2026_20': late_2026.values})
    table.to_csv(DATA / 'matricula_unidades_2025_2026.csv', index=False, encoding='utf-8-sig')

    ranked = late_2026.sort_values(ascending=False)
    labels = ranked.index.str.replace('Facultad de ', '', regex=False).str.replace('Organismos Académicos Comunes', 'Ciclo básico y pre-médica', regex=False)
    y = np.arange(len(ranked))
    fig, ax = plt.subplots(figsize=(12, 6.4))
    ax.hlines(y, 0, ranked.values, color='#9bb7c4', linewidth=3)
    ax.scatter(ranked.values, y, color='#154867', s=80)
    ax.set_yticks(y, labels)
    ax.invert_yaxis()
    ax.set_xlim(0, ranked.max() * 1.18)
    for position, value in zip(y, ranked.values):
        ax.text(value + ranked.max() * .015, position, f'{value:,}', va='center')
    ax.set_title('Matrícula por unidad académica, 2026-20', loc='left', fontsize=18, fontweight='bold', color='#154867')
    ax.spines[['top', 'right', 'bottom']].set_visible(False)
    ax.tick_params(axis='x', bottom=False, labelbottom=False)
    fig.subplots_adjust(left=.33, bottom=.15, top=.88)
    save(fig, '06_unidades_2026.png', 'UASD, corte preliminar de septiembre, anterior al retiro oficial.')

    change = (year_2026 - year_2025).sort_values()
    labels = change.index.str.replace('Facultad de ', '', regex=False).str.replace('Organismos Académicos Comunes', 'Ciclo básico y pre-médica', regex=False)
    fig, ax = plt.subplots(figsize=(12, 6.4))
    bars = ax.barh(np.arange(len(change)), change.values, color=np.where(change.values < 0, '#b75b59', '#168779'))
    ax.bar_label(bars, labels=[f'{value:+,}' for value in change.values], padding=4)
    ax.set_yticks(np.arange(len(change)), labels)
    ax.invert_yaxis()
    ax.axvline(0, color='#7e8c94', linewidth=1)
    ax.set_xlim(change.min() * 1.2, max(change.max() * 2, 1500))
    ax.set_title('Cambio por unidad: 2025-10 a 2026-10', loc='left', fontsize=18, fontweight='bold', color='#154867')
    ax.spines[['top', 'right']].set_visible(False)
    fig.subplots_adjust(left=.33, bottom=.15, top=.88)
    save(fig, '07_cambio_unidades_2025_2026.png', 'UASD, cortes del mismo semestre de 2025 y 2026. Diferencia neta de inscritos.')
    new_students()
    print('Unidades académicas verificadas:', len(table))


if __name__ == '__main__':
    main()
