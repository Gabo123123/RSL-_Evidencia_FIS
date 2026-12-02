# Ecuaciones de búsqueda por base

> Ecuaciones construidas con los bloques P, I y O del protocolo (Tabla II del artículo). Por indicación del curso, no se registran fechas de ejecución de las búsquedas.

## Scopus
```
TITLE-ABS-KEY ( ( "IT incident management" OR "incident management" OR "IT service management" OR ITSM OR "IT operations" OR "IT operations management" OR "IT operations and maintenance" OR "service desk" OR "help desk" OR "IT support" OR "IT incident handling" OR "incident handling" OR "failure management" OR "fault management" ) AND ( "artificial intelligence" OR "machine learning" OR AIOps OR "artificial intelligence for IT operations" OR "AI for IT operations" OR "deep learning" OR "natural language processing" OR "large language model" OR "large language models" OR LLM OR LLMs OR "generative AI" OR "neural network" OR "neural networks" OR "predictive analytics" OR "intelligent automation" OR "automated machine learning" ) AND ( automation OR "incident automation" OR "automated incident management" OR "incident detection" OR "failure detection" OR "anomaly detection" OR "incident prediction" OR "failure prediction" OR "incident resolution" OR "incident resolution time" OR "resolution time" OR "time to resolution" OR "mean time to resolution" OR "mean time to repair" OR MTTR OR "ticket classification" OR "incident classification" OR "classification accuracy" OR "classification performance" OR "ticket routing" OR "incident routing" OR "incident prioritization" OR "incident triage" OR "root cause analysis" OR "root cause identification" OR "automated remediation" OR "incident remediation" OR "self healing" OR "self-healing" OR "alert correlation" OR "event correlation" OR "alert reduction" OR "alert noise reduction" OR "SLA compliance" OR "service level agreement compliance" OR "operational efficiency" OR "workload reduction" OR "response time" OR "service restoration" OR "recovery time" OR "downtime reduction" ) )
AND PUBYEAR > 2018 AND PUBYEAR < 2027
AND ( LIMIT-TO ( SUBJAREA , "COMP" ) )
AND ( LIMIT-TO ( DOCTYPE , "ar" ) )
AND ( LIMIT-TO ( LANGUAGE , "English" ) OR LIMIT-TO ( LANGUAGE , "Spanish" ) )
AND ( LIMIT-TO ( OA , "all" ) )
```

| Paso | Filtro | Registros |
|---|---|---|
| 0 | Sin filtros | 1034 |
| 1 | Periodo | 904 |
| 2 | Computer Science | 727 |
| 3 | Article | 232 |
| 4 | Inglés / español | 230 |
| 5 | Acceso abierto | 143 |

## Web of Science (Core Collection)
```
TS=( ( "IT incident management" OR "incident management" OR "IT service management" OR ITSM OR "IT operations" OR "IT operations management" OR "IT operations and maintenance" OR "service desk" OR "help desk" OR "IT support" OR "IT incident handling" OR "incident handling" OR "failure management" OR "fault management" ) AND ( "artificial intelligence" OR "machine learning" OR AIOps OR "artificial intelligence for IT operations" OR "AI for IT operations" OR "deep learning" OR "natural language processing" OR "large language model" OR "large language models" OR LLM OR LLMs OR "generative AI" OR "neural network" OR "neural networks" OR "predictive analytics" OR "intelligent automation" OR "automated machine learning" ) AND ( automation OR "incident automation" OR "automated incident management" OR "incident detection" OR "failure detection" OR "anomaly detection" OR "incident prediction" OR "failure prediction" OR "incident resolution" OR "incident resolution time" OR "resolution time" OR "time to resolution" OR "mean time to resolution" OR "mean time to repair" OR MTTR OR "ticket classification" OR "incident classification" OR "classification accuracy" OR "classification performance" OR "ticket routing" OR "incident routing" OR "incident prioritization" OR "incident triage" OR "root cause analysis" OR "root cause identification" OR "automated remediation" OR "incident remediation" OR "self healing" OR "self-healing" OR "alert correlation" OR "event correlation" OR "alert reduction" OR "alert noise reduction" OR "SLA compliance" OR "service level agreement compliance" OR "operational efficiency" OR "workload reduction" OR "response time" OR "service restoration" OR "recovery time" OR "downtime reduction" ) )
Refinado: Publication Years 2019–2026; Web of Science Categories: Computer Science (todas);
Document Types: Article; Languages: English, Spanish; Open Access: All Open Access
```

| Paso | Filtro | Registros |
|---|---|---|
| 0 | Sin filtros | 591 |
| 1 | Periodo | 564 |
| 2 | Computer Science | 225 |
| 3 | Article | 200 |
| 4 | Inglés / español | 200 |
| 5 | Acceso abierto | 111 |

Nota: el periodo de inclusión es 2019–2026 (IN1); en Scopus se expresa como `PUBYEAR > 2018 AND PUBYEAR < 2027`.

## Bola de nieve (OpenAlex)
- Hacia atrás: `https://api.openalex.org/works?filter=openalex:<IDs>&select=id,referenced_works`
- Hacia adelante: `https://api.openalex.org/works?filter=cites:<ID>`
- Filtros equivalentes: publication_year 2019–2026; type = article; language en/es; primary_topic.field = Computer Science; open_access.is_oa = true; DOI no vacío.
- Filtro de títulos (expresión regular): incident | aiops | root cause | alert | alarm | ticket | help desk | service desk | it service | itsm | log anomaly | log-based | logs | microservice | fault localization | failure prediction | failure diagnosis | anomaly detection | self-healing | remediation | it operations | cloud service/system/platform | kpi; se excluyen títulos con survey | review | tutorial | overview | perspective | vision.
- Rondas: R1 sobre 72 estudios; R2 sobre 18; R3 sobre 7.

## Descargas de cada base
Los registros recuperados tras los filtros están en `exportaciones/` y su cotejo con las descargas recibidas en `validacion_exportaciones.xlsx`.
