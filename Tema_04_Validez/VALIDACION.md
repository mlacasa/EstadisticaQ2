# Validación y mantenimiento · Tema 4

Versión 2026-10-23-v1 · 23/10/2026.

## Ejecución y comprobaciones

Notebook ejecutado de principio a fin en un kernel local nuevo: **13 celdas de código**, incluidas ampliación y exportación, sin salidas de error. Entorno: Windows, Python 3.14.6, NumPy 2.5.1, pandas 2.3.3 y scikit-learn 1.9.0. Versiones conservadas en `recursos_tema4_20261023/entorno.json`.

**No se ha ejecutado en una sesión remota de Google Colab.** El cuaderno es autónomo, usa bibliotecas habituales de Colab, CPU y datos generados internamente; no requiere rutas locales, cuentas de servicios, API ni descargas. Se verificó el formato de notebook y se incluyen instrucciones para abrir una copia en Colab. La interfaz de Gemini se documentó a partir de la ayuda oficial; no se automatizó ni se ejecutaron prompts con una cuenta de alumno.

Comprobaciones incluidas en el notebook y contrastadas independientemente desde los CSV:

- Matriz original 37/18/19/80, denominadores y F1.
- Recuentos, 1.200 pacientes únicos, grupos disjuntos 600/300/300 y ausencia de faltantes.
- Reproducción determinista de las dos simulaciones al volver a ejecutarlas.
- Elección del umbral solo en selección y monotonía de FP/FN al modificar cortes.
- Youden 0 con todos negativos y VN correctos; posibilidad de J=-1 y VPP indefinido cuando no hay positivos.
- AUC calculada también mediante todos los pares enfermo/no enfermo, sin reutilizar la función del notebook.
- IC de Wilson contrastados con una segunda implementación; relación de Bayes entre escenarios y RV.
- RR calculado desde los eventos y tamaños de cada grupo; identidad de ordenación A/B en pronóstico.
- Huellas de los recursos, correspondencia de salidas con la guía y revisión de márgenes, figuras y enlaces locales.

Resultados de referencia: evaluación diagnóstica N=300, VP=65, FN=12, FP=83, VN=140; umbral 40,56772203205472 puntos. Sensibilidad 0,844, especificidad 0,628, AUC 0,829. Estos valores describen la simulación, no una prueba validada. Las cifras e intervalos completos están en `resultados.json`.

## Guía PDF

22 páginas, cinco figuras calculadas y vectoriales. Generada desde el notebook ejecutado con Pandoc y XeLaTeX, sin recalcular datos o resultados. Se revisaron todas las páginas en una vista de conjunto y páginas de tablas/figuras a mayor resolución. Compilación sin desbordamientos, caracteres ausentes ni advertencias de LaTeX. La guía es un complemento del PDF teórico original; este último y sus imágenes permanecen conservados en la carpeta docente.

## Mantener esta entrega

Para el docente: modificar el notebook, ejecutarlo desde un kernel nuevo, guardar salidas y regenerar la guía con `python generar_guia.py`. Este script necesita nbformat, Pandoc y XeLaTeX en el equipo de mantenimiento; el alumno no tiene que instalarlos. La fuente Markdown y LaTeX de la guía se entrega junto al PDF. Las fuentes derivadas se regeneran: las correcciones permanentes deben hacerse en el notebook.

Comprobar después recuentos, particiones, intervalos, huellas, textos numéricos, enlaces y páginas. Si cambia la simulación o el método, crear una versión nueva y regenerar todas las tablas y figuras. Conservar una copia recuperable antes de modificar. El script local de comprobación y el diagnóstico están en `Revision/tema4_20261023/` del proyecto docente.

Las diferencias pequeñas entre versiones de bibliotecas son posibles, especialmente en modelos. La validación se limita a esta entrega; no certifica otros temas ni todos los materiales previos del repositorio.
