# MongoDB Workshop con Python

Workshop progresivo de MongoDB usando PyMongo. Cubre desde los fundamentos (conexiones, CRUD) hasta temas avanzados (transacciones, aggregation pipelines, patrones async, seguridad, rendimiento y evaluación de búsqueda).

Los notebooks 01 a 18 y el 26 trabajan con el dataset de ejemplo **sample_mflix** de MongoDB Atlas. Los notebooks 19 a 25 usan además las otras bases de ejemplo de Atlas: `sample_restaurants`, `sample_supplies`, `sample_analytics`, `sample_guides`, `sample_weatherdata` y `sample_geospatial`. Cada uno copia lo que necesita a una base temporal y la elimina al final, sin modificar las bases `sample_*`.

## Requisitos

- Python >= 3.13
- Una instancia de MongoDB (local o Atlas) con los [datos de ejemplo de Atlas](https://www.mongodb.com/docs/atlas/sample-data/) cargados: `sample_mflix` para los notebooks 01 a 18 y 26, y las demás bases mencionadas arriba para los notebooks 19 a 25
- [uv](https://docs.astral.sh/uv/) como gestor de paquetes
- Para algunos notebooks, además:
  - Atlas, por Atlas Search o Vector Search: 10, 11, 12, 15, 16 y 25
  - Replica set o Atlas: transacciones y change streams (06, 19, 20, 21, 22)
  - Atlas con un clúster dedicado M10 o superior: profiler y `$queryStats` (13, 23)
  - [Atlas CLI](https://www.mongodb.com/docs/atlas/cli/current/) con la sesión iniciada (`atlas auth login`): Performance Advisor y métricas (23), usuarios y roles temporales con permisos de *Project Owner* (24)
  - Biblioteca [`crypt_shared`](https://www.mongodb.com/docs/manual/core/queryable-encryption/reference/shared-library/) 8.0 o posterior: Queryable Encryption (24)

## Configuracion

1. Clonar el repositorio e instalar dependencias:

```bash
uv sync
```

2. Crear el archivo `.env` en la raiz del proyecto a partir de la plantilla (`cp .env.example .env`) y completar la URI de conexion:

```
MONGODB_URI="mongodb+srv://usuario:password@cluster.mongodb.net/"
VOYAGE_API_KEY="tu-api-key"  # Opcional, solo para notebooks 11, 15 y 25
CRYPT_SHARED_LIB_PATH=""     # Opcional, notebook 24; por omisión se busca en .crypt_shared/
```

3. Para el notebook 24, descargar `crypt_shared` del [Download Center](https://www.mongodb.com/try/download/enterprise-advanced) (paquete *crypt_shared* para tu sistema) y descomprimirlo en `.crypt_shared/`, o indicar la ruta de `mongo_crypt_v1.so` (`.dylib` en macOS, `.dll` en Windows) en `CRYPT_SHARED_LIB_PATH`.

4. Abrir los notebooks con Jupyter o VS Code.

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
| 17 | [Memoria para Agentes](17-Memoria-para-Agentes.ipynb) | Memoria de conversación con un documento por turno, ventana de contexto reciente, elecciones previas con `distinct`, reintentos idempotentes con índice único y `$setOnInsert`, aislamiento por usuario y sesión, caducidad con índice TTL, `explain` y borrado selectivo (no requiere claves de IA) |
| 18 | [Evolución del esquema](18-Evolucion-del-Esquema.ipynb) | Auditoría de tipos con `$objectToArray`/`$type`, *type bracketing* y orden BSON, patrón *Schema Versioning*, pipelines de actualización idempotentes, pruebas con `$documents`, validador de transición, migración por lotes con punto de control, `$jsonSchema` como filtro y `validationLevel: "constraint"` (requiere 6.0+; `constraint`, 9.0+) |
| 19 | [PyMongo asíncrono y FastAPI](19-PyMongo-Asincrono-y-FastAPI.ipynb) | Migración de Motor a `AsyncMongoClient`, consultas en serie frente a `asyncio.gather`, API con FastAPI (un cliente en `lifespan`, filtros por cocina y distrito, paginación por `_id`), `$geoWithin` con los barrios de `sample_restaurants`, transacciones y change streams asíncronos, `pymongo.timeout()` y tamaño del pool (requiere replica set o Atlas) |
| 20 | [Change Streams y eventos](20-Change-Streams-y-Eventos.ipynb) | `watch()` con filtros, *resume tokens* y punto de control, imágenes previas y posteriores (`changeStreamPreAndPostImages`), consumidor idempotente, patrón *Outbox* con transacciones y vista materializada por tienda y día con `$merge`, sobre `sample_supplies` (requiere 6.0+ y replica set) |
| 21 | [Patrones de diseño de esquema](21-Patrones-de-Diseno-de-Esquema.ipynb) | *Bucket*, conversión de importes de texto a `Decimal128`, *Computed*, *Attribute*, *Extended Reference*, *Subset* y *Outlier* sobre `sample_analytics`, con mediciones antes y después con `explain()` y `$bsonSize` (requiere 4.4+) |
| 22 | [Árboles y jerarquías](22-Arboles-y-Jerarquias.ipynb) | Referencia al padre, lista de ancestros y ruta materializada con `sample_guides` y lunas generadas, `$graphLookup`, `$unionWith`, índices de cada modelo, costo de mover un subárbol y vistas en `$graphLookup` (requiere 4.4+) |
| 23 | [Diagnóstico de rendimiento](23-Diagnostico-de-Rendimiento.ipynb) | Profiler o registro de consultas lentas con filtro por base, `explain()` y ESR, índice parcial para valores ausentes, `$geoWithin` con y sin `2dsphere`, `$currentOp` y `killOp`, `$indexStats` e índices ocultos, `$queryStats`, Performance Advisor y métricas con el Atlas CLI, sobre `sample_weatherdata` y `sample_geospatial` (requiere Atlas M10+ y 8.0+) |
| 24 | [Seguridad y control de acceso](24-Seguridad-y-Control-de-Acceso.ipynb) | Roles y usuarios temporales de mínimo privilegio con el Atlas CLI, vistas sin datos personales, `$redact` con `$$USER_ROLES`, inyección de operadores y validación de entradas, *Queryable Encryption* con igualdad sobre `email` y rango sobre `birthdate` (requiere Atlas 8.0+ y `crypt_shared`) |
| 25 | [Evaluación de búsqueda y RAG](25-Evaluacion-de-Busqueda-y-RAG.ipynb) | Juicios de relevancia, recall@k, MRR y nDCG; `$search`, `$vectorSearch`, `$rankFusion` y *reranking* sobre películas; `fuzzy` y `autocomplete` con nombres de restaurantes mal escritos; efecto del *chunking*, latencia y tokens; contexto de RAG con citas verificables (requiere Atlas 8.0+, los índices de los notebooks 10 y 12 y `VOYAGE_API_KEY`) |
| 26 | [Grafos y consultas recursivas](26-Grafos-y-Consultas-Recursivas.ipynb) | Grafo de películas unidas por intérpretes compartidos, `$graphLookup` con `depthField`, `maxDepth` y `restrictSearchWithMatch`, reconstrucción de rutas mínimas, verificación con búsqueda en anchura y `explain` (requiere 6.0+) |

## Dependencias

| Paquete | Uso |
|---|---|
| `pymongo` | Driver oficial de MongoDB para Python, síncrono y asíncrono (`AsyncMongoClient`); el extra `encryption` instala `pymongocrypt` para Queryable Encryption (notebook 24) |
| `motor` | Driver asíncrono anterior, obsoleto desde mayo de 2025; lo usa el notebook 08 y el 19 muestra la migración a `AsyncMongoClient` |
| `fastapi` | API web asíncrona del notebook 19 |
| `httpx` | Cliente HTTP para probar la API del notebook 19 dentro del proceso (`ASGITransport`) |
| `python-dotenv` | Cargar variables de entorno desde `.env` |
| `ipykernel` | Kernel de Jupyter para ejecutar notebooks |
| `nbconvert` | Ejecutar y convertir notebooks desde la terminal |
| `voyageai` | SDK de Voyage AI: embeddings, embeddings contextualizados y reranking (notebooks 11, 15 y 25) |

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
├── 17-Memoria-para-Agentes.ipynb
├── 18-Evolucion-del-Esquema.ipynb
├── 19-PyMongo-Asincrono-y-FastAPI.ipynb
├── 20-Change-Streams-y-Eventos.ipynb
├── 21-Patrones-de-Diseno-de-Esquema.ipynb
├── 22-Arboles-y-Jerarquias.ipynb
├── 23-Diagnostico-de-Rendimiento.ipynb
├── 24-Seguridad-y-Control-de-Acceso.ipynb
├── 25-Evaluacion-de-Busqueda-y-RAG.ipynb
├── 26-Grafos-y-Consultas-Recursivas.ipynb
├── tools/
│   └── conexion.py       # conectar() y conectar_async() con diagnóstico de conexión
├── src/mongodb_workshop/ # paquete del proyecto
├── pyproject.toml
├── uv.lock               # versiones fijadas de las dependencias
├── AGENTS.md             # instrucciones para asistentes de código
├── LICENSE               # licencia MIT
├── .env.example          # plantilla de .env
├── .env                  # (crear desde .env.example, no versionado)
├── .crypt_shared/        # (opcional, notebook 24, no versionado)
└── README.md
```
