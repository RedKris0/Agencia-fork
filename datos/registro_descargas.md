# Registro de descargas oficiales

Los archivos originales se guardan en `datos/crudos/` y no se suben al repositorio.

| Archivo local | Fuente | URL exacta | Fecha de descarga | Período | Observación |
|---|---|---|---|---|---|
| `db_31_0_text.zip` | O*NET (USDOL/ETA) | https://www.onetcenter.org/dl_files/database/db_31_0_text.zip | 2026-11-14 | Versión 31.0, agosto de 2026 | Base de texto con licencia CC BY 4.0 (https://www.onetcenter.org/license_db.html). Atribución: «con datos de O*NET 31.0 del U.S. Department of Labor, Employment and Training Administration (USDOL/ETA)». Alimenta `datos/cargar_onet_intereses.py` (perfil RIASEC por ocupación, escala OI). Títulos en inglés en este archivo; los títulos en español vienen de `spanish_taxonomy.zip`. |
| `spanish_taxonomy.zip` | O*NET (USDOL/ETA), Spanish Language Resources | https://www.onetcenter.org/dl_files/2019/spanish_taxonomy.zip | 2026-11-14 | Taxonomía O*NET-SOC 2019 (publicada en noviembre de 2020) | Títulos y descripciones en inglés y español para 1.016 ocupaciones. Licencia CC BY 4.0 (la página de licencia de la base cubre Spanish Language Resources). Alimenta `titulo_es` en `datos/cargar_onet_intereses.py`. Los 923 códigos del perfil RIASEC tienen título en español. |
| `01_BaseINDICES_Pregrado.xlsx` (eliminado) | INDICES Educación Superior, CNED | https://cned.cl/indices_New_~/bbdd/01_BaseINDICES_Pregrado.xlsx | 2026-11-03 | 2005-2026 | Eliminado de `datos/crudos/` el 2026-11-04. No usar hasta autorización escrita ([ADR 0009](../docs/decisiones/0009-fuente-de-oferta-academica.md)). |
| `Buscador_Empleabilidad_ingresos_2025_2026_SIES.xlsx` | SIES / Mi Futuro | https://mifuturo.cl/wp-content/uploads/2025/12/Buscador_Empleabilidad_ingresos_2025_2026_SIES.xlsx | 2026-11-03 | 2025-2026 | XLSX; base más reciente publicada para el buscador. |
| `Metodologia-Buscador-Empleabilidad-e-Ingresos_2025-2026.pdf` | SIES / Mi Futuro | https://mifuturo.cl/wp-content/uploads/2025/12/Metodologia-Buscador-Empleabilidad-e-Ingresos_2025-2026.pdf | 2026-11-04 | 2025-2026 | Define los indicadores, períodos, agrupaciones y mínimos de casos usados por `datos/cargar_empleabilidad.py`. |
| `Metodologia-Estadisticas-por-Carrera_2025-2026.pdf` | SIES / Mi Futuro | https://mifuturo.cl/wp-content/uploads/2025/12/Metodologia-Estadisticas-por-Carrera_2025-2026.pdf | 2026-11-04 | 2025-2026 | Metodología complementaria por carrera genérica y tipo de institución. |
| `Oferta_Academica_2026_SIES_05_06_2026_WEB_E.xlsx` | SIES / Mi Futuro | https://www.mifuturo.cl/wp-content/uploads/2026/06/Oferta_Academica_2026_SIES_05_06_2026_WEB_E.xlsx | 2026-11-20 | Oferta 2026 | Hoja `in`, duración formal en «Duración Estudios». Consultado para N1; este archivo se comparte como insumo de N2. |
| `Glosario_Oferta_Academica_2010_al_2026_SIES_WEB_EE-1.pdf` | SIES / Mi Futuro | https://www.mifuturo.cl/wp-content/uploads/2026/06/Glosario_Oferta_Academica_2010_al_2026_SIES_WEB_EE-1.pdf | 2026-11-20 | Oferta 2010–2026 | Define «Duración Estudios», «Duración Titulación» y «Duración Total». |
| `Matricula-Ed-Superior-2026.rar` | Datos Abiertos Mineduc | https://datosabiertos.mineduc.cl/wp-content/uploads/2026/09/Matricula-Ed-Superior-2026.rar | 2026-11-04 | 2026 | Conjunto “Matrícula en educación superior”. El CSV trae `valor_arancel` y `valor_matricula`; no trae vacantes. La matrícula por carrera no viene agregada: puede calcularse contando registros por `codigo_unico` o carrera, con una regla de agregación documentada. Contiene registros por estudiante: C5 debe descartar identificadores y atributos personales y cargar solo datos agregados de instituciones y programas. |
| `2027-26-09-24-oferta-definitiva-carreras-p2027.pdf` | DEMRE / Acceso Mineduc | https://demre.cl/publicaciones/pdf/2027-26-09-24-oferta-definitiva-carreras-p2027.pdf | 2026-11-03 | Admisión 2027 | Solo PDF; requiere revisión manual adicional al extraer ponderaciones y vacantes. Reconfirmado el 2026-11-10 con la misma URL (se usa para las carreras nuevas de 2027). Descargado de nuevo el 2026-11-24 (9.480.769 bytes, SHA-256 `cb272c0b…f42d4b355`) a `datos/crudos/demre/` para leer el índice de universidades: tildes de los nombres de instituciones. |
| `PROCESO-DE-ADMISIÓN-2026-POSTULACIÓN-19-01-2026T11-16-18.rar` | Datos abiertos DEMRE | https://portal-transparencia.demre.cl/portal-base-datos | 2026-11-03 | Admisión 2026 | RAR “Estadísticas de Selección”; el portal genera una URL firmada temporal, por eso se registra la página estable y el nombre exacto. Informa el promedio de pruebas obligatorias del último seleccionado, no el puntaje ponderado del último matriculado. |
| `Matricula_2007_2026_WEB_10_07_2026.zip` (contiene un RAR y dentro un CSV) | SIES / Mi Futuro | https://www.mifuturo.cl/wp-content/uploads/2026/07/Matricula_2007_2026_WEB_10_07_2026.zip (enlace de «Base Matrícula Histórica 2007 – 2026», página https://www.mifuturo.cl/bases-de-datos-de-matriculados/) | 2026-11-10 | 2007-2026 | Archivo agregado por año, institución, sede y carrera; no trae datos por estudiante. La página pide inicio de sesión; el archivo se bajó directo, sin cuenta. Alimenta `datos/pronosticos/nombres_celdas.py` y reproduce la validación de `datos/pronosticos/entrada_carrera_sede.py` (11,9 %). Términos de uso: revisados legalmente el 2026-11-10 y confirmados por el líder. No se guarda en el repositorio. |

## Pendiente de fuente

No se encontró una base oficial del DEMRE que publique literalmente el “puntaje de corte del último matriculado” para la Admisión 2026. La base descargada usa otra definición: promedio de pruebas obligatorias del último seleccionado. No se debe mostrar como puntaje de corte ni mezclar ambos indicadores sin confirmación del líder y una fuente oficial equivalente.

## Revisión de cobertura

Revisado el 2026-11-06: el registro incluye todos los archivos oficiales conservados en `datos/crudos/` y el archivo de INDICES eliminado por sus restricciones de uso. Los archivos usados por los cargadores actuales quedan cubiertos así:

| Proceso | Archivo de datos | Documento metodológico |
|---|---|---|
| Oferta académica (`datos/cargar_oferta.py`) | `Matricula-Ed-Superior-2026.rar` | Diccionario incluido dentro del RAR |
| Empleabilidad e ingresos (`datos/cargar_empleabilidad.py`) | `Buscador_Empleabilidad_ingresos_2025_2026_SIES.xlsx` | `Metodologia-Buscador-Empleabilidad-e-Ingresos_2025-2026.pdf` |
| Comparaciones de empleabilidad N1 (`datos/comparar_empleabilidad.py`) | `datos/procesados/empleabilidad.csv`, generado con el XLSX del Buscador registrado el 2026-11-03 (PR #40 y #45) | Misma metodología; el cálculo y la clasificación de área están descritos en el [diccionario](../docs/datos/diccionario.md#comparaciones-de-empleabilidad-n1) |
| Ponderaciones y vacantes (`datos/cargar_demre.py`) | `2027-26-09-24-oferta-definitiva-carreras-p2027.pdf` | El mismo PDF oficial contiene las definiciones y tablas |
| Tildes de los nombres de universidades (`datos/extraer_universidades_demre.py`, luego `datos/generar_tildes.py`) | El mismo PDF (índice, página 2) | No aplica: solo se leen los nombres |
| Estadísticas de selección 2026 | `PROCESO-DE-ADMISIÓN-2026-POSTULACIÓN-19-01-2026T11-16-18.rar` | Portal de Datos Abiertos DEMRE |

`Metodologia-Estadisticas-por-Carrera_2025-2026.pdf` se conserva como respaldo complementario del SIES, aunque ningún cargador lo usa directamente.

Para repetir la muestra N2 desde la raíz del repositorio:

```sh
python datos/verificar_oferta_sies.py datos/crudos/Oferta_Academica_2026_SIES_05_06_2026_WEB_E.xlsx --fecha-descarga 2026-11-20
```

El script toma diez códigos únicos al azar, con semilla fija, entre las variantes de pregrado con al menos un cupo informado, ambas columnas de cupos numéricas y arancel positivo en pesos o UF. La salida `datos/procesados/muestra_oferta_sies_2026.csv` indica la fila exacta del XLSX, el código, la sede, la jornada, ambos semestres, el monto y su moneda original. Se lee el XLSX original sin modificarlo.

## Huella completa de cada original

Antes de procesar una descarga nueva, calcula su SHA-256 sin modificarla:

```sh
python datos/huella_archivo.py datos/crudos/archivo-oficial.xlsx
```

La salida JSON contiene el nombre, los bytes y los 64 caracteres de la huella. Copia esos valores en la observación de la fila correspondiente, junto a la URL, fecha y período. No abrevies la huella: una cadena con puntos suspensivos no permite comprobar el original.

Antes de repetir una carga, compara el archivo con la huella registrada:

```sh
python datos/huella_archivo.py datos/crudos/archivo-oficial.xlsx --esperado HUELLA_SHA256_COMPLETA
```

Sustituye `HUELLA_SHA256_COMPLETA` por los 64 caracteres del registro. El comando termina con código 0 si coincide, 1 si difiere y 2 si la huella es inválida o no puede leer el archivo. Si falla, no ejecutes el cargador. No descarga archivos, no envía su contenido y no modifica originales ni este registro.

Las descargas históricas sin huella siguen pendientes de comprobar con sus originales. Una descarga nueva no acredita que su contenido sea idéntico al que se usó antes; no se reconstruyen huellas a partir de nombres o fragmentos. Esta herramienta no impone todavía el control dentro de todos los cargadores.
