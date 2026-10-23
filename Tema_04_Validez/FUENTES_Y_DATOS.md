# Fuentes, datos y alcance

Versión 2026-10-23-v1. Material docente; no constituye una herramienta de decisión asistencial.

## Caso agregado del manual

B01–B02 reproducen exclusivamente VP=37, FN=18, FP=19 y VN=80 del PDF proporcionado, edición septiembre de 2026, apartados internos 3.2.6, 3.6 y 3.7. No se descargó Pima ni se reconstruyeron sus pacientes o modelos. Los vectores binarios internos solo representan esos recuentos; no contienen variables individuales originales. Los IC95 % de Wilson ilustran incertidumbre bajo independencia y no acreditan el diseño del ejemplo.

## Casos nuevos simulados

Los diccionarios completos y contratos figuran en B04 y B08. Todos los registros son ficticios. Los archivos CSV exportados se incluyen para inspección; el notebook no depende de ellos ni los descarga.

- **Diagnóstico:** 1.200 adultos ficticios con sospecha de infección bacteriana. Evento presente en el episodio, índice didáctico 0–100 puntos y edad en años. Referencia idealizada disponible para todos, no informada por la prueba. Semilla 410; generación y límites explícitos en B04 y en la preparación. Sin faltantes ni exclusiones. Desarrollo 600, selección 300 y evaluación 300, separación estratificada con semillas 411 y 412. Regla positiva: índice ≥ corte; Youden se maximiza solo en selección y los empates se resuelven con el mayor corte finito. La comparación secundaria usa los mismos grupos, edad e índice; no es validación externa.
- **Pronóstico:** 1.000 adultos ficticios al alta. Evento: reingreso no programado en 30 días. Edad en años, ingreso previo 0/1 y riesgos A/B. Semilla 420; seguimiento completo y sin muertes competidoras por construcción. Sin faltantes ni exclusiones. RR no ajustado, referencia sin ingreso previo; IC95 % log-Wald y diferencia absoluta descriptiva. A usa la regla generadora conocida; B eleva log-odds sin alterar el orden. No se entrenaron estos dos modelos con los desenlaces. El notebook explica esta demostración idealizada.

El caso principal diagnóstico está predefinido. Los escenarios de prevalencia, comparación de modelos y calibración son secundarios, identificados antes del análisis; no se seleccionaron por significación. Las simulaciones no demuestran eficacia ni propiedades de una prueba existente.

## Recursos y procedencia

`recursos_tema4_20261023/` contiene datos, tablas CSV UTF-8 con precisión completa, figuras PDF vectoriales/PNG, cifras narrativas en `resultados.json`, versiones en `entorno.json` y un manifiesto con hashes SHA-256, bloque, método, semillas, evento, referencia e intervalos. La población de cada resultado se identifica en el bloque y en el contrato de particiones; B05–B06 usan selección, B07 y B10 evaluación. El redondeo de presentación es a tres decimales; los cortes se aplican con su precisión completa. El IC de AUC usa 1.000 réplicas de bootstrap estratificado (semillas 431/441), sin repetir entrenamiento ni selección del corte. F1, J y sensibilidad/especificidad de B10 se presentan como descripciones puntuales; no hay prueba pareada de superioridad.

El PDF asociado se genera a partir del notebook ejecutado y sus figuras, sin una segunda simulación. No se reproduce ninguna figura de artículos. La fuente del PDF teórico original se conserva en la carpeta docente; no se ha reescrito ni recompilado en esta tarea.

## Publicaciones verificadas y uso docente

### Diagnóstico: ADJUST-PE

Righini M et al. *Age-adjusted D-dimer cutoff levels to rule out pulmonary embolism: the ADJUST-PE study*. JAMA. 2014;311(11):1117–1124. [DOI 10.1001/jama.2014.2135](https://doi.org/10.1001/jama.2014.2135); [resumen](https://pubmed.ncbi.nlm.nih.gov/24643601/).

- Diseño/población: estudio prospectivo de manejo diagnóstico, sospecha de embolia pulmonar.
- Desenlace: fallos de estrategia, eventos tromboembólicos adjudicados durante tres meses tras resultado negativo y ausencia de anticoagulación.
- Recurso: resumen; se leyó la definición del desenlace y el resultado de 1/331, 0,3 %, IC95 % 0,1–1,7 % en el subgrupo especificado en B11.
- Pregunta: ¿por qué la tasa de fallo no es automáticamente 1 − sensibilidad?
- Orientación: su denominador es un subgrupo con estrategia negativa, no todos los enfermos de una matriz transversal.
- Límite: solo resumen consultado; no se verificaron protocolo íntegro ni suplementos. Texto completo no utilizado, datos individuales no descargados, figuras no reproducidas. Lectura metodológica histórica, no recomendación asistencial.

### Pronóstico: 4C Mortality Score

Knight SR et al. *Risk stratification of patients admitted to hospital with covid-19 using the ISARIC WHO Clinical Characterisation Protocol: development and validation of the 4C Mortality Score*. BMJ. 2020;370:m3339. [DOI y texto completo](https://www.bmj.com/content/370/bmj.m3339); [corrección BMJ 2020;371:m4334](https://www.bmj.com/content/371/bmj.m4334).

- Diseño/población: cohortes de adultos hospitalizados por covid-19; desarrollo y validación temporal.
- Desenlace: mortalidad intrahospitalaria, diferente del reingreso de nuestro caso simulado.
- Recurso: texto completo, figura 2 (calibración) y corrección, que precisa pie de figura, corte de urea y unidades de proteína C reactiva.
- Pregunta: ¿por qué discriminación y calibración requieren revisión en otro contexto?
- Orientación: ordenación y concordancia de probabilidades son propiedades distintas; pueden variar con población y momento.
- Límite: validez temporal no garantiza transportabilidad actual. Datos individuales no descargados; no se reconstruye el score ni se reutilizan figuras. La corrección está bajo CC BY 4.0; no se necesita permiso de reproducción de figuras al limitar el material a enlaces y síntesis propia.

### Método y entorno

- Bossuyt PM et al. *STARD 2015: An Updated List of Essential Items for Reporting Diagnostic Accuracy Studies*. BMJ 2015;351:h5527. [DOI](https://doi.org/10.1136/bmj.h5527); [EQUATOR](https://www.equator-network.org/reporting-guidelines/stard/). Fuente para orientar descripción de prueba índice, referencia, participantes y flujo. Se comprobó la ficha de EQUATOR; el acceso directo de BMJ devolvió 403. Es una guía de comunicación, no un estudio de pacientes ni una herramienta de valoración de sesgo.
- [scikit-learn: selección del umbral](https://scikit-learn.org/stable/modules/classification_threshold.html). Separación de entrenamiento, selección y evaluación.
- [Colab: preguntas frecuentes oficiales](https://research.google.com/colaboratory/faq.html). Abrir/subir notebooks, conservar archivos y disponibilidad de Gemini.

Consulta de fuentes: 23/10/2026. Todas las preguntas tienen orientación en el cuaderno; no es obligatorio acceder a artículos ni utilizar Gemini para completar los cálculos.
