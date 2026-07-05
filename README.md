# Reflexión sobre el desarrollo de `log_analyzer.py`

**Actividad:** Análisis de logs en Python  
**IA utilizada:** Claude

## 1. ¿En qué me ayudó la IA?

La IA me ayudó a crear una primera versión del programa. Me dio la estructura del código, el uso de funciones, expresiones regulares para buscar la fecha y la severidad, además de usar `Counter` para contar los eventos.

También mostró una forma de validar fechas y manejar errores cuando el archivo no existe.

## 2. ¿Qué hice yo?

Aunque la IA generó una base, tuve que revisar el código y adaptarlo.

Algunas decisiones que tomé fueron:

- Contar como mal formateada una línea que no tuviera una fecha o una severidad válida.
- Mantener el programa funcionando aunque existieran líneas con errores.
- Aceptar severidades escritas en minúsculas convirtiéndolas a mayúsculas.
- Trabajar únicamente con el formato de fecha `YYYY-MM-DD`, porque era el que pedía la actividad.

## 3. Un problema que encontré

Al principio la IA solo revisaba que la fecha tuviera el formato correcto usando una expresión regular.

Por ejemplo, una fecha como:

```text
2025-13-40
```

era aceptada, aunque realmente no existe.

Después de hacer pruebas me di cuenta del problema y agregué una validación con `datetime.strptime()`, que verifica si la fecha es válida.

Con eso el programa pudo detectar correctamente las fechas incorrectas.

## 4. ¿Qué aprendí?

Esta actividad me ayudó a entender que la IA sirve como apoyo, pero no hace todo el trabajo.

Aprendí que es importante:

- Revisar el código antes de usarlo.
- Hacer pruebas con diferentes casos.
- Entender lo que hace cada parte del programa.
- No confiar solo porque el código ejecuta sin errores.

En general, la IA me permitió avanzar más rápido, pero fue necesario revisar y corregir algunos detalles para que el programa cumpliera con lo que pedía la actividad.

---

*Este documento acompaña el archivo `log_analyzer.py`.*
