# MongoDB Workshop con Python

Workshop progresivo de MongoDB usando PyMongo. Cubre desde los fundamentos (conexiones, CRUD) hasta temas avanzados (transacciones, aggregation pipelines, patrones async, seguridad, rendimiento y evaluación de búsqueda) y funciones de Atlas como Triggers, Stream Processing, Online Archive y Cloud Backup. Los notebooks 36 a 50 profundizan en el trabajo diario con los datos y en patrones de aplicación: expresiones de agregación, fechas y zonas horarias, rendimiento de pipelines, calidad de datos, carga masiva, índices comodín y colecciones agrupadas, concurrencia, colas de trabajo, versionado de documentos, *event sourcing*, aplicaciones multiinquilino, modelos con Pydantic, análisis con PyMongoArrow y pandas, cifrado en el cliente y caché semántica. Los notebooks 51 a 55 miden tres técnicas de Voyage AI para búsqueda y RAG: *embeddings* de chunks contextualizados, *embeddings* multimodales de imágenes y de páginas de informe, y *rerankers*. Los notebooks 56 a 60 cubren lo que rodea a una aplicación en producción: la migración desde una base SQL, las pruebas automatizadas con pytest, la autenticación sin contraseña con AWS IAM, las lecturas en secundarios con consistencia causal y la búsqueda sobre el código del propio taller con `voyage-code-4`.

Los notebooks 01 a 18, 26, 29, 35, 36, 38, 43, 47, 50 a 53, 55 y 56 trabajan con el dataset de ejemplo **sample_mflix** de MongoDB Atlas. Los notebooks 19 a 25, 27, 28, 30 a 34, 37, 39, 41, 42, 44 a 46, 48, 49 y 54 usan las otras bases de ejemplo de Atlas (el 25 y el 54, además de `sample_mflix`): `sample_restaurants`, `sample_supplies`, `sample_analytics`, `sample_guides`, `sample_weatherdata` y `sample_geospatial`. El 40 genera sus propias lecturas y lee además `sample_mflix.comments`; el 57, el 58 y el 59 generan sus propios datos, y el 60 indexa las celdas de código de los notebooks 01 a 55. Los notebooks 19 a 25, 27 a 35 y 37 a 60 trabajan en una base temporal, a la que copian lo que necesitan, y la eliminan al final, sin modificar las bases `sample_*`; el 46 crea además una base temporal por inquilino, y el 57, una por prueba, que también elimina. Los notebooks 26 y 36 son de solo lectura y no crean ninguna base. Los notebooks 32 y 34 usan una base de nombre fijo (`workshop_triggers` y `workshop_archivo`), porque su configuración en Atlas apunta a una base concreta, y también la eliminan al final, junto con los recursos de Atlas que crean.

## Requisitos

- Python >= 3.13
- Una instancia de MongoDB (local o Atlas) con los [datos de ejemplo de Atlas](https://www.mongodb.com/docs/atlas/sample-data/) cargados: `sample_mflix` para los notebooks 01 a 18, 25, 26, 29, 35, 36, 38, 40, 43, 47, 50 a 55 y 56, y las demás bases mencionadas arriba para los notebooks 19 a 25, 27, 28, 30 a 34, 37, 39, 41, 42, 44 a 46, 48, 49 y 54
- [uv](https://docs.astral.sh/uv/) como gestor de paquetes
- Para algunos notebooks, además:
  - Atlas, por Atlas Search o Vector Search: 10, 11, 12, 15, 16, 25, 28, 29, 50 a 55 y 60
  - Replica set o Atlas: transacciones y change streams (06, 19, 20, 21, 22, 27, 39, 42, 43, 44, 45, 52 y 57), *write concern* `majority` (40), lecturas en un secundario (59) y, si no usas Atlas, `analyzeShardKey` (30)
  - SQLite 3.44 o posterior en el módulo `sqlite3` de Python, por `ORDER BY` dentro de `json_group_array()` (56)
  - Una instancia EC2 con un perfil de instancia (un rol IAM asociado) y el servicio de metadatos activado, para la autenticación con AWS IAM (58)
  - MongoDB 8.0 o posterior para `MongoClient.bulk_write` (40) y `update_one` con `sort` (42); con versiones anteriores, esas secciones se omiten
  - Una clave de [Voyage AI](https://www.voyageai.com/) en `VOYAGE_API_KEY`: notebooks 11, 15, 25, 50 a 55 y 60, y la sección opcional del 29
  - Salida a internet para descargar los pósters de `sample_mflix` desde `m.media-amazon.com` (53)
  - Atlas con un clúster dedicado M10 o superior: profiler y `$queryStats` (13, 23), `analyzeShardKey` (30), prueba de failover (31), Online Archive (34) y Cloud Backup (35)
  - [Atlas CLI](https://www.mongodb.com/docs/atlas/cli/current/) con la sesión iniciada (`atlas auth login`): Performance Advisor y métricas (23), usuarios y roles temporales con permisos de *Project Owner* (24), *Shard Key Analyzer* de Atlas (30, opcional), failover (31), Triggers (32), Stream Processing (33), Online Archive y Data Federation (34), Cloud Backup (35) y usuarios temporales de tipo rol IAM y X.509 (58). Los notebooks 32 a 35 y 58 necesitan el rol *Project Owner*; el 31, *Project Owner* o *Project Cluster Manager*
  - Un clúster *Atlas Core* (no *Atlas Infinite*, con almacenamiento desagregado) para la prueba de failover (31), Online Archive (34) y la restauración por colección (35); en un clúster *Atlas Infinite* esos notebooks detectan la limitación y la explican
  - Biblioteca [`crypt_shared`](https://www.mongodb.com/docs/manual/core/queryable-encryption/reference/shared-library/) 8.0 o posterior: Queryable Encryption (24) y cifrado automático de CSFLE (49, opcional; el cifrado explícito del 49 funciona sin ella)
  - [MongoDB Database Tools](https://www.mongodb.com/docs/database-tools/installation/) (`mongodump` y `mongorestore`): respaldo lógico (35)
- Costos: los notebooks 33 a 35 generan cargos en Atlas (procesadores de Stream Processing por hora, almacenamiento del archivo y consultas federadas, Cloud Backup y respaldo continuo), y los Triggers del 32 se facturan por uso, con una cuota diaria gratuita. Cada notebook explica el costo antes de crear nada y borra o detiene sus recursos en la limpieza. Los notebooks que usan Voyage AI consumen tokens de su API; el 50, alrededor de mil; cada uno de los 51 a 55, entre 4 y 21 centavos de dólar a precio de lista, y el 60, unos 8 centavos, dentro de la cuota gratuita de cada cuenta. El 59 genera, en tramos de 10 a 25 segundos, una carga de unas 50 000 inserciones por segundo en una base temporal para atrasar al secundario: no lo ejecutes contra un clúster de producción

## Configuracion

1. Clonar el repositorio e instalar dependencias (`uv sync` instala también el grupo de desarrollo, con `pytest`, `mongomock` y `pyyaml`, que usa el notebook 57):

```bash
uv sync
```

2. Crear el archivo `.env` en la raiz del proyecto a partir de la plantilla (`cp .env.example .env`) y completar la URI de conexion:

```
MONGODB_URI="mongodb+srv://usuario:password@cluster.mongodb.net/"
VOYAGE_API_KEY="tu-api-key"  # Opcional, para notebooks 11, 15, 25, 50 a 55 y 60 y la sección opcional del 29
CRYPT_SHARED_LIB_PATH=""     # Opcional, notebooks 24 y 49; por omisión se busca en .crypt_shared/
ATLAS_STREAM_URI=""          # Opcional, notebook 33; sin ella se crea un workspace temporal
```

3. Para el notebook 24 y el cifrado automático del 49, descargar `crypt_shared` del [Download Center](https://www.mongodb.com/try/download/enterprise-advanced) (paquete *crypt_shared* para tu sistema) y descomprimirlo en `.crypt_shared/`, o indicar la ruta de `mongo_crypt_v1.so` (`.dylib` en macOS, `.dll` en Windows) en `CRYPT_SHARED_LIB_PATH`.

4. Para el notebook 35, instalar las [MongoDB Database Tools](https://www.mongodb.com/docs/database-tools/installation/). En Amazon Linux o RHEL, con el repositorio de MongoDB configurado: `sudo dnf install mongodb-database-tools`; en macOS: `brew install mongodb-database-tools`.

5. Abrir los notebooks con Jupyter o VS Code.

Los notebooks 31 y 35 piden confirmación antes de provocar un failover o de activar Cloud Backup, porque afectan a todo el clúster o generan costos: hay que escribir el nombre del clúster. En una ejecución sin interfaz (`jupyter nbconvert --execute`), la confirmación se toma de las variables de entorno `TALLER_CONFIRMAR_FAILOVER` y `TALLER_ACTIVAR_BACKUP`, con el nombre del clúster como valor. No las guardes en `.env`, para que la confirmación siga siendo explícita.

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
| 27 | [Series temporales](27-Series-Temporales.ipynb) | Operaciones de `sample_analytics` desanidadas con `$unwind` y cargadas con `$out`, `metaField` por símbolo, por cuenta y sin él, el antipatrón de una fuente distinta por lectura con `sample_weatherdata`, `granularity` frente a `bucketMaxSpanSeconds`, buckets crudos con `rawData`, índice por defecto e índices sobre mediciones en `explain()`, `expireAfterSeconds` y limitaciones (requiere 8.0+) |
| 28 | [Búsqueda geoespacial con Atlas Search](28-Busqueda-Geoespacial-con-Atlas-Search.ipynb) | Limpieza de `address.coord` a GeoJSON, tipo `geo` con `indexShapes`, `geoWithin` con círculo, caja y polígono de barrio, `geoShape` con `contains` e `intersects`, `compound` con texto, `equals` y `near`, facetas por distrito y cocina, naufragios de `sample_geospatial` y comparación con `$geoNear` (requiere Atlas Search) |
| 29 | [Ajuste de Vector Search](29-Ajuste-de-Vector-Search.ipynb) | Vectores de `voyage-4-large` de `embedded_movies`, ENN con `exact: true` verificado en Python, recall@10 y latencia p50/p95 según `numCandidates`, pre-filtros por género y año, índices sin cuantizar, `scalar` y `binary`, `explain` de `$vectorSearch` y consultas en texto libre opcionales con `VOYAGE_API_KEY` (requiere Atlas 8.0+) |
| 30 | [Elegir una shard key](30-Elegir-Shard-Key.ipynb) | Cardinalidad, frecuencia y monotonía, `analyzeShardKey` con `storeLocation`, `saleDate` y `_id`, ventas insertadas en orden de fecha, claves compuestas y *hashed*, muestreo de una carga con `configureQueryAnalyzer`, tabla de decisión y *Shard Key Analyzer* de Atlas (requiere 7.0+ y replica set; en Atlas, M10+) |
| 31 | [Resiliencia y failover](31-Resiliencia-y-Failover.ipynb) | Eventos de topología y *heartbeats*, `retryWrites`, `retryReads` y `majority`, presupuesto con `pymongo.timeout()`, carga continua durante `atlas clusters failover`, `with_transaction()` frente a una transacción manual y comparación de fallos, duplicados y tiempo sin servicio con y sin reintentos (requiere Atlas M10+ *Atlas Core* y Atlas CLI) |
| 32 | [Atlas Triggers](32-Atlas-Triggers.ipynb) | Aplicación de Triggers creada con la Admin API y una clave temporal, trigger de base de datos que recalcula el promedio, `match` y `project`, auditoría con imagen previa, entrega al menos una vez y funciones idempotentes, trigger programado con `$merge`, errores, suspensión, reanudación y registros (requiere Atlas CLI con *Project Owner*) |
| 33 | [Atlas Stream Processing](33-Atlas-Stream-Processing.ipynb) | Workspace temporal y registro de conexiones, procesadores administrados con PyMongo, `$source` sobre un change stream con `saleDate` como tiempo del evento, `$validate` y DLQ, `$tumblingWindow` y `$hoppingWindow` por tienda con `$merge`, detener y reanudar desde el *checkpoint*, estadísticas y comparación con el recálculo por lotes (requiere Atlas CLI; genera costos) |
| 34 | [Online Archive y Data Federation](34-Online-Archive-y-Data-Federation.ipynb) | Regla de archivado por `saleDate` con particiones, archivado asíncrono, instancia federada con el clúster, el archivo y ambos, particiones en `explain`, solo lectura y datos personales, recuperación con `$out` y borrado del archivo (requiere Atlas M10+ *Atlas Core* y Atlas CLI; genera costos) |
| 35 | [Respaldo y recuperación](35-Respaldo-y-Recuperacion.ipynb) | RPO y RTO, `mongodump` y `mongorestore` con `--nsFrom`/`--nsTo`, Cloud Backup y snapshot bajo demanda, borrado accidental, restauración por colección desde el snapshot y a un punto en el tiempo, verificación con conteos, índices y sumas de control (requiere Atlas M10+ *Atlas Core*, Database Tools y Atlas CLI; genera costos) |
| 36 | [Expresiones de agregación](36-Expresiones-de-Agregacion.ipynb) | Tipos reales con `$type` y `$bsonSize`, `$convert` con `onError` frente a `$toInt`, `$regexFind` sobre los años de las series y el texto de los premios, auditoría de `awards.wins` (2392 películas mal contadas por una sola regla del cargador), `$switch`, `$range` y `$reduce`, `$map`, `$filter`, `$firstN` y `$sortArray`, `$getField` con nombre calculado, `$setField` y nombres con punto, `$topN`, `$bottom` y `$maxN`, una ficha comparada documento a documento con Python y pruebas con `$documents` (requiere 7.2+; solo lectura) |
| 37 | [Fechas y zonas horarias](37-Fechas-y-Zonas-Horarias.ipynb) | `tz_aware` y `tzinfo`, escrituras *naive* y milisegundos, día y día de la semana local de las ventas de `sample_supplies` por tienda, mes local con límites de `zoneinfo` frente a `$expr`, `$week` frente a `$isoWeek` y `$isoWeekYear`, cambio de hora con `$dateAdd` y `$dateDiff`, horas inexistentes y repetidas frente a `fold`, `DatetimeMS` y `datetime_conversion`, citas futuras con hora local y zona (requiere 5.1+) |
| 38 | [Rendimiento de agregaciones](38-Rendimiento-de-Agregaciones.ipynb) | Planes del motor clásico y de SBE leídos con una sola función, reescrituras del optimizador, índice ESR y *type bracketing* en el pipeline, `DISTINCT_SCAN`, `$lookup` con `NestedLoopJoin`, `IndexedLoopJoin` y `HashJoin`, reducir antes de unir, error 292, `allowDiskUse` y escrituras a disco, cinco versiones de un tablero medidas y la deriva de un campo precalculado (requiere 7.0+) |
| 39 | [Calidad de datos y deduplicación](39-Calidad-de-Datos-y-Deduplicacion.ipynb) | Perfil de completitud de `sample_restaurants`, reglas de validez como filtros e informe repetible con `$merge`, clave normalizada con `$split`, `$filter` y `$reduce`, casi duplicados con `difflib`, fusión reversible en transacciones sin perder inspecciones, índice único parcial, diferencias entre `$toLower` y `str.lower()`, `$jsonSchema` con `validationLevel: "moderate"` (requiere 6.0+ y replica set) |
| 40 | [Carga masiva y rendimiento de escritura](40-Carga-Masiva-y-Rendimiento-de-Escritura.ipynb) | Latencia de red, `insert_one` frente a `insert_many`, tamaño del lote, `ordered` y `BulkWriteError`, *write concern* y la pérdida silenciosa con `w=0`, índices durante la carga, varios hilos, compresión `zlib` medida con `serverStatus`, `MongoClient.bulk_write` entre colecciones, `RawBSONDocument` y `$out`, y una carga nocturna de 200 000 lecturas verificada (requiere 6.0+ y replica set; `MongoClient.bulk_write`, 8.0+) |
| 41 | [Índices comodín y colecciones agrupadas](41-Indices-Comodin-y-Colecciones-Agrupadas.ipynb) | Índice comodín con `wildcardProjection` sobre las secciones opcionales de `sample_weatherdata`, `$_path` en el plan y sus límites, índice comodín compuesto, colección agrupada con `_id` compuesto y `CLUSTERED_IXSCAN`, `prepareUnique`, `dryRun` y conversión a único sin reconstruir, índice convertido en TTL con `collMod` e índices redundantes con `$indexStats` (requiere 7.0+) |
| 42 | [Concurrencia y actualizaciones atómicas](42-Concurrencia-y-Actualizaciones-Atomicas.ipynb) | Actualizaciones perdidas con 16 hilos sobre el inventario de `sample_supplies`, `$inc` con la condición en el filtro, contador de facturas con `find_one_and_update`, control optimista con `version` frente a `$addToSet`, `WriteConflict` y `with_transaction`, *upserts* simultáneos con y sin índice único y reparto de pedidos con `update_one` y `sort` (requiere 6.0+ y replica set; `sort`, 8.0+) |
| 43 | [Colas de trabajo](43-Colas-de-Trabajo.ipynb) | Trabajos con clave única y `$setOnInsert`, reserva atómica con `find_one_and_update` y `sort` sobre un índice ESR, cuatro trabajadores, reintentos con espera exponencial y *jitter*, lista de fallidos, reservas vencidas y *fencing* frente a un trabajador zombi, sondeo frente a *change streams*, métricas con `$percentile` y TTL parcial (requiere 7.0+ y replica set) |
| 44 | [Versionado de documentos](44-Versionado-de-Documentos.ipynb) | Patrón *Document Versioning* con historial escrito en transacciones, la ficha y la guía completa en una fecha con `$unionWith` verificadas contra el registro de cambios, línea de tiempo de cambios y autores, deshacer como versión nueva, copias completas frente a diferencias, modelo bitemporal y TTL de retención sobre `sample_restaurants` (requiere 6.0+ y replica set) |
| 45 | [Event Sourcing y CQRS](45-Event-Sourcing-y-CQRS.ipynb) | Las operaciones de `sample_analytics` como almacén de eventos con índice único `{flujo, version}`, estado plegado en Python y con `$group`, concurrencia optimista con la versión esperada, instantáneas, proyecciones con `$out`, proyector incremental e idempotente con *change streams* y punto de control, estado en una fecha y *upcasting* de eventos (requiere 6.0+ y replica set) |
| 46 | [Aplicaciones multiinquilino](46-Aplicaciones-Multiinquilino.ipynb) | Base por inquilino frente a un campo `tenant_id` compartido, índices con el inquilino como prefijo, repositorio que inyecta el filtro, una fuga entre inquilinos con `$lookup`, `$jsonSchema` y vistas por inquilino, vecino ruidoso medido con `explain`, espacio por inquilino con `$bsonSize`, exportación en Extended JSON y baja de un cliente, *sharding* y zonas (requiere 6.0+) |
| 47 | [Modelos con Pydantic](47-Modelos-con-Pydantic.ipynb) | `TypedDict` frente a Pydantic, `ObjectId` y el alias `_id`, auditoría estricta de `sample_mflix.movies`, modelo de lectura tolerante con `BeforeValidator`, `model_dump` para la base y para JSON, actualizaciones parciales con rutas con punto, `$jsonSchema` generado desde `model_json_schema()` con el mismo veredicto que Pydantic, proyección derivada del modelo y costo de validar (requiere 6.0+) |
| 48 | [Análisis con PyMongoArrow y pandas](48-Analisis-con-PyMongoArrow-y-pandas.ipynb) | `pd.DataFrame(list(...))` frente a `Schema` y `aggregate_pandas_all`, `TypeError` y `allow_invalid`, tiempo de reloj y de CPU medidos, `$group` en el servidor frente a `groupby`, documentos anidados y valores centinela de `sample_weatherdata`, tipos de extensión para `ObjectId` y `Decimal128`, Parquet desde Arrow y `write()` de vuelta a MongoDB (requiere 5.0+) |
| 49 | [Cifrado en el cliente y borrado criptográfico](49-Cifrado-en-el-Cliente-y-Borrado-Criptografico.ipynb) | CSFLE con clave maestra local y bóveda de claves, cifrado explícito determinista y aleatorio sobre `sample_analytics.customers`, fuga de frecuencias, descifrado automático y cifrado automático con `schema_map`, una clave por cliente y `delete_key` para el derecho al olvido, caché de claves, rotación de la clave maestra con `rewrap_many_data_key` y comparación con *Queryable Encryption* (requiere 6.0+; el cifrado automático, Atlas o Enterprise y `crypt_shared`) |
| 50 | [Caché semántica con Vector Search](50-Cache-Semantica-con-Vector-Search.ipynb) | Preguntas de evaluación con pares engañosos, *embeddings* de `voyage-4-lite`, umbral de coseno a partir del vecino más cercano, una firma de los términos que cambian la respuesta como filtro de `$vectorSearch`, caché en dos niveles con un LLM simulado, invalidación por versión de los datos, ámbito por usuario y TTL, y ahorro medido (requiere Atlas 8.0+ y `VOYAGE_API_KEY`) |
| 51 | [Chunks contextualizados](51-Chunks-Contextualizados.ipynb) | Fichas de 120 películas en cinco secciones, chunk aislado frente a título o metadatos antepuestos y `voyage-context-4`, con 39 preguntas que no nombran la película, fichas con el título reemplazado por un código, *auto-chunking* de 32 a 512 tokens, consultas de la serie `voyage-4` sobre vectores contextualizados y costo por millón de chunks (requiere Atlas 8.0+ y `VOYAGE_API_KEY`) |
| 52 | [Chunks contextualizados en producción](52-Chunks-Contextualizados-en-Produccion.ipynb) | Límites medidos de `contextualized_embed()` (32 000 tokens por documento troceado y 120 000 por llamada), ingesta por lotes de 1500 fichas, qué cuenta como documento, `$vectorSearch` con `$group` y `$lookup` de los chunks vecinos, deriva de los vectores cuando cambia una ficha y reemplazo de versiones sin huecos con una transacción y un filtro después de `$vectorSearch` (requiere Atlas 8.0+ y `VOYAGE_API_KEY`) |
| 53 | [Embeddings multimodales](53-Embeddings-Multimodales.ipynb) | Pósters de `sample_mflix` con `voyage-multimodal-3.5`: vectores de imagen, de texto y mixtos, lectura del título impreso, 35 descripciones visuales y 18 de argumento, brecha de modalidad con `$unionWith` y `$rankFusion`, búsqueda de imagen a imagen por saga, 256 frente a 512 píxeles y `voyage-multimodal-3` (requiere Atlas 8.0+, `VOYAGE_API_KEY` y salida a internet) |
| 54 | [Documentos visuales](54-Documentos-Visuales.ipynb) | 30 páginas de informe con gráficos y tablas de seis bases de ejemplo, dibujadas con matplotlib; título solo frente a texto completo y capturas a 1500, 750 y 375 píxeles con 48 preguntas de tema, de detalle y con cifras; PNG guardado como `BinData` y costo por mil páginas (requiere Atlas 8.0+ y `VOYAGE_API_KEY`) |
| 55 | [Rerankers](55-Rerankers.ipynb) | Seis *rerankers* de Voyage AI sobre los candidatos de `$vectorSearch`, con 32 preguntas con juicios graduados: de 10 a 200 candidatos, texto de cada candidato, latencia y costo, umbral del `relevance_score` para responder «no hay resultados», instrucciones frente a filtros y la etapa `$rerank` (requiere Atlas 8.0+ y `VOYAGE_API_KEY`) |
| 56 | [Migración desde SQL](56-Migracion-desde-SQL.ipynb) | `sample_mflix` normalizada en SQLite en siete tablas con claves foráneas; un modelo espejo con una colección por tabla frente a documentos con géneros, reparto y dirección embebidos, armados con `json_object()` y `json_group_array()`; cuatro consultas con `JOIN`, `GROUP BY`, `HAVING` y `LEFT JOIN` traducidas a `$lookup`, `$unwind` y `$group` con el mismo resultado; latencia de la ficha, espacio, conteos, sumas y una suma de control SHA-256, y tres errores típicos que los conteos no ven (requiere SQLite 3.44+) |
| 57 | [Pruebas automatizadas](57-Pruebas-Automatizadas.ipynb) | pytest con un cliente por sesión y una base por prueba, *pipelines* probados con `$documents`, un validador `$jsonSchema` con `parametrize` y `errInfo`, atomicidad con 20 hilos que atrapa una reserva ingenua, una transacción todo o nada, mongomock frente al servidor (pasan 3 de 16 pruebas) y un *workflow* de GitHub Actions con `mongodb/mongodb-atlas-local` (requiere 5.1+ y replica set) |
| 58 | [Autenticación sin contraseña con AWS IAM](58-Autenticacion-sin-Contrasena-con-AWS-IAM.ipynb) | Rol de la instancia EC2 desde IMDSv2 y `GetCallerIdentity`, la cadena de credenciales de boto3 y unas claves viejas que tapan el rol, usuario temporal de tipo rol IAM con mínimo privilegio y `MONGODB-AWS` sin secretos en la URI, latencia frente a SCRAM y a X.509 administrado por Atlas, revocación con conexiones abiertas y comparación con OIDC (requiere una instancia EC2 con perfil de instancia, Atlas y Atlas CLI con *Project Owner*) |
| 59 | [Lecturas en secundarios y consistencia causal](59-Lecturas-en-Secundarios-y-Consistencia-Causal.ipynb) | Lecturas inmediatas de un secundario en reposo y con carga sostenida, atraso acotado por el control de flujo (`flowControlTargetLagSeconds`), sesión causal con `afterClusterTime`, el mismo instante en otro proceso con `advance_cluster_time()`, `w: "majority"` sin visibilidad en el secundario, *read* y *write concern* ante un *failover*, `maxStalenessSeconds` y su mínimo de 90 s, conjuntos de etiquetas de Atlas y `nearest` (requiere replica set con un secundario; genera carga de escritura) |
| 60 | [Búsqueda de código con voyage-code-4](60-Busqueda-de-Codigo-con-voyage-code-4.ipynb) | Las 820 celdas de código de los notebooks 01 a 55 embebidas con `voyage-4`, `voyage-code-4` y `voyage-4-large`; 108 preguntas en español, en inglés, síntomas y nombres exactos con recall@10 y MRR; `$search` con un analizador para código (`regexSplit` y `wordDelimiterGraph`), `$rankFusion` con pesos y un enrutador según la forma de la pregunta (requiere Atlas 8.0+ y `VOYAGE_API_KEY`) |

## Dependencias

| Paquete | Uso |
|---|---|
| `pymongo` | Driver oficial de MongoDB para Python, síncrono y asíncrono (`AsyncMongoClient`); el extra `encryption` instala `pymongocrypt` para Queryable Encryption (notebook 24) y CSFLE (notebook 49), y el extra `aws`, `pymongo-auth-aws` y `boto3` para la autenticación `MONGODB-AWS` (notebook 58) |
| `motor` | Driver asíncrono anterior, obsoleto desde mayo de 2025; lo usa el notebook 08 y el 19 muestra la migración a `AsyncMongoClient` |
| `fastapi` | API web asíncrona del notebook 19 |
| `httpx` | Cliente HTTP para probar la API del notebook 19 dentro del proceso (`ASGITransport`), para la Admin API de App Services del notebook 32, para descargar los pósters del notebook 53 y para leer el servicio de metadatos de EC2 en el notebook 58 |
| `pydantic` | Modelos y validación del notebook 47, del que se genera el validador `$jsonSchema`; también la usa FastAPI |
| `pymongoarrow` | Resultados de consultas como tablas de Apache Arrow y `DataFrame` de pandas con un esquema explícito, y `write()` de vuelta a MongoDB (notebook 48); instala `pyarrow`, que el 48 usa además para Parquet |
| `pandas` | Análisis tabular del notebook 48 |
| `matplotlib` | Gráficos y tablas de las páginas de informe del notebook 54, dibujados como PNG sin `pyplot` |
| `python-dotenv` | Cargar variables de entorno desde `.env` |
| `ipykernel` | Kernel de Jupyter para ejecutar notebooks |
| `nbconvert` | Ejecutar y convertir notebooks desde la terminal |
| `voyageai` | SDK de Voyage AI: embeddings de texto, contextualizados y multimodales, y reranking (notebooks 11, 15, 25, 50 a 55 y 60 y la sección opcional del 29); instala `pillow`, que usan los notebooks 53 y 54 para las imágenes |
| `pytest` (desarrollo) | *Framework* de las pruebas del notebook 57 |
| `mongomock` (desarrollo) | Imitación de PyMongo en memoria, que el notebook 57 compara con el servidor |
| `pyyaml` (desarrollo) | Comprobar el *workflow* de GitHub Actions del notebook 57 |

El notebook 56 usa además `sqlite3`, de la biblioteca estándar de Python. Varios notebooks usan además el Atlas CLI (23, 24, 30 a 35 y 58) y el 35, las MongoDB Database Tools, que se instalan fuera del entorno de Python (ver [Configuracion](#configuracion)).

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
├── 27-Series-Temporales.ipynb
├── 28-Busqueda-Geoespacial-con-Atlas-Search.ipynb
├── 29-Ajuste-de-Vector-Search.ipynb
├── 30-Elegir-Shard-Key.ipynb
├── 31-Resiliencia-y-Failover.ipynb
├── 32-Atlas-Triggers.ipynb
├── 33-Atlas-Stream-Processing.ipynb
├── 34-Online-Archive-y-Data-Federation.ipynb
├── 35-Respaldo-y-Recuperacion.ipynb
├── 36-Expresiones-de-Agregacion.ipynb
├── 37-Fechas-y-Zonas-Horarias.ipynb
├── 38-Rendimiento-de-Agregaciones.ipynb
├── 39-Calidad-de-Datos-y-Deduplicacion.ipynb
├── 40-Carga-Masiva-y-Rendimiento-de-Escritura.ipynb
├── 41-Indices-Comodin-y-Colecciones-Agrupadas.ipynb
├── 42-Concurrencia-y-Actualizaciones-Atomicas.ipynb
├── 43-Colas-de-Trabajo.ipynb
├── 44-Versionado-de-Documentos.ipynb
├── 45-Event-Sourcing-y-CQRS.ipynb
├── 46-Aplicaciones-Multiinquilino.ipynb
├── 47-Modelos-con-Pydantic.ipynb
├── 48-Analisis-con-PyMongoArrow-y-pandas.ipynb
├── 49-Cifrado-en-el-Cliente-y-Borrado-Criptografico.ipynb
├── 50-Cache-Semantica-con-Vector-Search.ipynb
├── 51-Chunks-Contextualizados.ipynb
├── 52-Chunks-Contextualizados-en-Produccion.ipynb
├── 53-Embeddings-Multimodales.ipynb
├── 54-Documentos-Visuales.ipynb
├── 55-Rerankers.ipynb
├── 56-Migracion-desde-SQL.ipynb
├── 57-Pruebas-Automatizadas.ipynb
├── 58-Autenticacion-sin-Contrasena-con-AWS-IAM.ipynb
├── 59-Lecturas-en-Secundarios-y-Consistencia-Causal.ipynb
├── 60-Busqueda-de-Codigo-con-voyage-code-4.ipynb
├── tools/
│   └── conexion.py       # conectar() y conectar_async() con diagnóstico de conexión
├── src/mongodb_workshop/ # paquete del proyecto
├── pyproject.toml
├── uv.lock               # versiones fijadas de las dependencias
├── AGENTS.md             # instrucciones para asistentes de código
├── LICENSE               # licencia MIT
├── .env.example          # plantilla de .env
├── .env                  # (crear desde .env.example, no versionado)
├── .crypt_shared/        # (opcional, notebooks 24 y 49, no versionado)
└── README.md
```
