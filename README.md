# MongoDB Workshop con Python

Workshop progresivo de MongoDB usando PyMongo. Cubre desde los fundamentos (conexiones, CRUD) hasta temas avanzados (transacciones, aggregation pipelines, patrones async).

Todos los notebooks trabajan con el dataset de ejemplo **sample_mflix** de MongoDB Atlas.

## Requisitos

- Python >= 3.13
- Una instancia de MongoDB (local o Atlas) con el dataset `sample_mflix` cargado
- [uv](https://docs.astral.sh/uv/) como gestor de paquetes

## Configuracion

1. Clonar el repositorio e instalar dependencias:

```bash
uv sync
```

2. Crear un archivo `.env` en la raiz del proyecto con la URI de conexion:

```
MONGODB_URI="mongodb+srv://usuario:password@cluster.mongodb.net/"
VOYAGE_API_KEY="tu-api-key"  # Opcional, solo para notebooks 11 y 15
```

3. Abrir los notebooks con Jupyter o VS Code.

## Notebooks

| # | Notebook | Tema |
|---|---|---|
| 01 | [Intro](01-Intro.ipynb) | Conexion, estructura de documentos, CRUD basico, indices |
| 02 | [CRUD Avanzado](02-CRUD-Avanzado.ipynb) | `find_one_and_*`, upsert, operadores de arrays, `bulk_write` |
| 03 | [Consultas Avanzadas](03-Consultas-Avanzadas.ipynb) | Dot notation, `$elemMatch`, `$regex`, `$expr`, cursores, collation |
| 04 | [Indices](04-Indices.ipynb) | Tipos de indices, `explain()`, covered queries, estrategia ESR |
| 05 | [Schema Design](05-Schema-Design.ipynb) | Embedding vs referencing, `$jsonSchema`, validacion, anti-patrones |
| 06 | [Transacciones](06-Transacciones.ipynb) | Multi-document transactions, read/write concern, change streams |
| 07 | [Texto y Geoespacial](07-Texto-y-Geoespacial.ipynb) | Text indexes, `$text`, indices `2dsphere`/`2d`, operadores `$near`/`$geoWithin` |
| 08 | [Python Patterns](08-Python-Patterns.ipynb) | Connection pooling, ObjectId, serializacion JSON, GridFS, Motor (async), monitoring |
| 09 | [Aggregates](09-Aggregates.ipynb) | Aggregation pipeline: `$match`, `$group`, `$lookup`, `$unwind`, `$facet` |
| 10 | [Automated Embedding](10-Automated-Embedding.ipynb) | Vector search con embeddings automáticos (Voyage AI), `$vectorSearch`, pre-filtros, similitud item-to-item |
| 11 | [Contextualized Embeddings](11-Contextualized-Embeddings.ipynb) | `voyage-context-4`, chunking contextualizado, integración SDK + MongoDB vector search |
| 12 | [Atlas Search y Búsqueda Híbrida](12-Atlas-Search-y-Hibrida.ipynb) | `$search` (text, fuzzy, phrase, compound), highlight, autocomplete, facetas `$searchMeta`, boosts de score, `$rankFusion` (RRF) y `$scoreFusion` con `$vectorSearch` |
| 13 | [Novedades de MongoDB 9.0](13-Novedades-MongoDB-9.ipynb) | `validationLevel: "constraint"`, JS en WASM, `querySettings`/`maxTimeMS` por shape, `$queryStats`, Cost-Based Ranker, `$hash`/`$$IDX`/EJSON, time series, QE (requiere 9.0+) |
| 14 | [Funciones de Ventana y Análisis Temporal](14-Window-Functions-y-Analisis-Temporal.ipynb) | `$setWindowFields`, rankings, medias móviles, `$shift`, `$dateTrunc`/`$densify`/`$fill`, `$derivative`/`$integral`, `$expMovingAvg`, percentiles (requiere 7.0+) |
| 15 | [MongoDB y Voyage AI SDK](15-MongoDB-VoyageAI.ipynb) | `vo.embed()` con la serie `voyage-4`, espacio compartido, contexto medido vs embeddings aislados, vectores `BinData` float32/int8/int1 y `quantization`, búsqueda en dos etapas con `vo.rerank()` y `$rerank` |
| 16 | [Búsquedas Avanzadas](16-Busquedas-Avanzadas.ipynb) | Analizadores personalizados (`icuFolding`, `keyword`), `multi`, sinónimos, `equals`/`in`/`range`/`wildcard`/`regex`, `queryString`, `moreLikeThis`, `near`, `sort`, paginación con `searchAfter`/`searchBefore`, `count`, `returnStoredSource`, `scoreDetails` y `explain` |
| 18 | [Evolución del esquema](18-Evolucion-del-Esquema.ipynb) | Auditoría de tipos con `$objectToArray`/`$type`, *type bracketing* y orden BSON, patrón *Schema Versioning*, pipelines de actualización idempotentes, pruebas con `$documents`, validador de transición, migración por lotes con punto de control, `$jsonSchema` como filtro y `validationLevel: "constraint"` (requiere 6.0+; `constraint`, 9.0+) |

## Dependencias

| Paquete | Uso |
|---|---|
| `pymongo` | Driver oficial de MongoDB para Python |
| `motor` | Driver asincrono (wrapper async de PyMongo) |
| `python-dotenv` | Cargar variables de entorno desde `.env` |
| `ipykernel` | Kernel de Jupyter para ejecutar notebooks |
| `voyageai` | SDK de Voyage AI: embeddings, embeddings contextualizados y reranking (notebooks 11 y 15) |

## Estructura

```
mongodb-workshop/
├── 01-Intro.ipynb
├── 02-CRUD-Avanzado.ipynb
├── 03-Consultas-Avanzadas.ipynb
├── 04-Indices.ipynb
├── 05-Schema-Design.ipynb
├── 06-Transacciones.ipynb
├── 07-Texto-y-Geoespacial.ipynb
├── 08-Python-Patterns.ipynb
├── 09-Aggregates.ipynb
├── 10-Automated-Embedding.ipynb
├── 11-Contextualized-Embeddings.ipynb
├── 12-Atlas-Search-y-Hibrida.ipynb
├── 13-Novedades-MongoDB-9.ipynb
├── 14-Window-Functions-y-Analisis-Temporal.ipynb
├── 15-MongoDB-VoyageAI.ipynb
├── 16-Busquedas-Avanzadas.ipynb
├── 18-Evolucion-del-Esquema.ipynb
├── pyproject.toml
├── .env                  # (crear manualmente, no versionado)
└── README.md
```
