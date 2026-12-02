---
title: "Protocolo de revisión sistemática: IA y AIOps en la automatización de la gestión de incidentes de servicios de TI (2019-2026)"
author: "Verenisse Lucy Cuellar Reyes; Hugo Gabriel Rojas Cuba – Universidad Tecnológica del Perú"
date: "Versión 2.0"
---

# 1. Antecedentes y justificación
La gestión de incidentes depende de tareas manuales que generan retrasos y fatiga por alertas. AIOps propone automatizar la detección, el diagnóstico y la remediación, pero la evidencia está dispersa entre la analítica de telemetría y la automatización del ticket. Esta revisión sintetiza esa evidencia.

# 2. Pregunta y PICOC
**Pregunta maestra.** ¿En las organizaciones y equipos de operaciones de TI que gestionan incidentes, cómo influye la implementación de IA, aprendizaje automático y AIOps, en comparación con la gestión manual o basada en reglas, sobre la automatización, el MTTR, la precisión de la clasificación y el cumplimiento de los SLA?

- PI1: técnicas, modelos y fuentes de datos.
- PI2: resultados reportados (automatización, MTTR, precisión, SLA, eficiencia).
- PI3: diferencias frente a métodos tradicionales o manuales.
- PI4: organizaciones, servicios y entornos; limitaciones y desafíos.

| Componente | Definición |
|---|---|
| P | Gestión de incidentes en organizaciones, equipos, sistemas y servicios de TI |
| I | IA, aprendizaje automático y AIOps aplicados a la gestión de incidentes |
| C | Gestión manual, reglas y umbrales estáticos, ITSM sin IA |
| O | Automatización, MTTR, precisión de clasificación, SLA, eficiencia, capacidad de respuesta |
| C | Operaciones de TI (cloud, sistemas distribuidos, microservicios, redes, mesas de ayuda, ITSM), 2019-2026 |

# 3. Fuentes y estrategia de búsqueda
Scopus (TITLE-ABS-KEY) y Web of Science Core Collection (TS) con la combinación (P) AND (I) AND (O). Las cadenas completas y la bitácora de filtros están en `02_busqueda/`.

# 4. Criterios de selección
IN1 2019-2026; IN2 artículo; IN3 Scopus o WoS; IN4 Computer Science; IN5 inglés o español; IN6 IA/ML/AIOps aplicados a incidentes u operaciones de TI; IN7 acceso abierto; IN8 estudio primario que responde al menos una PI. Los criterios de exclusión EX1-EX8 son su negación; EX8 incluye revisiones, encuestas, tutoriales y artículos invitados de síntesis.

# 5. Proceso de selección
Deduplicación entre bases; cribado por título y resumen; lectura del texto completo. Dos revisores trabajan de forma independiente sobre una muestra aleatoria del 20 % para estimar el κ de Cohen (cribado y extracción); las discrepancias se resuelven por consenso.

# 6. Bola de nieve
Hacia atrás y hacia adelante en OpenAlex, con los mismos criterios, en rondas sucesivas sobre los nuevos incluidos. Regla de parada: saturación temática (una ronda cuyos incluidos no añaden categorías nuevas de técnica, datos, dominio ni tarea).

# 7. Evaluación de calidad
QA1 objetivos; QA2 reproducibilidad; QA3 dataset o testbed; QA4 métricas cuantitativas comparables; QA5 limitaciones y amenazas. Escala 1 / 0,5 / 0 (máximo 5). Alta 4,0-5,0; media 3,0-3,5; baja < 3,0. La calidad pondera la certeza (GRADE-CERQual) y no se usa para excluir.

# 8. Extracción
Matriz identificada por DOI: técnica, fuente de datos, dominio, tarea del ciclo del incidente, entorno de evaluación, comparación con métodos tradicionales, explicabilidad, limitaciones y resultado principal. La puntuación de calidad se registra en una matriz aparte (04_calidad).

# 9. Síntesis
Síntesis narrativa sin metaanálisis (SWiM) por PI, taxonomía de tres niveles, matriz de vacíos y valoración de la certeza con GRADE-CERQual.

# 10. Desviaciones respecto de la versión 1.0
1. Reevaluación de IN8 tras la evaluación del ATI3: 9 estudios no primarios excluidos.
2. Bola de nieve añadida (3 rondas) y cerrada por saturación temática.
3. En la ronda 3 se priorizaron fuentes de primer nivel (Transactions de IEEE/ACM y revistas Q1).

# 11. Figuras
Todas las figuras se presentan en blanco y negro, con tonalidades de gris y tramas, sin colores.

# 12. Disponibilidad
https://github.com/Gabo123123/RSL-_Evidencia_FIS (archivo en Zenodo con DOI: pendiente de asignación). Licencia CC BY 4.0.
