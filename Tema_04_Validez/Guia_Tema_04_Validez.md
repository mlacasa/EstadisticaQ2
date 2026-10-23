---
title: "Tema 4 · Validez diagnóstica y factores pronósticos"
subtitle: "Guía de aprendizaje del notebook · Colab y Gemini"
author: "Dr. Marcos Lacasa-Cazcarra"
date: "23 de octubre de 2026 · Versión 2026-10-23-v1"
lang: es-ES
documentclass: article
fontsize: 11pt
geometry: [a4paper, margin=2.2cm]
mainfont: TeX Gyre Pagella
sansfont: TeX Gyre Heros
monofont: Latin Modern Mono
colorlinks: true
linkcolor: NavyBlue
urlcolor: NavyBlue
toc: true
toc-depth: 2
header-includes:
  - \usepackage[dvipsnames]{xcolor}
  - \usepackage{fancyhdr}
  - \usepackage{float}
  - \pagestyle{fancy}
  - \fancyhf{}
  - \fancyhead[L]{\small Tema 4 · Guía de aprendizaje}
  - \fancyhead[R]{\small Bioestadística · Q2}
  - \fancyfoot[C]{\thepage}
  - \setlength{\headheight}{15pt}
  - \setlength{\emergencystretch}{3em}
  - \floatplacement{figure}{H}
---

\newpage


[Abrir la práctica en Colab](https://colab.research.google.com/github/mlacasa/EstadisticaQ2/blob/main/Tema_04_Validez/Tema_04_Validez_Diagnostico_Pronostico_Colab.ipynb)

##  Orientarse

Una prueba positiva no equivale siempre a enfermedad. Un modelo que ordena bien a los pacientes tampoco tiene por qué calcular bien su riesgo. Aprenderás a distinguir estas situaciones y a comunicar lo que realmente permiten concluir los datos.

**Destinatarios:** facultativos hospitalarios sin conocimientos de Python. Solo necesitas interpretar proporciones: 20 de 100 equivale al 20 %. **Duración:** dos sesiones de 60–75 minutos; B10 añade unos 20 minutos opcionales.

Al terminar podrás leer una matriz de confusión; distinguir sensibilidad, especificidad y valores predictivos; explicar la prevalencia y las razones de verosimilitud; leer ROC, AUC y Youden; separar selección de umbral y evaluación; y distinguir asociación pronóstica, discriminación y calibración.

**Recorrido:** sesión 1, B00–B05; sesión 2, B06–B09 y B11–B12. B10 es una ampliación: puedes ejecutar su celda sin estudiar los detalles. La guía PDF muestra los mismos resultados sin código.

### Primera vez en Colab

Colab permite ejecutar este cuaderno en el navegador. Un **notebook o cuaderno** reúne explicaciones, instrucciones de cálculo y resultados. Una **celda de texto** contiene lo que estás leyendo; una **celda de código** realiza cálculos al pulsar el triángulo . Ejecutar significa pedir que se realicen esas instrucciones.

1. Abre el enlace de Colab. Si recibiste el archivo, usa **Archivo → Subir cuaderno**.
2. Elige **Archivo → Guardar una copia en Drive** y trabaja en tu copia.
3. Usa un entorno Python con CPU, sin acelerador. Pulsa  en B00 y espera el mensaje.
4. Continúa de arriba abajo, incluida la preparación. **Entorno de ejecución → Ejecutar todas** permite comprobar todo el cuaderno, pero para aprender conviene detenerse en las preguntas.
5. Para responder, haz doble clic en la celda de texto «Tu respuesta», sustituye los puntos suspensivos y pulsa fuera de ella. No edites el código.
6. Guarda al terminar. Puedes descargar tu copia en **Archivo → Descargar → Descargar .ipynb**.

Si aparece un error, reinicia la sesión desde el menú Entorno de ejecución y ejecuta desde el principio. Reiniciar borra los cálculos en memoria, no las respuestas guardadas. Si persiste, comunica el bloque que falla; no necesitas reparar el código. Los nombres de los menús pueden variar con el idioma o la versión.

**Ayudas:**  Orientarse ·  Pregunta ·  Ejecutar ·  Interpretar ·  Responder ·  Pedir ayuda ·  Ampliar. Las funciones largas están plegadas cuando la interfaz lo permite.

### Correspondencia con el PDF de teoría

El archivo facilitado se llama Tema 4, pero su portada y apartados todavía dicen Tema 3. Aquí usamos **Tema 4**. Busca estos títulos en el PDF original; las cifras de los casos nuevos no sustituyen a las de Pima.

| Bloques | Apartados del PDF original | Qué practicarás |
|---|---|---|
| B01–B02 | 3.1–3.7, matriz y ratios | Los mismos recuentos 37, 18, 19 y 80 |
| B03 | 3.5, dependencia de la prevalencia | Valores predictivos y ampliación con verosimilitudes |
| B04–B07 | 3.9–3.14, ROC y Youden | Nuevo caso simulado, umbrales y evaluación separada |
| B08–B09 | Desarrollo del componente pronóstico del título | Nuevo caso a 30 días y calibración |
| B10 | 3.8 y 3.15, comparación de modelos | Comparación secundaria en la nueva simulación |
| B11–B12 | Lectura y síntesis | Artículos, Gemini e informe final |

Se conserva el PDF original con todas sus imágenes. Esta guía asociada precisa tres puntos: FP/FN y errores de contraste son una analogía; Youden puede ser negativo y J=0 no significa cero aciertos; un F1 alto no demuestra utilidad clínica.

## B00 ·  Mi primera ejecución

Pulsa el triángulo de la siguiente celda. Solo aparecerá un mensaje; después ejecuta también la preparación.

###  Preparación automática

Ejecuta una vez esta celda y espera «Preparación terminada». Los datos se crean dentro del cuaderno mediante reglas fijas: no necesitas subir CSV, instalar programas, conectar Drive ni introducir claves. El acceso a Colab requiere conexión a Internet; los cálculos no descargan datos externos.

\newpage

## B01 ·  ¿Qué errores esconde una exactitud del 76 %?

**Pregunta clínica.** En el ejemplo de diabetes del PDF, ¿cuántas pacientes con enfermedad quedan sin detectar?

**Situación.** Usamos únicamente los recuentos agregados del ejemplo: 154 observaciones, 55 positivas y 99 negativas según la referencia. Es un ejercicio aritmético tomado del manual, no una nueva ejecución de la base Pima ni una validación del clasificador original. El PDF no aporta los registros y la partición necesarios para reproducir su entrenamiento.

Una **prueba índice** es la que evaluamos. El **estándar de referencia** es el procedimiento con el que se establece si la enfermedad está presente. Debemos conocer su calidad: llamarlo referencia no lo hace infalible.

**Evento positivo:** diabetes presente según la etiqueta del ejemplo (1). Una predicción positiva significa que la prueba la señala. VP y VN son verdaderos positivos y negativos; FP y FN son falsos positivos y negativos. Aquí las filas son la referencia y las columnas la prueba: lee las etiquetas, porque otros programas pueden invertirlas.

**Antes de ejecutar.** Predice en qué casilla estarán las pacientes con diabetes que la prueba no detecta.

**Ejecutar.** Verás una tabla y un esquema con los cuatro recuentos. **Dónde mirar:** fila «Enfermedad presente», columna «Prueba negativa».

### Resultado de la ejecución verificada

| Referencia | Prueba positiva | Prueba negativa |
| --- | --- | --- |
| Enfermedad presente (1) | 37 | 18 |
| Enfermedad ausente (0) | 19 | 80 |

**Lectura:** hay 18 falsos negativos entre 55 pacientes con diabetes. La exactitud total no nos dice por sí sola cuántas enfermas quedan sin detectar.

![Cuatro recuentos del ejemplo de diabetes del manual. Filas: referencia; columnas: prueba. Las etiquetas identifican cada casilla sin depender del color.](recursos_tema4_20261023/B01_matriz.pdf){width=95%}

###  Tu respuesta · B01

Describe qué representa 19 y qué representa 18. ¿Son errores clínicamente intercambiables?

**Escribe aquí:** …

Consulta la orientación B01 al final después de intentarlo.

## B02 ·  ¿Sensibilidad o probabilidad de estar enferma tras un positivo?

**Idea.** La sensibilidad empieza por quienes tienen enfermedad; el valor predictivo positivo empieza por quienes obtuvieron una prueba positiva. El denominador cambia la pregunta.

| Medida | Pregunta que responde |
|---|---|
| Sensibilidad | Entre las pacientes con enfermedad, ¿a cuántas detecta? |
| Especificidad | Entre las pacientes sin enfermedad, ¿a cuántas clasifica negativas? |
| Valor predictivo positivo (VPP; precision en inglés) | Entre los positivos de la prueba, ¿cuántas tienen enfermedad? |
| Valor predictivo negativo (VPN) | Entre los negativos de la prueba, ¿cuántas no tienen enfermedad? |
| Exactitud (accuracy) | Entre todas las pacientes, ¿cuántas clasifica correctamente? |

No confundas *precision* de clasificación, que es VPP, con la precisión estadística de una estimación, que expresamos mediante un intervalo.

El **intervalo de confianza del 95 % (IC95 %)** expresa incertidumbre de muestreo. Un procedimiento que genera esos intervalos cubriría el valor poblacional en aproximadamente el 95 % de repeticiones bajo sus condiciones. No contiene al 95 % de los pacientes ni corrige sesgos del estudio. Aquí usamos intervalos de Wilson para proporciones, suponiendo observaciones independientes; la validez del diseño original no puede comprobarse con estos recuentos.

**Antes de ejecutar.** ¿El denominador de sensibilidad será 55 o 56? **Ejecutar:** aparecerán medidas e intervalos. Lee primero los numeradores y denominadores; después compara sensibilidad con VPP.

**Ampliación conceptual.** F1 resume sensibilidad y VPP mediante su media armónica; no utiliza VN y no incorpora directamente daños clínicos. Youden es sensibilidad + especificidad − 1. La tasa de FP es 1 − especificidad; la de FN es 1 − sensibilidad. La analogía FP/error tipo I y FN/error tipo II ayuda a distinguir fallos, pero estas tasas observadas no son automáticamente el alfa fijado para un contraste ni un p-valor.

### Resultado de la ejecución verificada

| Medida | Numerador / denominador | Valor | IC95% inferior | IC95% superior |
| --- | --- | --- | --- | --- |
| Sensibilidad | 37/55 | 0.673 | 0.541 | 0.782 |
| Especificidad | 80/99 | 0.808 | 0.720 | 0.874 |
| VPP | 37/56 | 0.661 | 0.530 | 0.771 |
| VPN | 80/98 | 0.816 | 0.728 | 0.881 |
| Exactitud | 117/154 | 0.760 | 0.686 | 0.820 |

| F1 | Youden | Tasa FP | Tasa FN |
| --- | --- | --- | --- |
| 0.667 | 0.481 | 0.192 | 0.327 |

**Interpretación:** la sensibilidad es 67.3% (37/55), mientras que el VPP es 66.1% (37/56). Se responde a preguntas distintas aunque las cifras sean parecidas.

###  Tu respuesta · B02

Redacta una frase con sensibilidad e IC95 %. Corrige: «La sensibilidad es la probabilidad de diabetes si la prueba sale positiva».

**Escribe aquí:** …

Consulta la orientación B02 al final después de intentarlo.

## B03 ·  ¿Por qué cambia el significado de un positivo entre consultas?

**Situación.** Imagina aplicar una prueba con la sensibilidad y especificidad anteriores en poblaciones con prevalencia del 5 %, 20 % y 50 %. **Prevalencia** es la proporción con enfermedad en la población evaluada. Suponemos, solo para este ejercicio, que sensibilidad y especificidad se mantienen constantes.

**Idea.** Si casi nadie tiene enfermedad, incluso una fracción pequeña de falsos positivos entre muchas personas sin enfermedad puede superar a los verdaderos positivos. No basta con trasladar el VPP de un estudio a otro hospital.

Las **razones de verosimilitud (RV; likelihood ratios)** resumen cuánto cambia la información diagnóstica: RV+ = sensibilidad / (1 − especificidad); RV− = (1 − sensibilidad) / especificidad. Una RV+ mayor de 1 aumenta las odds previas; una RV− menor de 1 las reduce. Las *odds* son probabilidad / (1 − probabilidad); no son la probabilidad misma. La probabilidad previa individual exige contexto clínico; no siempre coincide con la prevalencia global.

**Antes de ejecutar.** ¿Con menos enfermedad esperas más o menos VPP? **Ejecutar:** verás valores predictivos, RV y un gráfico. La columna «Enfermedad tras negativo» es 1 − VPN, no VPN.

**Dónde mirar.** Sigue la línea VPP cuando aumenta la prevalencia. Las cifras son escenarios calculados, no nuevas muestras ni estimaciones con incertidumbre propagada. En la práctica, el espectro de pacientes y los métodos también pueden cambiar sensibilidad y especificidad.

### Resultado de la ejecución verificada

| Prevalencia | VPP | VPN | Enfermedad tras negativo |
| --- | --- | --- | --- |
| 0.050 | 0.156 | 0.979 | 0.021 |
| 0.200 | 0.467 | 0.908 | 0.092 |
| 0.500 | 0.778 | 0.712 | 0.288 |

| RV positiva | RV negativa |
| --- | --- |
| 3.505 | 0.405 |

**Lectura con probabilidad previa del 20 %:** un positivo lleva a 46.7% y un negativo deja 9.2% de probabilidad de enfermedad. Una prueba negativa no la convierte en cero.

![Escenarios teóricos: sensibilidad y especificidad constantes, iguales a las del ejemplo del manual. El eje vertical muestra porcentajes, no proporciones. No se propaga incertidumbre.](recursos_tema4_20261023/B03_prevalencia.pdf){width=95%}

###  Tu respuesta · B03

Compara VPP con prevalencia del 5 % y del 50 %. ¿Por qué no puedes usar el VPP del hospital de referencia sin estudiar tu población?

**Escribe aquí:** …

Consulta la orientación B03 al final después de intentarlo.

\newpage

## B04 ·  ¿Cómo estudiar una nueva prueba sin conocer de antemano el resultado?

**Pregunta principal predefinida.** En adultos con sospecha de infección bacteriana al ingreso, ¿qué sensibilidad y especificidad presenta un índice didáctico, usando un umbral elegido por Youden en pacientes distintos de los de evaluación?

**Contrato del caso D, simulado.** Representamos un estudio diagnóstico transversal con 1.200 adultos; una fila por paciente. El índice se obtiene al ingreso y la enfermedad se determina en el mismo episodio mediante una referencia idealizada, independiente del resultado de la prueba, disponible en todos. En un estudio real habría que especificar cómo se establece esa referencia y sus errores. Aquí no hay exclusiones ni faltantes; N inicial = N analizado = 1.200.

| Variable | Significado y unidades |
|---|---|
| id | Identificador artificial; no es un predictor |
| enfermedad | 1 = infección bacteriana presente; 0 = ausente |
| indice | Índice didáctico de 0 a 100 puntos; valores altos favorecen enfermedad |
| edad | Años al ingreso, entre 18 y 95 |
| grupo | Desarrollo, selección o evaluación; grupos sin pacientes compartidos |

El índice **no es una escala validada ni una probabilidad**: 60 puntos no significa 60 % de riesgo. Tampoco es una concentración de un biomarcador real. Los valores y puntos de corte no sirven para decidir tratamiento.

**Regla de simulación, ampliación opcional.** Semilla 410; enfermedad generada con probabilidad 0,25; índice con media 35 sin enfermedad o 60 con enfermedad y desviación 16, limitado a 0–100; edad con media 55 u 63 años, desviación 15, redondeada y limitada a 18–95. No se buscaron semillas para obtener resultados favorables.

Dividimos por paciente, conservando aproximadamente la proporción de enfermedad: 600 para desarrollo, 300 para seleccionar el umbral y 300 para evaluación final. Las semillas de separación son 411 y 412. El desarrollo se reserva para los modelos opcionales B10; el índice principal ya está definido. La selección permite explorar; la evaluación comprueba la regla congelada. Una separación aleatoria interna **no es validación externa**.

**Antes de ejecutar.** ¿Qué ocurriría si cambiáramos el umbral hasta obtener el mejor resultado en los 300 pacientes finales? **Ejecutar:** verás tamaños y primeros registros ficticios. Lee «Con enfermedad» para conocer los denominadores.

### Resultado de la ejecución verificada

| grupo | N | Con enfermedad |
| --- | --- | --- |
| Selección | 300 | 78 |
| Desarrollo | 600 | 155 |
| Evaluación | 300 | 77 |

| id | enfermedad | indice | edad |
| --- | --- | --- | --- |
| 1 | 0 | 57.355 | 43 |
| 2 | 1 | 62.937 | 45 |
| 3 | 1 | 40.902 | 70 |
| 4 | 0 | 54.855 | 60 |
| 5 | 0 | 61.823 | 59 |

###  Tu respuesta · B04

Distingue referencia diagnóstica, índice y umbral. Explica por qué reservamos pacientes para evaluación.

**Escribe aquí:** …

Consulta la orientación B04 al final después de intentarlo.

## B05 ·  ¿Qué cambia si bajamos el umbral?

**Idea.** Declaramos prueba positiva si índice ≥ umbral. Bajar el umbral incluye más pacientes: puede recuperar enfermos y añadir falsos positivos. Subirlo puede reducir falsos positivos y dejar escapar enfermos.

**Antes de ejecutar.** Compara mentalmente 35, 50 y 65 puntos. ¿Con cuál esperas más FN? **Ejecutar:** calcula los tres escenarios en los 300 pacientes de **selección**. No se usan aún los de evaluación. Los umbrales son ilustrativos, no recomendaciones.

**Dónde mirar.** Lee FN y FP antes de sensibilidad y especificidad. El gráfico muestra cómo se distribuye el índice por referencia; la superposición explica que ningún corte elimine todos los errores. No es una prueba de significación.

### Resultado de la ejecución verificada

| Umbral (puntos) | FN | FP | Sensibilidad | Especificidad |
| --- | --- | --- | --- | --- |
| 35 | 7 | 95 | 0.910 | 0.572 |
| 50 | 27 | 34 | 0.654 | 0.847 |
| 65 | 52 | 6 | 0.333 | 0.973 |

![Pacientes de selección. Cada escalón muestra la fracción de su grupo con índice hasta ese valor. La línea vertical marca 50 puntos, solo como ejemplo.](recursos_tema4_20261023/B05_distribucion.pdf){width=95%}

###  Tu respuesta · B05

Si pasar por alto una infección fuese especialmente perjudicial, ¿qué cambio de umbral explorarías y qué daño adicional vigilarías? No propongas tratar basándote solo en esta simulación.

**Escribe aquí:** …

Consulta la orientación B05 al final después de intentarlo.

## B06 ·  ¿Qué aportan ROC, AUC y Youden?

La **curva ROC** recorre los cortes del índice: eje horizontal = tasa de falsos positivos (1 − especificidad); eje vertical = sensibilidad. La esquina superior izquierda combina pocos falsos positivos con muchos verdaderos positivos.

El **área bajo la curva (AUC)** resume la discriminación: la capacidad de ordenar por puntuación a enfermos frente a no enfermos. Puede leerse como la probabilidad de que un enfermo elegido al azar tenga mayor puntuación que un no enfermo, contando medio acierto para empates. Una AUC de 0,80 no significa 80 % de diagnósticos correctos, ni que un paciente tenga 80 % de riesgo. AUC 0,5 corresponde a ordenación sin discriminación global; no describe la utilidad de un corte concreto. Una AUC menor de 0,5 exige comprobar dirección y codificación.

**Youden J = sensibilidad + especificidad − 1.** Está entre −1 y 1. J=0 significa sensibilidad igual a tasa de FP en ese corte, no cero aciertos. Clasificar a todos como negativos da J=0 y acierta a los no enfermos. Maximizar J da el mismo peso a sensibilidad y especificidad, sin incorporar prevalencia ni consecuencias de los errores. No identifica por sí solo el mejor corte clínico.

**Antes de ejecutar.** ¿Podría un corte con máximo J ser inadecuado para una decisión de alto riesgo? **Ejecutar:** elegimos el mayor J entre los umbrales finitos en **selección**; en empate elegimos el mayor umbral. Se guarda ese corte sin redondearlo. El gráfico marca la selección y la tabla muestra sus medidas.

**Dónde mirar.** El eje X de Youden contiene puntos reales del índice, no números de fila. El extremo ROC «nadie positivo» puede representarse con umbral infinito; es un extremo conceptual y no un corte finito seleccionable.

### Resultado de la ejecución verificada

| Umbral (puntos) | Sensibilidad | Especificidad | Youden | AUC |
| --- | --- | --- | --- | --- |
| 40.568 | 0.859 | 0.689 | 0.548 | 0.851 |

**Regla congelada:** positivo si índice ≥ 40.568 puntos (el cálculo conserva toda la precisión). El resultado de selección es optimista porque hemos buscado aquí el máximo. Lo evaluaremos en B07.

![ROC y Youden en selección. El cuadrado marca el máximo J y la línea vertical el umbral elegido. Los resultados de evaluación se muestran en B07.](recursos_tema4_20261023/B06_roc_youden.pdf){width=95%}

###  Tu respuesta · B06

Explica qué resumen AUC y J y por qué maximizar J no incorpora el coste de una infección omitida. ¿J=0 implica que no acertamos a nadie?

**Escribe aquí:** …

Consulta la orientación B06 al final después de intentarlo.

## B07 ·  ¿Cómo funciona el corte en pacientes reservados?

**Antes de ejecutar.** Escribe si esperas cifras idénticas a las de selección y por qué. **Ejecutar:** aplicamos sin cambios el umbral B06 a los 300 pacientes de evaluación. Mostramos recuentos, proporciones con IC95 % y AUC con IC95 % por remuestreo.

**Idea de remuestreo o bootstrap.** Repetimos el cálculo con muestras obtenidas al volver a seleccionar pacientes con reemplazo. Aquí mantenemos los tamaños de enfermos y no enfermos, repetimos 1.000 veces y tomamos los percentiles 2,5 y 97,5. Este intervalo describe incertidumbre de evaluación; no incorpora toda la variabilidad de haber desarrollado otra regla o seleccionado otro umbral.

**Dónde mirar.** Compara sensibilidad y especificidad con sus intervalos, no solo con los decimales de selección. El conjunto final sirve para evaluar esta regla: si ahora la cambias, necesitarás otra evaluación. Validación externa implicaría otras personas de otro contexto, centro o momento, con un protocolo adecuado.

No hay un p-valor que convierta estas simulaciones en evidencia clínica. Faltan referencia real, población representativa, evaluación externa, calibración cuando se comunican probabilidades y estudio de consecuencias asistenciales.

### Resultado de la ejecución verificada

| Referencia | Prueba positiva | Prueba negativa |
| --- | --- | --- |
| Enfermedad presente (1) | 65 | 12 |
| Enfermedad ausente (0) | 83 | 140 |

| Medida | Numerador / denominador | Valor | IC95% inferior | IC95% superior |
| --- | --- | --- | --- | --- |
| Sensibilidad | 65/77 | 0.844 | 0.747 | 0.909 |
| Especificidad | 140/223 | 0.628 | 0.563 | 0.689 |
| VPP | 65/148 | 0.439 | 0.362 | 0.520 |
| VPN | 140/152 | 0.921 | 0.867 | 0.954 |
| Exactitud | 205/300 | 0.683 | 0.629 | 0.733 |

| AUC | IC95% inferior | IC95% superior | Youden | F1 |
| --- | --- | --- | --- | --- |
| 0.829 | 0.778 | 0.877 | 0.472 | 0.578 |

**Lectura:** el corte 40.568 deja 12 falsos negativos y 83 falsos positivos en 300 pacientes. La sensibilidad es 84.4% y la especificidad 62.8%. Estas son cifras de evaluación interna de un caso ficticio.

###  Tu respuesta · B07

Redacta tres frases: rendimiento con denominadores e incertidumbre; consecuencias de los errores; y límites para trasladarlo al hospital. No vuelvas a elegir el corte con estos resultados.

**Escribe aquí:** …

Consulta la orientación B07 al final después de intentarlo.

\newpage

## B08 ·  ¿Un ingreso previo se asocia con reingresar en los próximos 30 días?

**Diagnóstico** pregunta por una condición presente. **Pronóstico** pregunta por un desenlace futuro, a partir de información disponible en un momento inicial definido. Un **factor pronóstico** se asocia con ese desenlace; un modelo pronóstico combina información para estimar riesgos. Ninguno demuestra causalidad por sí solo.

**Contrato del caso P, nuevo y simulado.** Cohorte de 1.000 adultos vivos al alta de un ingreso médico, una fila por paciente. Tiempo cero = alta; evento = al menos un reingreso hospitalario no programado por cualquier causa durante los 30 días siguientes. Suponemos seguimiento completo a 30 días y ausencia de fallecimientos competidores para aislar los conceptos; no hay censura, faltantes ni exclusiones. N inicial = N analizado = 1.000. En datos reales deben estudiarse pérdidas, fallecimientos y definición del horizonte; no se contabilizan automáticamente como «no reingreso».

| Variable | Definición |
|---|---|
| edad | Años al alta, 18–95 |
| ingreso_previo | 1 = al menos otro ingreso en los 12 meses previos al ingreso índice; 0 = ninguno |
| reingreso_30d | Evento: 1 = reingreso a 30 días; 0 = no reingreso |
| riesgo_A / riesgo_B | Probabilidades didácticas calculadas al alta; se estudiarán en B09 |

**Pregunta principal de este caso:** comparar el riesgo a 30 días con y sin ingreso previo. El grupo de referencia es «sin ingreso previo». La **razón de riesgos (RR)** divide ambos riesgos; RR=1 indica riesgos iguales, RR=2 un riesgo dos veces mayor. La diferencia absoluta se expresa en puntos porcentuales. No confundas RR con odds ratio (OR) ni hazard ratio (HR).

**Regla de simulación, opcional.** Semilla 420; edad normal con media 68 y desviación 12, redondeada y limitada a 18–95; ingreso previo con probabilidad 0,30; log-odds del evento = −2,4 + 0,035 × (edad − 65) + 0,9 × ingreso previo. Convertimos esa cantidad en probabilidad y generamos un evento binario. Esta relación se ha incorporado al generar los datos: no es un descubrimiento clínico.

**Antes de ejecutar.** Identifica cuándo se mide cada variable. **Ejecutar:** verás pacientes, eventos, riesgos con IC95 % de Wilson y RR con IC95 % aproximado en escala logarítmica. El RR es **no ajustado**: no controla diferencias de edad u otros factores. No presentaremos un p-valor como prueba de causalidad.

### Resultado de la ejecución verificada

| Grupo | N | Eventos | Riesgo | IC95% inf. | IC95% sup. |
| --- | --- | --- | --- | --- | --- |
| Sin ingreso previo | 695 | 71 | 0.102 | 0.082 | 0.127 |
| Con ingreso previo | 305 | 62 | 0.203 | 0.162 | 0.252 |

| RR no ajustado | IC95% inferior | IC95% superior | Diferencia (puntos porcentuales) |
| --- | --- | --- | --- |
| 1.990 | 1.455 | 2.721 | 10.112 |

**Interpretación:** el riesgo observado es 20.3% con ingreso previo y 10.2% sin él; RR 1.99 (IC95% 1.46–2.72). Es una asociación no ajustada en datos simulados; no demuestra que impedir un ingreso anterior evite un reingreso.

###  Tu respuesta · B08

Escribe el evento, tiempo cero y horizonte. Interpreta RR y diferencia absoluta, y explica por qué no son un efecto causal.

**Escribe aquí:** …

Consulta la orientación B08 al final después de intentarlo.

## B09 ·  ¿Puede un modelo ordenar bien y exagerar todos los riesgos?

**Idea.** Discriminar es ordenar. **Calibrar** es que las probabilidades comunicadas concuerden con las frecuencias observadas: entre quienes reciben alrededor de 20 % de riesgo, esperamos aproximadamente 20 eventos por cada 100 pacientes comparables.

**Experimento secundario del caso P.** Evaluamos dos reglas congeladas antes de generar los eventos. A usa la probabilidad que generó los datos. B añade 1 a las log-odds de A: conserva exactamente el orden, pero eleva todas las probabilidades. No hemos entrenado estos modelos; A conoce la regla generadora porque es una demostración didáctica, algo que no ocurre con datos reales. Las probabilidades se calculan solo con edad e ingreso previo, disponibles al alta.

**Antes de ejecutar.** ¿Esperas que cambie el AUC al subir todos los riesgos sin cambiar su orden? **Ejecutar:** verás AUC, riesgo medio predicho, frecuencia observada y puntuación de Brier. Brier es la media de los errores de probabilidad al cuadrado: menor es mejor para estos mismos pacientes y evento. Depende de la frecuencia del desenlace y no mide solo calibración.

En el gráfico agrupamos a los pacientes en cinco grupos de tamaño aproximadamente similar por su riesgo A; los empates pueden producir tamaños distintos. Cada punto cruza riesgo medio predicho con frecuencia observada; las barras verticales son IC95 % de Wilson de esa frecuencia. La diagonal representa coincidencia. Un punto por debajo de la diagonal indica sobreestimación del riesgo. Mostrar grupos no sustituye una evaluación de calibración más completa y puede ocultar errores locales.

**Dónde mirar.** Comprueba la igualdad del AUC y busca el desplazamiento horizontal de B. Que A esté calibrado por construcción no constituye validación de un modelo clínico.

### Resultado de la ejecución verificada

| Modelo | AUC | Predicción media | Frecuencia observada | Brier |
| --- | --- | --- | --- | --- |
| A: regla generadora | 0.640 | 0.131 | 0.133 | 0.112 |
| B: riesgos elevados | 0.640 | 0.280 | 0.133 | 0.137 |

**Lectura:** ambas reglas ordenan igual a los pacientes. La regla B desplaza los riesgos hacia la derecha sin que aumenten los eventos observados: sobreestima el riesgo. El AUC no detecta este cambio.

![Calibración por grupos. Barras: IC95 % de Wilson de la frecuencia observada; se repiten para A y B porque son los mismos pacientes. La diagonal señala coincidencia entre riesgo y frecuencia.](recursos_tema4_20261023/B09_calibracion.pdf){width=95%}

###  Tu respuesta · B09

¿Por qué no basta con decir «AUC alta» para informar a un paciente de su riesgo? Describe un error visible en el gráfico de B.

**Escribe aquí:** …

Consulta la orientación B09 al final después de intentarlo.

## B10 ·  Ampliación: comparar tres modelos sin elegir al ganador en evaluación

**Pregunta secundaria exploratoria.** ¿Cómo cambian los errores al usar análisis discriminante lineal (ADL), regresión logística o bosque aleatorio? Son tres maneras de combinar edad e índice para ordenar a los pacientes del caso D. Aquí interesa evaluar sus resultados, no aprender a programarlos.

**Antes de ejecutar.** Recuerda para qué sirve cada grupo. **Ejecutar:** ajustamos los tres modelos en los 600 pacientes de desarrollo. La estandarización, cuando se usa, se aprende solo allí. Elegimos un umbral de probabilidad por Youden para cada modelo en selección; después evaluamos las tres reglas congeladas en los mismos 300 pacientes finales. No hay búsqueda de hiperparámetros ni reajuste con el test.

Los cortes de esta tabla son **probabilidades del modelo**, diferentes de los puntos del índice B06; no garantizan estar calibradas. Cada AUC lleva IC95 % por bootstrap. Sensibilidad y especificidad se muestran como descripciones puntuales, cuyos denominadores constan en los datos exportados. La comparación no contiene un contraste pareado entre modelos: intervalos marginales que se solapan, o no, no sustituyen ese análisis.

**Dónde mirar.** Un valor ligeramente mayor de AUC o F1 no demuestra superioridad ni utilidad clínica. Si utilizáramos ahora el test para elegir un ganador, ya no sería una evaluación independiente de esa elección. La pregunta principal sigue siendo B07.

### Resultado de la ejecución verificada

| Modelo | Corte | Sensibilidad | Especificidad | F1 |
| --- | --- | --- | --- | --- |
| ADL | 0.134 | 0.896 | 0.646 | 0.613 |
| Logística | 0.313 | 0.675 | 0.843 | 0.634 |
| Bosque | 0.167 | 0.818 | 0.691 | 0.603 |

| Modelo | AUC | IC95% inferior | IC95% superior |
| --- | --- | --- | --- |
| ADL | 0.859 | 0.813 | 0.903 |
| Logística | 0.859 | 0.812 | 0.903 |
| Bosque | 0.840 | 0.790 | 0.890 |

###  Tu respuesta · B10

Explica por qué este experimento no permite recomendar un algoritmo para cualquier hospital. ¿Qué información añadirías para estudiar utilidad clínica?

**Escribe aquí:** …

Consulta la orientación B10 al final después de intentarlo.

\newpage

## B11 ·  Leer estudios reales y pedir ayuda a Gemini

### Lectura 1 · Una estrategia diagnóstica necesita seguimiento

Righini M y colaboradores. *Age-adjusted D-dimer cutoff levels to rule out pulmonary embolism: the ADJUST-PE study*. JAMA, 2014;311:1117–1124. [DOI: 10.1001/jama.2014.2135](https://doi.org/10.1001/jama.2014.2135). [Resumen consultado](https://pubmed.ncbi.nlm.nih.gov/24643601/).

Estudio prospectivo de manejo diagnóstico en pacientes con sospecha de embolia pulmonar. Evaluó una estrategia con probabilidad clínica y dímero D ajustado por edad. El desenlace de seguridad fue la aparición de eventos tromboembólicos adjudicados durante tres meses en pacientes no anticoagulados tras una estrategia negativa. En el subgrupo con dímero D por encima del corte convencional y por debajo del ajustado, el resumen informa 1 evento entre 331 pacientes: 0,3 %, IC95 % 0,1–1,7 %.

**Pregunta:** ¿por qué ese porcentaje no es automáticamente 1 − sensibilidad de una prueba aislada? **Límite:** se evalúa una estrategia y una población seleccionada, con seguimiento; no una matriz transversal completa. Solo se consultó el resumen, no se reconstruyen pacientes ni se reproducen figuras. Es una lectura metodológica histórica, no una recomendación terapéutica actual.

### Lectura 2 · Discriminar y calibrar en pronóstico

Knight SR y colaboradores. *Risk stratification of patients admitted to hospital with covid-19 using the ISARIC WHO Clinical Characterisation Protocol: development and validation of the 4C Mortality Score*. BMJ, 2020;370:m3339. [Texto completo y DOI 10.1136/bmj.m3339](https://www.bmj.com/content/370/bmj.m3339). [Corrección publicada](https://www.bmj.com/content/371/bmj.m4334).

Cohortes de adultos hospitalizados por covid-19: desarrollo y validación posterior en el tiempo. El desenlace fue mortalidad intrahospitalaria. La figura 2 incluye calibración; el artículo presenta discriminación y compara riesgos previstos con observados. **Pregunta:** ¿por qué deben revisarse ambas propiedades al llevar un modelo a otro momento o centro? **Límite:** una validación temporal no garantiza transporte a otra población; cambian contexto, tratamientos y riesgo basal. La corrección precisa el pie de la figura 2 y unidades y cortes de la tabla 2. Consultamos texto completo y corrección; no descargamos datos individuales ni reproducimos figuras. Nuestro caso de reingreso no reproduce el modelo 4C ni sus pacientes.

###  Gemini como tutor opcional

Un **prompt** es una petición en lenguaje natural a una IA, no código. Incluye **contexto + tarea + información disponible + formato esperado**. Si aparece Gemini en Colab, abre su panel de chat mediante el icono de Gemini. La interfaz y disponibilidad dependen de la cuenta y pueden cambiar. Si no aparece, sigue con las orientaciones del final: ninguna actividad exige IA, API ni suscripción. [Ayuda oficial de Colab](https://research.google.com/colaboratory/faq.html).

Primero redacta tu interpretación. Después copia al chat solo el enunciado y las cifras agregadas necesarias; verifica cada cifra que te devuelva. No introduzcas datos identificables ni información clínica confidencial.

**Para comprender:** «Soy médico y estudio validez diagnóstica. Con VP=37, FN=18, FP=19 y VN=80, explícame la diferencia entre sensibilidad y VPP en cuatro frases. Identifica los denominadores, no escribas código y termina con una pregunta para que compruebe si lo entendí».

**Para revisar:** «Soy médico. Revisa mi interpretación usando solo la tabla B07 que copio y esta definición del evento: infección bacteriana presente. Mi texto es: [mi respuesta]. Señala errores de denominadores, incertidumbre o causalidad. No inventes resultados ni cambies el análisis. Devuelve dos correcciones justificadas y una pregunta».

**Para investigar una ampliación:** «En este caso simulado quiero explorar qué consecuencias tendría priorizar sensibilidad. Propón un plan, sin ejecutarlo, usando solo selección para cambiar el umbral. Conserva datos, semillas y análisis principal; separa la ampliación. Explica qué evaluación nueva necesitaría antes de concluir».

Antes de aceptar cambios de código, guarda otra copia. Pide conservar los datos, las semillas y el análisis original y exige que cualquier ampliación esté separada. No solicites “mejorar” resultados hasta alcanzar significación. Gemini no valida un análisis por sí mismo.

###  Tu respuesta · B11

Responde a una pregunta de lectura. Si usas Gemini, anota el prompt, una sugerencia útil y cómo la contrastaste. Si no lo usas, explica qué cifra o definición revisaste por tu cuenta.

**Escribe aquí:** …

Consulta la orientación B11 al final después de intentarlo.

## B12 ·  Tu informe final

Redacta entre 180 y 250 palabras, sin código. Incluye:

1. Pregunta diagnóstica, población simulada, referencia y evento positivo.
2. Cómo se eligió el umbral y dónde se evaluó.
3. Sensibilidad y especificidad de evaluación con denominadores e IC95 %; consecuencias de FN y FP.
4. Por qué VPP y VPN dependen de la población y por qué AUC no es exactitud.
5. Diferencia entre el factor pronóstico B08 y la calibración B09; evento y horizonte temporal.
6. Una limitación para llevar cada caso a la asistencia.

**Escribe aquí tu informe:** …

### Autoevaluación

Antes de consultar las orientaciones, responde verdadero o falso y justifica: (a) sensibilidad 90 % significa 90 % de enfermedad tras un positivo; (b) bajar el corte reduce necesariamente los FP; (c) AUC igual implica calibración igual; (d) J=0 implica cero aciertos; (e) un RR no ajustado demuestra causalidad; (f) seleccionar y evaluar el umbral con los mismos pacientes puede exagerar el rendimiento.

**Respuestas razonadas:** …

### Glosario de consulta rápida

| Término | Idea esencial |
|---|---|
| Referencia | Procedimiento para establecer enfermedad; también puede tener errores |
| Umbral | Valor a partir del cual declaramos positivo |
| Sensibilidad / especificidad | Detectar enfermos / clasificar negativos a no enfermos |
| VPP / VPN | Enfermedad tras positivo / ausencia de enfermedad tras negativo |
| Prevalencia | Proporción con enfermedad en una población |
| RV | Multiplicador de las odds previas tras la prueba |
| ROC / AUC | Curva de sensibilidad frente a tasa FP / resumen de ordenación |
| Youden | Sensibilidad + especificidad − 1 para un corte |
| IC95 % | Intervalo que expresa incertidumbre de muestreo bajo condiciones |
| Pronóstico | Desenlace futuro desde un momento inicial y horizonte definidos |
| RR | Riesgo del grupo de interés dividido por el de referencia |
| Calibración | Concordancia entre probabilidades y frecuencias observadas |
| Validación externa | Evaluación en un contexto nuevo, con protocolo apropiado |

### Guardar los recursos (opcional para el alumno)

La siguiente celda comprueba las relaciones básicas y guarda datos, tablas, figuras y resultados en `recursos_tema4_20261023`, dentro de la sesión. No cambia los análisis. Si estudias sin B10, puedes ejecutar esta exportación igualmente. Para conservar recursos de Colab, descarga los que necesites desde el panel Archivos antes de cerrar la sesión; tu copia del notebook conserva texto y salidas, no todos los archivos temporales.

\newpage

## Orientaciones comentadas · consultar después de responder

**B01.** 19 son personas sin enfermedad con prueba positiva; 18 tienen enfermedad con prueba negativa. Los perjuicios de pruebas adicionales, tratamientos innecesarios o retrasos diagnósticos dependen de la situación; no son intercambiables.

**B02.** Sensibilidad usa 37/55, no 37/56. Incluye el intervalo de la tabla y aclara que estima la detección entre enfermas. El VPP contesta a la enfermedad tras un positivo. Los IC del ejemplo no reparan un diseño desconocido.

**B03.** El VPP aumenta con prevalencia manteniendo sensibilidad y especificidad; el VPN disminuye. Compara las filas calculadas. Antes de trasladar cifras hay que comprobar espectro de pacientes, referencia y funcionamiento de la prueba.

**B04.** La referencia establece enfermedad; el índice produce una puntuación; el umbral la transforma en positivo o negativo. Optimizar y evaluar en las mismas personas tiende a dar resultados demasiado favorables. La evaluación aleatoria reservada sigue siendo interna.

**B05.** Bajar el corte reduce o mantiene FN y aumenta o mantiene FP en estos mismos pacientes. Los datos muestran ese intercambio. No determinan por sí solos qué perjuicio es aceptable ni qué tratamiento procede.

**B06.** AUC resume la ordenación a lo largo de los cortes. J describe sensibilidad y especificidad en un corte; su máximo en selección es una regla de elección. J=0 puede incluir muchos VN. Maximizar J no incorpora la prevalencia ni los costes clínicos.

**B07.** Usa únicamente B07 para describir evaluación. Indica el umbral elegido en B06, los denominadores de la tabla y los IC. Las diferencias con selección pueden deberse a variación de muestra y optimismo de selección. No afirman eficacia ni seguridad real.

**B08.** Evento: reingreso no programado; inicio: alta; horizonte: 30 días. Compara riesgos absolutos y RR. El grupo de referencia no tuvo ingreso previo. El RR no se ajusta por edad y no identifica una intervención causal; la asociación fue incorporada en la simulación.

**B09.** La transformación de B conserva el orden y el AUC, pero aumenta probabilidades sin cambiar eventos. Sus puntos quedan por debajo de la diagonal: sobreestimación. Las bandas expresan incertidumbre de frecuencias agrupadas, no un intervalo de riesgo individual.

**B10.** Los algoritmos se entrenaron en desarrollo y sus cortes en selección. Ningún pequeño cambio de una métrica decide cuál conviene en todos los hospitales. Harían falta comparación adecuada, calibración, utilidad, recursos y validación externa.

**B11.** En ADJUST-PE el denominador es un subgrupo con estrategia negativa y seguimiento; la tasa de fallos no es la tasa de FN entre todos los enfermos. En 4C, discriminar y calibrar responden a preguntas distintas. Si consultas Gemini, comprueba sus denominadores, evento, horizonte y cifras.

**Autoevaluación B12:** (a) falso, confunde sensibilidad con VPP; (b) falso, bajar el umbral suele aumentar FP; (c) falso, B09 es un contraejemplo; (d) falso, «todos negativos» acierta VN; (e) falso, asociación no equivale a causalidad; (f) verdadero, se evalúa una elección adaptada a esos mismos datos.

### Criterios de valoración del informe (10 puntos)

Pregunta, diseño y evento: 2; separación y umbral: 2; cifras, denominadores e IC: 2; interpretación clínica y límites: 2; distinción de pronóstico y calibración: 2. Cada dimensión: 0 ausente o incorrecta, 1 parcial, 2 correcta y justificada. No se puntúa sintaxis Python ni el uso de IA.

### Referencias metodológicas y de uso

- PDF docente proporcionado: *Estudio de validez de las pruebas diagnósticas y factores pronósticos*, edición septiembre 2026; numeración interna Tema 3, ubicación Tema 4. Fuente de los recuentos B01–B02.
- Bossuyt PM et al. *STARD 2015: An Updated List of Essential Items for Reporting Diagnostic Accuracy Studies*. BMJ 2015;351:h5527. [DOI](https://doi.org/10.1136/bmj.h5527) y [guía y lista de comprobación de EQUATOR](https://www.equator-network.org/reporting-guidelines/stard/). Ayuda a revisar participantes, prueba índice, referencia y flujo; no sustituye evaluar el riesgo de sesgo.
- [Documentación de scikit-learn: selección del umbral](https://scikit-learn.org/stable/modules/classification_threshold.html). Separación entre ajuste y selección; material técnico opcional.
- [Preguntas frecuentes oficiales de Colab](https://research.google.com/colaboratory/faq.html). Apertura, archivos y disponibilidad de Gemini. Consultadas el 23/10/2026.

**Comprobación de esta entrega:** ejecución completa en un kernel local nuevo y recursos contrastados con esta guía. No se ha ejecutado en una sesión remota de Colab. Los resultados de simulaciones y modelos pueden variar ligeramente entre versiones de bibliotecas; conserva esta versión para contrastarlos.
