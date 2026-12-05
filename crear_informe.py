"""Arma el informe del análisis UASD 2022–2026."""
from pathlib import Path
from docx import Document
from docx.shared import Inches, Pt, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.oxml import OxmlElement
from docx.oxml.ns import qn

ROOT = Path(__file__).resolve().parent
OUT = ROOT / 'informes' / 'Informe_integrado_UASD.docx'
doc = Document()
sec = doc.sections[0]
sec.page_width, sec.page_height = Inches(8.5), Inches(11)
sec.top_margin = sec.bottom_margin = Inches(.75)
sec.left_margin = sec.right_margin = Inches(.85)
styles = doc.styles
styles['Normal'].font.name = 'Aptos'
styles['Normal'].font.size = Pt(10.5)
styles['Normal'].paragraph_format.space_after = Pt(7)
styles['Title'].font.name = 'Aptos Display'
styles['Title'].font.size = Pt(22)
styles['Title'].font.color.rgb = RGBColor(0, 0, 0)
border = OxmlElement('w:pBdr')
bottom = OxmlElement('w:bottom')
bottom.set(qn('w:val'), 'nil')
border.append(bottom)
styles['Title']._element.get_or_add_pPr().append(border)

doc.add_paragraph('Disminución de estudiantes de la UASD y factores asociados', style='Title')
doc.add_paragraph('Análisis descriptivo de 2022 a 2026', style='Subtitle')
doc.add_paragraph('4 de diciembre de 2026')
doc.add_heading('Resumen', 1)
doc.add_paragraph('La matrícula pasó de 172,977 inscritos en 2022-10 a 163,232 en 2026-20. El descenso entre esos dos cortes es de 9,745 inscritos (5.6%). El último recuento es preliminar y corresponde a septiembre, antes del retiro oficial de asignaturas.')
doc.add_paragraph('Los registros por unidad académica de 2025 y 2026 permiten localizar cambios de matrícula. Las encuestas de 2024 y 2025 aportan contexto sobre trabajo, traslado y situación económica. Sus poblaciones son distintas y no permiten atribuir causas a una persona o facultad.')
doc.add_paragraph('El análisis se limita a 2022–2026. La programación docente de 2027 no se usa. La cohorte de 1995 del integrante 5 se conserva como material histórico, fuera de las conclusiones del período.')
doc.add_heading('Fuentes y método', 1)
doc.add_paragraph('Se usan reportes UASD de inscritos y nuevo ingreso, ENHOGAR 2024 y una encuesta de movilidad UASD 2025-10. Para comparar unidades se contrastan los mismos semestres de 2025 y 2026. Una variación de matrícula puede combinar ingresos, reinscripciones, graduaciones y salidas; no equivale a deserción.')

figures = [
('Matrícula semestral 2022–2026', '04_matricula_2022_2026.png', 'El mínimo de los diez cortes fue de 148,642 inscritos en 2023-10. El dato de 2026-20 es preliminar.', 'UASD, resúmenes estadísticos e inscritos; data/matricula_2022_2026_conciliada.csv.'),
('Nuevo ingreso 2026-10', '08_nuevo_ingreso_2026.png', 'De 12,114 estudiantes nuevos, 10,520 ingresaron a Ciclo Básico. Es una distribución de entrada, no una tasa de permanencia.', 'UASD, Estudiantes de Nuevo Ingreso por Unidad Académica 2026-10.'),
('Tiempo en la universidad', 'permanencia_encuestados_2025.png', 'En 2025-10, el 31% de los 646 estudiantes activos encuestados llevaba más de cuatro años en la UASD. Una tasa de permanencia requeriría seguir a toda una cohorte desde su ingreso.', 'Brito, sede central, 2025-10. Distribución por antigüedad en la universidad.'),
('Composición por sexo de la interrupción', 'perfil_sexo.png', 'La composición se estima multiplicando el número publicado para cada sexo por su porcentaje de procedencia UASD y normalizando ambos resultados. ENHOGAR registra la respuesta en 2024 y puede recoger interrupciones anteriores. No representa el riesgo de abandono por sexo.', 'ONE, ENHOGAR 2024, cuadro 59; data/perfil_sexo.csv.'),
('Edad de estudiantes inscritos', 'perfil_edad.png', 'El grupo de 20 a 24 años concentra 37.77% de inscritos en 2025-10. No identifica edades de desertores.', 'UASD, Facultad y Edad 2025-10; data/perfil_edad.csv.'),
('Matrícula por unidad académica 2026-20', '06_unidades_2026.png', 'Las diez unidades suman 163,232 inscritos en el corte preliminar de septiembre. Su tamaño no mide riesgo de abandono.', 'UASD, inscritos 2026-20; data/matricula_unidades_2025_2026.csv.'),
('Cambio por unidad 2025-10 a 2026-10', '07_cambio_unidades_2025_2026.png', 'Los organismos académicos comunes pasaron de 54,198 a 44,879 inscritos, el mayor descenso entre las diez unidades. No se conoce cuántos de ellos cambiaron de unidad, se graduaron o dejaron de inscribirse.', 'UASD, inscritos 2025-10 y 2026-10; data/matricula_unidades_2025_2026.csv.'),
('Trabajo y movilidad', 'integrante_5_originales/01_movilidad.png', 'Indicadores no excluyentes de 646 estudiantes activos; describen carga de trabajo y traslado, no abandono.', 'Brito, encuesta de movilidad UASD 2025-10; gráfico original del integrante 5.'),
('Motivos de no asistencia superior', 'integrante_5_originales/02_motivos_superior.png', 'El 70.1% terminó estudios, 12.7% tenía que trabajar y 4.7% no tenía dinero. La encuesta es nacional.', 'ONE, ENHOGAR 2024, cuadro 57; gráfico original del integrante 5.'),
('Motivos económicos por grupo', 'integrante_5_originales/03_motivos_socioeconomicos.png', 'Trabajo y falta de dinero suman 53.6% en el grupo muy bajo y 21.4% en el alto. Incluye todos los niveles educativos.', 'ONE, ENHOGAR 2024, cuadro 57; gráfico original del integrante 5.'),
('Asistencia superior por grupo', 'integrante_5_originales/04_asistencia_superior.png', 'Compara tasas nacionales de asistencia superior por grupo socioeconómico y sexo. No es una tasa de deserción UASD.', 'ONE, ENHOGAR 2024, cuadro 53; gráfico original del integrante 5.'),
('Institución de procedencia', 'integrante_5_originales/05_institucion.png', 'Distribuye quienes interrumpieron estudios por institución previa. Sin matrícula inicial por institución no compara riesgos.', 'ONE, ENHOGAR 2024, cuadro 59; gráfico original del integrante 5.'),
]

def figure(number, title, file, reading, source):
    doc.add_page_break()
    doc.add_heading(f'Gráfico {number}  {title}', 1)
    p = doc.add_paragraph()
    p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p.add_run().add_picture(str(ROOT / 'graficos' / file), width=Inches(6.8))
    p = doc.add_paragraph()
    p.add_run('Lectura y límite. ').bold = True
    p.add_run(reading)
    p = doc.add_paragraph()
    p.add_run('Fuente. ').bold = True
    p.add_run(source)

for number, row in enumerate(figures, 1):
    figure(number, *row)

doc.add_heading('Conclusión', 1)
doc.add_paragraph('Los cortes muestran cambios de matrícula, especialmente en organismos académicos comunes. Las fuentes sobre trabajo, movilidad y condiciones económicas señalan temas para investigar, pero no vinculan esos factores con la trayectoria individual de estudiantes UASD. Para medir abandono y sus posibles causas se necesitaría seguir, de forma anónima, a cada estudiante entre semestres.')
doc.add_page_break()
doc.add_heading('Material histórico conservado', 1)
doc.add_paragraph('El siguiente gráfico original del integrante 5 corresponde a la cohorte de 1995. Se conserva sin modificar y no forma parte del análisis ni de las conclusiones de 2022–2026.')
p = doc.add_paragraph()
p.alignment = WD_ALIGN_PARAGRAPH.CENTER
p.add_run().add_picture(str(ROOT / 'graficos' / 'integrante_5_originales' / '08_cohorte.png'), width=Inches(6.8))
doc.add_paragraph('Fuente: Brea de Cabral, cohorte de ingreso 1995, seguimiento hasta 2004-2.')

OUT.parent.mkdir(exist_ok=True)
doc.save(OUT)
print(OUT)
