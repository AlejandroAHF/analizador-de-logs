# Evidencia de pruebas: `log_analyzer.py`

**Archivos usados:** `log_bien_formado.txt` y `log_con_errores.txt`

En este documento explico las pruebas que hice para comprobar que el programa funcionara correctamente.

---

# 1. Prueba con un archivo bien formado

## Contenido

```text
[INFO] 2025-01-10 User logged in
[WARNING] 2025-01-10 Disk space below 20%
[ERROR] 2025-01-11 Failed to connect to database
[INFO] 2025-01-11 User logged out
[ERROR] 2025-01-12 Payment gateway timeout
[WARNING] 2025-01-12 High memory usage detected
[INFO] 2025-01-13 Scheduled backup completed
```

Todas las líneas tienen una severidad válida y una fecha correcta, por lo que esperaba que no hubiera errores.

### Resultado esperado

- Total de eventos: 7
- INFO: 3
- WARNING: 2
- ERROR: 2
- Líneas mal formadas: 0

### Resultado obtenido

El programa mostró exactamente esos resultados, así que esta prueba fue correcta.

**Conclusión:** El programa funciona bien cuando el archivo tiene el formato correcto.

---

# 2. Prueba con un archivo que tiene errores

## Contenido

```text
[INFO] 2025-01-10 User logged in
[WARNING] Invalid password attempt
[ERROR] 2025-13-40 Failed to connect to database
[info] 2025-01-11 User logged out
[ERROR] Payment gateway timeout
random line without any format
[WARNING] 2025-02-30 Disk cleanup started
[DEBUG] 2025-01-14 Unknown severity level test
```

En este archivo agregué diferentes errores para ver cómo respondía el programa.

Los casos que probé fueron:

- Líneas sin fecha.
- Fechas que no existen.
- Una severidad escrita en minúsculas.
- Una línea sin formato.
- Una severidad no permitida (`DEBUG`).

### Resultado esperado

Esperaba que el programa detectara las líneas con errores y contara correctamente las válidas.

En total esperaba:

- 8 eventos.
- 6 líneas mal formadas.

### Resultado obtenido

El programa detectó correctamente las líneas con problemas. También reconoció `[info]` como `INFO` y marcó las fechas inválidas y la severidad `DEBUG`.

**Conclusión:** El programa respondió como esperaba y logró identificar los errores del archivo.

---

# Resumen

| Archivo | Total de líneas | Errores encontrados |
|----------|----------------:|--------------------:|
| `log_bien_formado.txt` | 7 | 0 |
| `log_con_errores.txt` | 8 | 6 |

En general, las pruebas me ayudaron a comprobar que el programa funciona tanto con archivos correctos como con archivos que contienen errores. También pude verificar que identifica fechas inválidas, líneas incompletas y severidades que no están permitidas.

---
*Este documento forma parte de la evidencia de pruebas del proyecto `log_analyzer.py`.*
