> **Versión ampliada vigente:** [Informe LaTeX](informe/Informe_FuegoClaro_actualizado.tex) y [paquete con imágenes](informe/FuegoClaro_Informe_LaTeX.zip). Este Markdown conserva el resumen anterior; las verificaciones y descripción de la interfaz actualizadas están en LaTeX.

# FuegoClaro — Calendario de focos de calor

**NASA INTERNATIONAL SPACE APPS CHALLENGE 2026**  
**Sede:** Sangolquí — Universidad de las Fuerzas Armadas ESPE  
**Equipo:** SputinkSP  
**Reto 09:** *Harmonization of MODIS and VIIRS Hot Spots*  
**Fecha del informe:** 15 de noviembre de 2026  
**Versión del código revisada:** `f149770`  
**Dataset auditado:** `fuegoclaro-20261113T003529Z`

**Integrantes:** el borrador local del equipo registra a Juan Diego Quimbiulco, Erick Obando, Gabriel López, Marcelo, Mateo y Alexander. La nómina y los apellidos pendientes deben confirmarse antes de presentar la versión oficial.

> FuegoClaro armoniza registros de focos activos MODIS y VIIRS para explorar patrones espaciales y periodos de actividad térmica. Armonizar significa aplicar criterios comunes de tiempo, territorio y calidad conservando la identidad de cada sensor. **Más detecciones no implica más superficie quemada.**

## Índice general

1. Resumen ejecutivo
2. Introducción
3. Planteamiento del problema
4. Objetivos
5. Marco teórico y científico
6. Fuentes de datos NASA
7. Metodología de armonización
8. Análisis de datos
9. Arquitectura y diseño del sistema
10. Desarrollo e implementación
11. Pruebas y validación
12. Resultados
13. Impacto y aplicabilidad
14. Limitaciones del proyecto
15. Conclusiones
16. Transparencia y uso de inteligencia artificial
17. Referencias bibliográficas
18. Anexos

## 1. Resumen ejecutivo

### 1.1. Descripción general del proyecto

FuegoClaro es una aplicación web para estudiar detecciones de focos de calor en Ecuador continental y Galápagos. Integra datos de NASA FIRMS, permite seleccionar territorio, periodo, sensor y confianza, y presenta resultados mediante un dashboard, un mapa, un calendario y un comparador. La página de metodología expone procedencia y criterios de interpretación.

### 1.2. Problema identificado

MODIS y VIIRS observan con resoluciones, sensibilidad y características distintas. Una comparación directa de sus conteos puede atribuir a cambios ambientales lo que en parte responde a diferencias de observación. También existen dificultades al combinar fechas UTC, fechas locales, productos estándar y de tiempo casi real, o escalas de confianza diferentes.

### 1.3. Solución propuesta

La solución transforma las observaciones a un esquema común, conserva sus atributos de origen, aplica límites geográficos y usa fechas locales para construir agregados comparables. La interfaz permite examinar los dos sensores de forma separada dentro de una misma consulta y exportar registros para reproducir los cálculos.

### 1.4. Principales funcionalidades

- Mapa interactivo con selección territorial y filtro por sensor.
- Calendario mensual y vista anual para explorar actividad registrada.
- Comparación MODIS–VIIRS por día, semana o mes.
- Indicadores de volumen, confianza y distribución territorial.
- Perfiles Público General y Modo Experto.
- Procedencia, versión y limitaciones del dataset.
- Módulos complementarios de eventos, susceptibilidad y alertas ambientales, sujetos a sus datos y artefactos disponibles.

### 1.5. Resultados obtenidos

El CSV local contiene 116.729 detecciones: 20.382 MODIS y 96.347 VIIRS. Sus fechas locales abarcan del 2022-01-01 al 2026-11-12. Los conteos por sensor se recalcularon desde el archivo y coinciden con el manifiesto. La huella SHA-256 también coincide. El frontend compila correctamente. Esto acredita integridad del archivo y construcción del cliente, no validación en campo de incendios.

## 2. Introducción

### 2.1. Contexto del proyecto

El reto proporcionado para NASA Space Apps Sangolquí 2026 propone armonizar registros de focos activos MODIS y VIIRS en una aplicación web que permita estudiar patrones y periodos críticos. Su evidencia mínima es un mapa y un calendario mensual para un área seleccionada, con filtro por sensor y agregados reproducibles.

### 2.2. Importancia del monitoreo de focos de calor

Las observaciones térmicas permiten localizar concentraciones y cambios de actividad, apoyar la exploración de antecedentes e identificar zonas que merecen revisión. Su utilidad depende de interpretar correctamente qué mide cada registro y qué condiciones pueden limitar la detección.

### 2.3. Uso de tecnologías satelitales

La aplicación consume observaciones distribuidas por FIRMS. No opera satélites ni ejecuta los algoritmos originales de detección a partir de radiancias; su trabajo comienza con los registros publicados y continúa con su organización, análisis y visualización.

### 2.4. Justificación del proyecto

Una plataforma común reduce la necesidad de combinar manualmente archivos heterogéneos. Vincular mapas, fechas y filtros facilita preguntas verificables: dónde se registraron detecciones, cuándo aumentaron y cómo cambia el resultado al seleccionar otro sensor o nivel de confianza.

### 2.5. Alcance de la solución

El núcleo es descriptivo: explorar observaciones históricas y comparar sus registros. Los módulos predictivos amplían el prototipo, pero no sustituyen el objetivo del reto ni convierten las detecciones en incendios confirmados. El proyecto no calcula superficie quemada a partir del número de puntos.

## 3. Planteamiento del problema

### 3.1. Descripción del problema

Comparar dos series requiere delimitar qué registros se incluyeron, cómo se agruparon y qué diferencias permanecen. Sin esta trazabilidad, una gráfica puede mezclar cambios de territorio, fechas, productos o calidad y producir conclusiones difíciles de reproducir.

### 3.2. Diferencias entre MODIS y VIIRS

| Aspecto | MODIS usado en el proyecto | VIIRS usado en el proyecto |
| --- | --- | --- |
| Producto de focos activos | Collection 6.1 | Producto de 375 m |
| Plataforma del plan de ingesta | Terra/Aqua | NOAA-20 |
| Resolución nominal del producto | Aproximadamente 1 km | Aproximadamente 375 m |
| Confianza de origen | Valor numérico 0–100 | Categorías baja, nominal y alta |
| Identidad conservada | Sensor, plataforma y producto | Sensor, plataforma y producto |

NASA presenta estas resoluciones como características de los productos de detección, no como una medición del área quemada por cada registro. Véase [FIRMS Fire Map](https://firms.modaps.eosdis.nasa.gov/map2/).

### 3.3. Problemática de integración de datos

Es necesario normalizar nombres y tipos, conservar confianza original, resolver fechas locales, evitar duplicados de registros y aplicar una delimitación espacial común. Estas operaciones permiten consultar las fuentes juntas, pero no hacen equivalentes sus respuestas físicas.

### 3.4. Usuarios beneficiarios

El perfil Público General facilita una lectura territorial y temporal. El Modo Experto permite examinar detalles, indicadores y exportaciones. Entre los usuarios potenciales están estudiantes, investigadores, analistas ambientales y equipos territoriales que necesiten explorar información antes de contrastarla con otras fuentes.

### 3.5. Pregunta de investigación

¿Cómo integrar registros MODIS y VIIRS de Ecuador en una aplicación reproducible que permita comparar patrones espaciales y temporales sin confundir diferencias entre sensores con cambios en superficie quemada o gravedad?

## 4. Objetivos

### 4.1. Objetivo general

Desarrollar una aplicación web que armonice el tiempo, territorio y calidad de registros MODIS y VIIRS para estudiar patrones y periodos de actividad térmica en Ecuador, conservando su procedencia y explicitando sus límites.

### 4.2. Objetivos específicos

1. Obtener registros NASA FIRMS e identificar producto, sensor y cobertura.
2. Construir un esquema común con validación y deduplicación documentadas.
3. Asignar territorio y fecha local de manera consistente.
4. Implementar mapa y calendario mensual con filtros por sensor y área.
5. Comparar conteos, distribución temporal y calidad sin equiparar resolución ni confianza entre sensores.
6. Permitir reproducir los agregados mediante archivos, parámetros y procedimientos explícitos.
7. Verificar integridad del dataset y funcionamiento del prototipo, distinguiendo las pruebas realizadas de las pendientes.

## 5. Marco teórico y científico

### 5.1. Teledetección satelital

La teledetección recoge información de la superficie a distancia mediante instrumentos embarcados. En este proyecto se utilizan productos derivados de observaciones térmicas, distribuidos como registros geográficos y temporales.

### 5.2. Detección de anomalías térmicas

Un foco activo identifica una señal térmica detectada en una observación. En FuegoClaro, la expresión «anomalía estadística» tiene otro significado: un conteo diario que se aparta de una referencia histórica. No deben confundirse una detección individual y una anomalía del conteo agregado.

### 5.3. Sensor MODIS

El plan de ingesta utiliza los productos `MODIS_SP` y `MODIS_NRT`. La normalización conserva el valor de confianza numérica y el producto de procedencia. El sensor se mantiene identificado en mapas, series, calendario y exportaciones.

### 5.4. Sensor VIIRS

El plan utiliza `VIIRS_NOAA20_SP` y `VIIRS_NOAA20_NRT`. Sus categorías de confianza se conservan y se traducen a etiquetas comunes para los filtros; no se genera una puntuación 0–100 equivalente a la de MODIS.

### 5.5. Diferencias entre sensores

El mismo territorio puede generar números distintos de detecciones según el sensor. La aplicación muestra estos contrastes explícitamente. Una razón VIIRS/MODIS es una razón de conteos de registros bajo filtros determinados; no es un factor de conversión de área.

### 5.6. Resolución espacial y temporal

La resolución espacial se refiere al detalle de observación del producto. La fecha y hora registran cuándo se adquirió una detección. Agrupar por día o mes es una decisión analítica posterior: no aumenta la frecuencia de observación ni recupera pasadas sin registros.

### 5.7. Limitaciones de los sensores

La nubosidad, el humo, la geometría de observación y la disponibilidad de datos pueden afectar los conteos. La falta de registros no permite separar por sí sola ausencia de actividad y ausencia de observación útil. Las anomalías térmicas también requieren contexto para distinguir fuentes de calor.

### 5.8. Armonización de datos satelitales

En FuegoClaro la armonización es de estructura, tiempo, territorio y criterios de selección. No se realiza una recalibración radiométrica ni una fusión física que convierta MODIS y VIIRS en un único instrumento. Tampoco se emparejan todos los registros entre sensores para reconstruir incendios únicos.

### 5.9. Aplicaciones en el monitoreo

El resultado permite revisar antecedentes, contrastar sensores y explorar periodos de actividad. La confirmación de un incendio, la delimitación de su área y la evaluación operativa de daños requieren información adicional.

## 6. Fuentes de datos NASA

### 6.1. Plataformas oficiales utilizadas

NASA FIRMS es la fuente principal. La ingesta usa su [Area API](https://firms.modaps.eosdis.nasa.gov/api/area), con una clave configurada en el backend. La aplicación mantiene separadas la obtención de datos y su consulta desde el navegador.

### 6.2. Datasets MODIS utilizados

El manifiesto auditado registra 19.914 filas de `MODIS_SP` y 468 de `MODIS_NRT`, para un total de 20.382 registros MODIS publicados tras el procesamiento.

### 6.3. Datasets VIIRS utilizados

El mismo manifiesto registra 92.676 filas de `VIIRS_NOAA20_SP` y 3.671 de `VIIRS_NOAA20_NRT`, para un total de 96.347 registros VIIRS.

### 6.4. Variables y atributos

Se conservan identificador, coordenadas, sensor, satélite, producto, fecha y hora UTC/local, día/noche, confianza original y normalizada, FRP y atributos térmicos o geométricos disponibles. La especificación está en [Modelo de datos](02-data-model.md).

### 6.5. Cobertura geográfica y temporal

El área inicial de descarga es `(-92.5, -5.5, -74.5, 2.0)`, que cubre continente y Galápagos. Se aplica recorte geográfico provincial. El archivo auditado abarca 2022-01-01 a 2026-11-12 por fecha local. Este rango no garantiza observaciones útiles en todos los lugares y días.

### 6.6. Métodos de adquisición

La ingesta consulta disponibilidad y descarga por bloques de cinco días, registra el producto de cada tramo y diferencia procesamiento estándar y tiempo casi real. NASA indica que los productos de archivo pueden reemplazar NRT al estar disponibles; esa diferencia debe considerarse al reproducir versiones. Fuente: [FIRMS Active Fire Data](https://firms.modaps.eosdis.nasa.gov/content/active_fire/).

### 6.7. Atribución y condiciones de uso

El proyecto identifica a NASA FIRMS como fuente y mantiene las atribuciones cartográficas. No se presenta como producto oficial ni avalado por NASA. Antes de redistribuir datos, mapas o el software deben revisarse las condiciones de cada proveedor. No se localizó una licencia explícita del código en la raíz inspeccionada; no se atribuye una licencia por suposición.

### 6.8. Referencias oficiales

La sección 17 reúne enlaces directos a FIRMS, su API, disponibilidad y documentación de uso. Los parámetros científicos propios de FuegoClaro se sustentan además en el código y manifiesto de esta versión.

## 7. Metodología de armonización

### 7.1. Descripción general

El procedimiento enlaza adquisición, esquema común, localización, fecha local, validación, publicación y agregación. Cada consulta debe poder reconstruirse a partir de la versión del archivo y los filtros aplicados.

### 7.2. Adquisición de datos

Se define un periodo y un área. El cliente FIRMS planifica los productos disponibles y solicita sus registros. La clave permanece en configuración del servidor. La conservación de CSV crudos es una opción de ingesta; no se afirma que todas las ejecuciones los guarden.

### 7.3. Limpieza y preprocesamiento

Se verifican campos obligatorios, rangos de coordenadas y fechas interpretables. Los descartes se contabilizan. Los puntos fuera de las geometrías de Ecuador se excluyen. La deduplicación utiliza el identificador determinista del registro y no elimina detecciones diferentes solo por estar cercanas.

### 7.4. Normalización de atributos

Los productos se convierten a columnas comunes. MODIS se clasifica como baja cuando su confianza es menor de 30, nominal entre 30 y 79, y alta desde 80. VIIRS traduce `l/n/h` a `low/nominal/high`. Son etiquetas para seleccionar registros, no probabilidades calibradas equivalentes.

### 7.5. Armonización espacial

La asignación provincial se basa en contención geométrica. El territorio elegido delimita las observaciones de ambos sensores antes de compararlas. La versión actual añade selección cantonal; su utilidad depende del catálogo y de las geometrías disponibles en la instalación.

### 7.6. Armonización temporal

Se conserva la adquisición UTC y se calcula hora local: UTC−5 para Ecuador continental y UTC−6 para Galápagos. El calendario y las series diarias utilizan la fecha local. Los intervalos de fecha son inclusivos. El calendario consulta explícitamente el mes o año seleccionado.

### 7.7. Comparación de detecciones

Se aplica el mismo territorio, intervalo y criterio de calidad, manteniendo el sensor como dimensión del agregado. Se comparan conteos, participación, días con detecciones y series. Para un grupo espacial A, sensor S y periodo T:

```text
N(A, S, T) = número de registros que cumplen los filtros
promedio_diario = N / número de días del periodo
participación_sensor = N_sensor / N_total, si N_total > 0
razón_VIIRS_MODIS = N_VIIRS / N_MODIS, si N_MODIS > 0
```

### 7.8. Tratamiento de diferencias y limitaciones

Se informa el sensor, producto y confianza. Un conteo cero significa que no hay registros que cumplan la consulta; no prueba observación completa ni ausencia de fuego. Un agregado de ambos sensores puede incluir observaciones de una misma zona y no representa un inventario de incendios únicos.

### 7.9. Validación del procedimiento

Se comparan conteos del CSV con el manifiesto, se calcula su hash y se comprueban totales por sensor. Las pruebas automatizadas del repositorio cubren distintos componentes; su existencia se distingue de su ejecución efectiva en esta revisión. El anexo D reproduce conteos sin requerir servicios externos.

### 7.10. Generación de datos armonizados

La salida principal es `data/processed/detections.csv`, acompañada de `manifest.json`. El manifiesto documenta fuentes, transformaciones, descartes, versión, cobertura y huella del archivo. La muestra offline constituye un subconjunto; no debe confundirse con el dataset completo.

## 8. Análisis de datos

### 8.1. Análisis exploratorio

Se examinan volumen total, composición por sensor y confianza, distribución territorial y evolución mensual. Los valores siguientes son recálculos descriptivos del CSV local completo y no resultados de una evaluación de daños.

### 8.2. Distribución espacial

| Provincia | Detecciones en el archivo |
| --- | ---: |
| Galápagos | 19.531 |
| Guayas | 17.760 |
| Manabí | 17.755 |
| Los Ríos | 10.347 |
| Loja | 9.856 |

Esta clasificación ordena registros. Galápagos requiere consideración específica de fuentes térmicas y contexto volcánico; su posición no permite concluir que tenga mayor incidencia de incendios forestales.

### 8.3. Distribución temporal

El mayor agregado mensual del archivo corresponde a noviembre de 2024, con 11.777 detecciones. Le siguen noviembre de 2022 (9.444) y diciembre de 2025 (8.086). El mayor agregado diario corresponde al 5 de diciembre de 2022, con 2.379 registros.

Estos resultados no justifican declarar de antemano agosto–noviembre como los meses más peligrosos de todo Ecuador. La estacionalidad debe calcularse por territorio, sensor, calidad y cobertura; un mes de alta detección no mide por sí mismo peligro.

### 8.4. Comparación estadística entre sensores

El dataset contiene 96.347 registros VIIRS frente a 20.382 MODIS. La razón aproximada es 4,73. Describe la composición del archivo bajo el procesamiento aplicado; no significa 4,73 veces más incendios o superficie afectada.

### 8.5. Visualización de resultados

El mapa responde «dónde», el calendario «cuándo» y el comparador «cómo difieren los registros». Las vistas comparten criterios de selección. Debe revisarse el límite de carga del mapa: una muestra de puntos visibles puede ser menor que el total de la consulta.

### 8.6. Modelos predictivos o probabilísticos

El repositorio incluye preparación de un panel celda–día, entrenamiento por horizontes y artefactos de riesgo. Se encontraron archivos de modelo, métricas y umbrales en `data/processed/ml/`. Las rutas de susceptibilidad están implementadas, pero la disponibilidad de capas depende de los artefactos de cada instalación.

El archivo `risk_model_metrics.json` registra, para horizonte 0 en prueba, ROC-AUC ≈ 0,9128, PR-AUC ≈ 0,1504 y Brier ≈ 0,00560, sobre 652.856 filas con 4.023 positivos. **Son métricas leídas del artefacto existente, no obtenidas mediante reentrenamiento en esta revisión.** Su etiqueta es detección de actividad en una celda y fecha, no confirmación en campo. La baja prevalencia exige considerar PR-AUC y calibración, no solo ROC-AUC.

### 8.7. Interpretación y límites

Los resultados están condicionados por selección de productos, disponibilidad histórica y filtros. No se atribuyen causas meteorológicas a los picos sin un análisis específico. El módulo predictivo es complementario y debe evaluarse por separado del cumplimiento del reto de armonización.

## 9. Arquitectura y diseño del sistema

### 9.1. Arquitectura general

La solución separa adquisición, dominio, servicios, controladores HTTP y presentación. Los datos procesados y artefactos se almacenan en archivos; el frontend consulta la API.

### 9.2. Diagrama de arquitectura

```mermaid
flowchart TD
    FIRMS[NASA FIRMS] --> ING[Ingesta y disponibilidad]
    ING --> NORMAL[Normalización y validación]
    GEO[Geometrías territoriales] --> NORMAL
    NORMAL --> CSV[CSV canónico y manifiesto]
    CSV --> API[FastAPI: dominio y servicios]
    CSV --> ML[Pipeline de riesgo]
    EXT[Clima, relieve y vegetación] --> ML
    ML --> ART[Modelo y capas de susceptibilidad]
    ART --> API
    API --> WEB[React: dashboard, mapa, calendario y comparador]
    WEB --> EXPORT[Exportación y consulta de procedencia]
```

### 9.3. Tecnologías utilizadas

Python, FastAPI, Pandas, NumPy y Shapely constituyen la base de procesamiento y API. El módulo ML utiliza scikit-learn y archivos de datos/modelos. La interfaz usa React, TypeScript, Vite, Tailwind CSS, Leaflet y Recharts. Docker Compose organiza los servicios locales y Nginx sirve el frontend compilado.

### 9.4. Diseño del frontend

Las rutas activas son `/`, `/mapa`, `/calendario`, `/comparador` y `/metodologia`. La ruta `/incendios` redirige a `/mapa`; `/hallazgos` y `/anomalias` remiten al dashboard. Los archivos de páginas antiguas pueden seguir presentes sin ser accesibles como pantallas independientes.

### 9.5. Diseño del backend

Los controladores exponen consultas HTTP; los servicios componen resultados y el dominio contiene reglas y agregaciones. La versión revisada incluye rutas de detecciones, estadísticas, calendario, comparación, anomalías, hallazgos, eventos, susceptibilidad, áreas protegidas y alertas ambientales.

### 9.6. Procesamiento y almacenamiento

El CSV canónico y su manifiesto constituyen la fuente de consulta de detecciones. Los artefactos de ML y las capas derivadas se mantienen separados. La existencia de un archivo debe comprobarse antes de anunciar disponible su función asociada.

### 9.7. Integración de componentes

El estado de filtros se representa en la URL. La API recibe los parámetros correspondientes y devuelve datos, procedencia y notas. Los filtros cantonales y ambientales incorporados en main forman parte de la versión actual, aunque no estaban presentes en las pantallas iniciales del proyecto.

### 9.8. APIs y servicios externos

FIRMS suministra detecciones. El pipeline predictivo contempla Open-Meteo y NASA AppEEARS para variables complementarias. El mapa emplea atribuciones de CARTO/OpenStreetMap. Las llamadas a proveedores y su disponibilidad no equivalen a una validación operativa del resultado.

### 9.9. Diseño de interfaces

Público General prioriza lectura territorial y temporal. Modo Experto añade contexto técnico, desgloses y opciones de análisis. La presentación debe mantener visibles las unidades y diferenciar datos, indicadores derivados y predicciones.

## 10. Desarrollo e implementación

### 10.1. Configuración del entorno

Se requiere el entorno Python del backend y las dependencias del frontend, o alternativamente Docker Compose. Las claves se configuran fuera del repositorio. Consultar un dataset ya descargado no exige repetir la ingesta.

### 10.2. Implementación del backend

`backend/app/` contiene la API, dominio, servicios y ML. Esta actualización documental no modifica sus reglas ni añade endpoints. Describe las funcionalidades encontradas tras integrar main.

### 10.3. Implementación del frontend

`frontend/src/App.tsx` define la navegación efectiva. `FiltersContext.tsx` centraliza filtros y perfil. Las páginas consultan las rutas disponibles mediante servicios HTTP. La compilación genera `frontend/dist/`.

### 10.4. Integración MODIS y VIIRS

La ingesta produce el mismo esquema de columnas para los productos admitidos. La comparación conserva grupos por sensor y origen; no transforma los valores físicos para forzar coincidencia entre series.

### 10.5. Mapa interactivo

Leaflet presenta las observaciones y capas disponibles. La versión revisada consulta geometrías territoriales, susceptibilidad, áreas protegidas y alertas ambientales. Los estados vacíos o pendientes deben interpretarse según las respuestas del módulo correspondiente.

### 10.6. Filtros geográficos y temporales

La interfaz permite delimitar periodo, región/provincia, cantón y sensor, con criterios de confianza según el perfil. En el calendario se selecciona un mes o año; abrir un día en el mapa transmite su fecha y filtros territoriales.

### 10.7. Visualización de estadísticas

Recharts representa series y distribuciones. El calendario codifica cantidades mediante color. La intensidad visual no se convierte en hectáreas ni en una clasificación validada de severidad.

### 10.8. Chatbot

No se identificó una ruta o interfaz activa de chatbot en la versión revisada. Por tanto, no se incluye entre los resultados entregados.

### 10.9. Integración de IA

El módulo de riesgo contiene entrenamiento e inferencia supervisada. La generación de hallazgos descriptivos utiliza plantillas y agregados. La presencia de herramientas de IA durante el desarrollo no implica que las cifras del calendario sean generadas por un modelo de lenguaje.

### 10.10. Despliegue y actualización

El frontend de Docker se compila al construir su imagen. Un `git pull` actualiza archivos del repositorio, pero no sustituye el contenido ya compilado que sirve Nginx. Para actualizar solo la web local:

```bash
docker compose up -d --build --no-deps frontend
docker compose ps
```

Si también cambió el backend o sus dependencias, reconstruir los servicios correspondientes. Después debe comprobarse el puerto real del servicio y recargar la página. Un servidor Vite en otro puerto puede mostrar una instancia distinta.

## 11. Pruebas y validación

### 11.1. Estrategia de pruebas

Se distinguen validación estructural del dataset, reproducibilidad de agregados, pruebas automatizadas de componentes y verificación visual. Ninguna de ellas sustituye la validación independiente de incendios o daños.

### 11.2. Pruebas funcionales

El recorrido mínimo consiste en seleccionar un territorio, cambiar de sensor, abrir un mes, seleccionar un día y revisar el mismo conjunto en el mapa. Deben comprobarse estados sin datos, filtros y unidades.

### 11.3. Pruebas de integración

El repositorio contiene pruebas de API, servicios de eventos, susceptibilidad, alertas ambientales y separación de capas. En el entorno Python local de esta revisión, `python -m pytest -q` no pudo ejecutarse porque falta el módulo `pytest`. No se informa una suite aprobada sin ejecución.

### 11.4. Validación de datos satelitales

Se leyó directamente el CSV procesado, se recalcularon conteos por sensor y se comprobó su hash. Esta validación demuestra concordancia con el manifiesto local. No comprueba independientemente cada observación contra el archivo original de NASA.

### 11.5. Pruebas de armonización

Las pruebas existentes abarcan normalización, validación, agregación y anomalías. Para reproducirlas debe instalarse el archivo de dependencias de desarrollo en el entorno correspondiente. El anexo D ofrece además una comprobación de conteos usando únicamente la biblioteca estándar de Python.

### 11.6. Evidencias y capturas

Existe la carpeta `docs/informe/capturas/` con imágenes de dashboard, calendario, comparador, mapa y metodología. Se conservan como material previo; no se certifica que todas correspondan a `f149770`. Para la presentación deben capturarse pantallas actuales con filtros y versión visibles.

### 11.7. Errores identificados y comprobaciones

| Comprobación | Resultado de esta revisión |
| --- | --- |
| HEAD frente a referencia local origin/main | Coinciden en `f149770` |
| Conteos por sensor del CSV y manifiesto | Coinciden |
| SHA-256 del CSV y manifiesto | Coincide |
| `npm run build` | Aprobado; advertencia de tamaño de bundle |
| `pytest` en el entorno local | No ejecutable: dependencia ausente |
| Visibilidad de Incendios/Hallazgos anteriores | Las rutas actuales redirigen a Mapa/Dashboard |
| Actualización de la web Docker | Imagen reconstruida y contenedor del frontend reiniciado correctamente |

## 12. Resultados

### 12.1. Funcionalidades desarrolladas

El código actual implementa el mapa, calendario, filtros y comparador requeridos por el reto. También incluye dashboard, metodología y servicios complementarios de eventos y riesgo. Su disponibilidad concreta depende de datos, geometrías y modelos instalados.

### 12.2. Resultados de la armonización

| Etapa registrada por el manifiesto | Registros |
| --- | ---: |
| Descargados | 178.121 |
| Normalizados | 178.121 |
| Excluidos por quedar fuera de Ecuador | 61.392 |
| Publicados | 116.729 |
| MODIS publicados | 20.382 |
| VIIRS publicados | 96.347 |

En esta ejecución del manifiesto se registran cero descartes adicionales por campos faltantes, coordenadas/fechas inválidas o duplicados. Es un resultado de esa ejecución, no una garantía para futuras descargas.

### 12.3. Resultados del análisis

Se identificaron diferencias de volumen por sensor y concentración temporal. El mayor mes agregado fue noviembre de 2024. Las tablas de la sección 8 pueden reproducirse sobre el archivo auditado; cambiar versión o filtros puede modificar su orden.

### 12.4. Demostración del prototipo

Un recorrido recomendado es seleccionar Loja, abrir noviembre de 2024, comparar MODIS con VIIRS, revisar días de mayor conteo y trasladar una fecha al mapa. La exportación permite contrastar la selección. Este recorrido es una guía de presentación, no una afirmación de pruebas de clic ejecutadas durante esta revisión documental.

### 12.5. Comparación con objetivos

| Objetivo del reto | Evidencia en el proyecto | Límite |
| --- | --- | --- |
| Unificar tiempo | UTC conservada y fecha local derivada | No recupera observaciones ausentes |
| Unificar área | Geometrías y filtros territoriales | Depende de precisión de límites |
| Unificar calidad | Categorías comunes y confianza original | No equivale a calibración entre sensores |
| Mostrar mapa y calendario | Páginas activas y API de calendario | La carga del mapa puede estar limitada |
| Reproducir agregados | CSV, manifiesto, exportación y script de auditoría | Requiere conservar la versión usada |
| Declarar límites | Metodología y notas de interpretación | No acredita validación en campo |

## 13. Impacto y aplicabilidad

### 13.1. Beneficios

La herramienta reúne registros heterogéneos en una consulta accesible, permite contrastar sensores y vincula cifras con procedencia. Su aporte es reducir barreras de exploración y mejorar la interpretación de datos térmicos.

### 13.2. Usuarios potenciales

Instituciones educativas, analistas ambientales, gobiernos territoriales e investigadores pueden emplearla para revisar patrones y preparar estudios más detallados. El público general dispone de una presentación simplificada.

### 13.3. Aplicabilidad territorial

La implementación se centra en Ecuador y contempla Galápagos. La interpretación debe adaptarse a fuentes térmicas, cobertura y características de cada territorio, evitando extrapolar un patrón nacional a todos los cantones.

### 13.4. Escalabilidad

Ampliar la solución exige nuevas geometrías, más productos y validación de zonas horarias. Un mayor volumen puede requerir almacenamiento indexado, agregados precomputados y carga geográfica por teselas o ventanas espaciales.

### 13.5. Mejoras futuras

Priorizar indicadores explícitos de disponibilidad de observación, validación con fuentes independientes, optimización del bundle y pruebas visuales repetibles. Las mejoras predictivas deben incorporar evaluación territorial, calibración y revisión de errores antes de atribuir uso operativo al modelo.

## 14. Limitaciones del proyecto

### 14.1. Datos MODIS

Su resolución nominal difiere de VIIRS y su confianza tiene otra representación. Mantener el score original es necesario, pero no elimina incertidumbre ni permite comparar cada punto uno a uno entre sensores.

### 14.2. Datos VIIRS

Su mayor detalle espacial puede producir más detecciones en una zona. La confianza categórica no debe traducirse a una puntuación numérica inventada. El plan local utiliza productos NOAA-20; no representa automáticamente todas las plataformas VIIRS.

### 14.3. Armonización

No se corrigen todas las diferencias de sensibilidad, pasada o algoritmo. La suma de registros no deduplica un mismo fenómeno entre sensores. La cobertura temporal calculada a partir de días con detecciones es actividad registrada, no necesariamente cobertura orbital efectiva.

### 14.4. Límites técnicos

La aplicación depende de servicios locales y artefactos. Las imágenes Docker requieren reconstrucción para reflejar cambios. El bundle frontend emite una advertencia de tamaño. Las métricas predictivas existentes no fueron regeneradas; las pruebas Python locales quedaron pendientes por falta de `pytest`.

## 15. Conclusiones

### 15.1. Cumplimiento de objetivos

La versión revisada proporciona las piezas de software del reto: esquema común, delimitación temporal y territorial, filtros, mapa, calendario y comparación por sensor. La integridad del CSV local y su concordancia con el manifiesto fueron verificadas.

### 15.2. Principales hallazgos

VIIRS concentra más registros que MODIS en el archivo auditado. Existen picos mensuales y diarios identificables, pero su interpretación exige considerar producto, territorio y cobertura. El proyecto facilita detectar estos patrones sin convertirlos directamente en área quemada.

### 15.3. Aportes del proyecto

FuegoClaro enlaza exploración visual y reproducibilidad: cada resultado puede asociarse a parámetros y a una versión del archivo. Su metodología hace explícitas diferencias que una comparación simple de puntos puede ocultar.

### 15.4. Recomendaciones

Presentar el mapa y calendario como evidencia central, adjuntar versión y filtros en las capturas, completar la verificación automatizada y conservar los artefactos usados. Revisar por separado cualquier afirmación sobre confirmación de incendios, riesgo o daños.

## 16. Transparencia y uso de inteligencia artificial

### 16.1. Herramientas utilizadas

En esta conversación se utilizó Codex para inspeccionar código, preparar documentación y ejecutar comprobaciones locales. No se dispone de un inventario verificado de todas las herramientas utilizadas por cada integrante durante el proyecto.

### 16.2. Finalidad

La asistencia se aplicó a desarrollo y documentación. Los conteos publicados en este informe se obtuvieron leyendo el CSV, no mediante generación de cifras por un modelo de lenguaje.

### 16.3. Modelos y servicios externos

El repositorio incluye modelos supervisados de riesgo y consumo de fuentes ambientales externas. Las métricas citadas proceden del artefacto de evaluación disponible y deben acompañarse de versión, horizonte y partición temporal.

### 16.4. Responsabilidad

El equipo debe revisar contenidos, interpretación científica, atribuciones y resultados antes de entregar el proyecto. Las salidas de modelos y herramientas de desarrollo requieren validación humana y no constituyen certificaciones de emergencia.

### 16.5. Créditos

Se reconoce a NASA FIRMS por los registros, a los proveedores de geometrías y cartografía y a las bibliotecas del proyecto. Los autores y licencias concretos deben conservarse conforme a los materiales redistribuidos. La licencia del repositorio debe definirse expresamente.

## 17. Referencias bibliográficas

Fuentes primarias consultadas el 15 de noviembre de 2026:

- NASA FIRMS. [Fire Map y explicación de detecciones](https://firms.modaps.eosdis.nasa.gov/map2/).
- NASA FIRMS. [Area API](https://firms.modaps.eosdis.nasa.gov/api/area).
- NASA FIRMS. [Disponibilidad de datos](https://firms.modaps.eosdis.nasa.gov/api/data_availability/).
- NASA FIRMS. [Active Fire Data](https://firms.modaps.eosdis.nasa.gov/content/active_fire/).
- NASA FIRMS Academy. [Uso de la API](https://firms.modaps.eosdis.nasa.gov/content/academy/data_api/firms_api_use.html).

Fuentes técnicas del proyecto:

- [Repositorio FuegoClaro](https://github.com/Jdquimbiulco/FuegoClaro), revisión `f149770`.
- [Modelo de datos](02-data-model.md), [Métodos científicos](03-scientific-methods.md) y [API](04-api.md).
- [Despliegue Docker](06-docker.md) y [Riesgo ML](07-ml-risk.md). Algunos documentos anteriores pueden describir fases previas; para rutas activas prevalece el código de la revisión indicada.
- `data/processed/manifest.json`, `data/processed/detections.csv` y `data/processed/ml/risk_model_metrics.json`.

## 18. Anexos

### Anexo A. Arquitectura

El diagrama de la sección 9.2 resume dependencias. El núcleo del reto puede ejecutarse con las detecciones y geometrías disponibles aunque falten artefactos de riesgo.

### Anexo B. Flujo de procesamiento

```text
Disponibilidad FIRMS → descarga por producto → esquema común
→ asignación provincial → hora local → validación y deduplicación
→ CSV y manifiesto → filtros de consulta → agregados
→ mapa / calendario / comparador / exportación
```

### Anexo C. Capturas de la aplicación

Material previo disponible en `docs/informe/capturas/`: `dashboard.png`, `mapa_actual.png`, `calendario.png`, `comparador.png` y `metodologia.png`. Se recomienda renovar las capturas desde la versión reconstruida y registrar fecha, periodo, sensor, territorio y perfil. No se modificaron esas imágenes ni el borrador LaTeX existente.

### Anexo D. Reproducción de resultados estadísticos

Desde la raíz `Hackaton/`, ejecutar:

```bash
python3 scripts/audit_report_dataset.py
```

El script es de solo lectura, usa la biblioteca estándar y compara número de filas, conteos por sensor y SHA-256 con el manifiesto. También imprime máximos mensuales, diarios y provincias. No descarga datos, no llama modelos y no modifica el CSV.

Huella verificada:

```text
0062887bb14293bf6d17a029880638b5f686d67b6e6d0e888fb581fa60eba6dc
```

### Anexo E. Repositorio y licencia

Repositorio: [Jdquimbiulco/FuegoClaro](https://github.com/Jdquimbiulco/FuegoClaro). No se encontró una licencia explícita en la raíz revisada; debe resolverse antes de anunciar permisos de reutilización del código.

### Anexo F. Demostración

Entorno local habitual: `http://localhost:5173`, con API en `http://localhost:8000/api/v1` y documentación interactiva en `http://localhost:8000/docs`. No se verificó una URL pública de despliegue; por ello no se presenta una dirección pública supuesta.

### Anexo G. Instalación y ejecución

Con Docker, desde la raíz del proyecto:

```bash
# Si se requiere volver a descargar datos, configurar primero backend/.env.
docker compose up -d --build
docker compose ps
```

En desarrollo local, con dependencias ya instaladas:

```bash
# Terminal 1
cd backend
.venv/bin/uvicorn app.main:app --reload --port 8000
```

```bash
# Terminal 2
cd frontend
npm run dev
```

Verificación:

```bash
npm --prefix frontend run build
backend/.venv/bin/python -m pytest -q
python3 scripts/audit_report_dataset.py
```

Si falta `pytest`, instalar las dependencias de desarrollo en el entorno Python antes de repetir la suite. Para resolver diferencias entre el código descargado y la interfaz servida, consultar [Actualización de la interfaz local](08-actualizacion-local.md).
