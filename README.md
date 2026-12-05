# Disminución de estudiantes de la UASD y factores asociados

Integrantes: Ismael Pepén, Vanessa Rodriguez, Alba Carrasco y Edwin Leandro Barias.

El análisis se delimita a **2022–2026**. Compara cortes de matrícula e indicadores de contexto; no sigue trayectorias individuales ni prueba causas de deserción.

## Cinco puntos

1. Evolución de la matrícula y nuevo ingreso.
2. Tiempo en la universidad de los estudiantes activos encuestados en 2025.
3. Perfil demográfico.
4. Diferencias entre unidades académicas en 2025 y 2026.
5. Trabajo, movilidad y factores socioeconómicos.

## Archivos

- `analisis_integrado_uasd.ipynb`: notebook único, con doce gráficos del período y un gráfico histórico separado como archivo.
- `informes/Informe_integrado_UASD.docx`: informe con las mismas cifras y límites.
- `data/`: tablas de trabajo; `data/fuentes/`: archivos originales. `data/matricula_unidades_2025_2026.csv` resume las unidades académicas usadas.
- `graficos/`: figuras del informe. `graficos/integrante_5_originales/` conserva intactos los seis PNG de `proyecto_uasd.zip`.
- `graficos/fuera_del_analisis/` y `data/fuera_del_analisis/`: versiones anteriores y datos de 1995 o 2027 conservados para consulta, fuera de los resultados principales.
- `analisis.py`, `analisis_friccion.py`, `crear_informe.py`: generan gráficos calculados y el informe.

Desde esta carpeta, con Python y los paquetes de `requirements.txt`:

```powershell
python analisis.py
python analisis_friccion.py
python crear_informe.py
```

Abra `analisis_integrado_uasd.ipynb` en Jupyter desde la carpeta raíz. Las figuras se ven sin ejecutar celdas. Las celdas regeneran los gráficos calculados, sin alterar los originales del integrante 5. El gráfico de la cohorte de 1995 se conserva al final como archivo histórico y **no entra en las conclusiones 2022–2026**. La programación docente de 2027 queda fuera del análisis.

La estructura separa datos, análisis, figuras e informe, siguiendo los ejemplos del curso: [material extra](https://github.com/Javier-Salcedo-profesor005/Material-Extra-SIC26-RD-A-y-RD-B), [transporte](https://github.com/Javier-Salcedo-profesor005/RD-B---Equipo-6---Proyecto-transporte), [brecha digital](https://github.com/Javier-Salcedo-profesor005/RD-A---Equipo-5---Brecha-Digital-y-Empleabilidad-Juvenil-en-RD) y [averías eléctricas](https://github.com/Javier-Salcedo-profesor005/RD-A---Equipo-2---Estudio-de-las-averias-y-su-incidencia-en-la-calidad-del-servicio-electrico-en-RD). Todo permanece en esta carpeta local.


## Procedencia y fechas de corte

Para cada semestre se toma un solo total general. El CSV de resúmenes contiene dos copias del mismo registro de 2022-10. Para 2025 se usan los reportes semestrales incluidos en `data/fuentes/`, con 163,272 y 159,076 inscritos, respectivamente. Las memorias institucionales dan otras cifras y responden a una publicación distinta. [Resumen UASD de 2025](https://transparencia.uasd.edu.do/wp-content/uploads/2025/07/resumen_estadistico_1er_y_2do_trimestre_-_2025.pdf) · [Memorias institucionales de 2025](https://transparencia.uasd.edu.do/wp-content/uploads/2026/01/Memorias-Institucionales-2025.pdf)

El libro de 2025-20 lleva fecha de enero de 2026. El de 2026-20 identifica explícitamente sus cifras como preliminares, levantadas en septiembre antes del retiro oficial. Los gráficos se ordenan por semestre académico. El nuevo ingreso de 2026-10 corresponde al recuento posterior al retiro oficial de ese semestre.

Los datos de contexto proceden de los cuadros 53, 57 y 59 de la ONE y de una encuesta a 646 estudiantes activos de la sede central en 2025-10. En ENHOGAR, 2024 designa el año de la encuesta. Las interrupciones declaradas pudieron ocurrir antes. [Informe general ENHOGAR 2024](https://www.one.gob.do/media/3njbmpu5/informe-general-enhogar-2024.pdf) · [Estudio de movilidad de Brito](https://revistasacad.uasd.edu.do/index.php/rcfces/article/view/387)
