# Datos y evidencias: Inteligencia artificial y AIOps en la automatización de la gestión de incidentes de servicios de TI. Revisión sistemática (2019-2026)

## Autores
- Verenisse Lucy Cuellar Reyes, Universidad Tecnológica del Perú. ORCID: 0000-0000-0000-0000 *(reemplazar)*
- Hugo Gabriel Rojas Cuba, Universidad Tecnológica del Perú. ORCID: 0000-0000-0000-0000 *(reemplazar)*

## Artículo asociado
"Inteligencia artificial y AIOps en la automatización de la gestión de incidentes de servicios de TI: una revisión sistemática (2019-2026)". Estado: en preparación (curso Formación para la Investigación – Sistemas, UTP).

## Descripción
Evidencias que permiten reproducir la revisión: protocolo, ecuaciones y registros de búsqueda, deduplicación, cribado, elegibilidad, reevaluación de estudios no primarios, bola de nieve, confiabilidad (κ), calidad (QA), extracción, scripts y figuras.

## Protocolo
Registro retrospectivo en OSF: enlace pendiente de asignación (`01_protocolo/registro_OSF.txt` contiene los campos listos para registrar).
Desviaciones respecto de la versión 1.0: reevaluación del criterio IN8 (9 estudios no primarios excluidos); bola de nieve añadida y cerrada en la ronda 3 por saturación temática; priorización de fuentes de primer nivel en la ronda 3.

## Búsqueda
Por indicación del curso, no se registran fechas de ejecución de las búsquedas.

| Base | Registros brutos | Tras filtros |
| --- | --- | --- |
| Scopus | 1034 | 143 |
| Web of Science | 591 | 111 |
| **Total** | **1625** | **254** |

Ecuaciones exactas y filtros paso a paso: `02_busqueda/ecuaciones_por_base.md` y `02_busqueda/bitacora_filtros.xlsx`.
Registros por base: `02_busqueda/exportaciones/scopus_registros.csv` (143) y `wos_registros.csv` (111). Las descargas recibidas se conservan sin editar en `exportaciones/descargas_recibidas/` y su cotejo está en `02_busqueda/validacion_exportaciones.xlsx`.

## Flujo de selección (PRISMA 2020)
Identificados: 1625 → excluidos por filtros nativos: 1371 → duplicados: 62 → cribados: 192 → excluidos en cribado: 109 → evaluados a texto completo: 83 → excluidos: 2 → elegibles: 81 → excluidos por reevaluación de IN8: 9 → **incluidos desde bases: 72**.
Bola de nieve (OpenAlex): ronda 1, 3266 registros únicos, 18 incluidos; ronda 2, 1476, 7 incluidos; ronda 3, 486, 11 incluidos → **36 incluidos**.
**Total incluido: 108 estudios.**

## Contenido por carpeta
| Carpeta | Contenido |
| --- | --- |
| 01_protocolo | Protocolo v2 (PDF, DOCX y MD) y campos para el registro en OSF |
| 02_busqueda | Ecuaciones por base, bitácora de filtros, conjunto de validación, registros de Scopus y WoS y validación de las descargas |
| 03_seleccion | Deduplicación, cribado título/resumen y elegibilidad (con código de exclusión y evaluador), reevaluación IN8, bola de nieve con decisión de R1 y R2 (388 candidatos) y κ (muestras del 20 % y cálculo) |
| 04_calidad | Matriz QA1–QA5 por estudio con fórmulas y estadísticas; señales usadas en la propuesta preliminar |
| 05_extraccion | Matriz de extracción (DOI como identificador), mapeo estudio–pregunta, matriz de vacíos, conteos bibliométricos y referencias verificadas (RIS, BibTeX, DOI) |
| 06_scripts | `conteos_bibliometricos.py`, `figuras.py`, `propuesta_qa.py` |
| 07_figuras | Fig. 1 PRISMA (SVG y PNG), Fig. 2 y Fig. 3 (PNG 300 ppp), **en blanco y negro** |
| 08_prisma | Lista de verificación PRISMA 2020 (PDF y XLSX) |
| 09_ia | Declaración de uso de IA con las instrucciones utilizadas |

## Figuras
Todas las figuras están en **blanco y negro, con tonalidades de gris y tramas**; no contienen colores.

## Confiabilidad
- Cribado: κ = 1,00 sobre 38 registros (20 % de 192); acuerdo observado 1,00.
- Extracción: κ = 0,83 sobre 22 estudios (20 % de 108), variable PI3 (Sí/No); acuerdo observado 0,955.
- Bola de nieve: los 388 candidatos fueron evaluados de forma independiente por R1 y R2 (acuerdo 100 %; resumen al pie de `03_seleccion/bola_de_nieve.xlsx`).

Muestras: `03_seleccion/kappa/muestra_20pct.xlsx`. Matrices de acuerdo y fórmulas: `03_seleccion/kappa/calculo_kappa.xlsx`.

## Calidad
Media QA = 4,13 (DE 0,77): alta 78, media 26, baja 4. La calidad pondera la certeza (GRADE-CERQual) y no se usó para excluir.

## Cómo reproducir
1. Ejecutar las ecuaciones de `02_busqueda/ecuaciones_por_base.md` con los filtros indicados y comparar con `bitacora_filtros.xlsx`.
2. Aplicar los criterios IN1–IN8 / EX1–EX8 y contrastar con `03_seleccion/`.
3. Bola de nieve: consultar `referenced_works` y `filter=cites:` en OpenAlex, aplicar los mismos filtros y contrastar con `bola_de_nieve.xlsx`.
4. Desde la raíz: `python 06_scripts/conteos_bibliometricos.py` y `python 06_scripts/figuras.py`.

## Herramientas y versiones
Python 3.13 (pandas, matplotlib, openpyxl, Pillow), Microsoft Excel 365, Zotero 7, API de OpenAlex y Crossref.

## Uso de inteligencia artificial
Ver `09_ia/declaracion_uso_IA.md`.

## Licencia
CC BY 4.0 (`LICENSE`). No se incluye el texto completo de artículos con derechos de autor: solo metadatos, DOI y fichas propias.

## Cómo citar
V. L. Cuellar Reyes y H. G. Rojas Cuba, "Datos y evidencias de la revisión sistemática sobre IA y AIOps en la gestión de incidentes de TI," Zenodo, 2026. doi: 10.5281/zenodo.XXXXXXX *(reemplazar al archivar)*.

## Contacto
U21101507@utp.edu.pe · U24202262@utp.edu.pe

## Historial de versiones
- v2.1: decisiones de R1 y R2 en la bola de nieve completadas; repositorio ordenado según la guía (Parte 2); registros de Scopus y WoS validados; figuras en blanco y negro; sin fechas de búsqueda; matriz de extracción sin "página de origen"; QA en matriz propia.
- v2.0: corrección de observaciones del ATI3; corpus de 108 estudios; bola de nieve en 3 rondas.
- v1.0: entregable ATI3 (81 estudios).
