"""Mantenimiento docente: crear la guía desde el notebook YA ejecutado.

Uso: python generar_guia.py
Requiere nbformat, pandoc y XeLaTeX en el ordenador del docente, no en Colab.
No ejecuta análisis ni genera una segunda simulación.
"""
from pathlib import Path
import re
import subprocess
import nbformat

BASE = Path(__file__).resolve().parent
nb = nbformat.read(BASE/'Tema_04_Validez_Diagnostico_Pronostico_Colab.ipynb',as_version=4)
assert all(c.execution_count is not None for c in nb.cells if c.cell_type=='code'), 'Ejecutar primero todo el notebook.'
assert not any(o.output_type=='error' for c in nb.cells if c.cell_type=='code' for o in c.outputs)
header='''---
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
  - \\usepackage[dvipsnames]{xcolor}
  - \\usepackage{fancyhdr}
  - \\usepackage{float}
  - \\pagestyle{fancy}
  - \\fancyhf{}
  - \\fancyhead[L]{\\small Tema 4 · Guía de aprendizaje}
  - \\fancyhead[R]{\\small Bioestadística · Q2}
  - \\fancyfoot[C]{\\thepage}
  - \\setlength{\\headheight}{15pt}
  - \\setlength{\\emergencystretch}{3em}
  - \\floatplacement{figure}{H}
---

\\newpage

'''
chunks=[header]
fig_captions={
 'B01_matriz':'Cuatro recuentos del ejemplo de diabetes del manual. Filas: referencia; columnas: prueba. Las etiquetas identifican cada casilla sin depender del color.',
 'B03_prevalencia':'Escenarios teóricos: sensibilidad y especificidad constantes, iguales a las del ejemplo del manual. El eje vertical muestra porcentajes, no proporciones. No se propaga incertidumbre.',
 'B05_distribucion':'Pacientes de selección. Cada escalón muestra la fracción de su grupo con índice hasta ese valor. La línea vertical marca 50 puntos, solo como ejemplo.',
 'B06_roc_youden':'ROC y Youden en selección. El cuadrado marca el máximo J y la línea vertical el umbral elegido. Los resultados de evaluación se muestran en B07.',
 'B09_calibracion':'Calibración por grupos. Barras: IC95 % de Wilson de la frecuencia observada; se repiten para A y B porque son los mismos pacientes. La diagonal señala coincidencia entre riesgo y frecuencia.'}

def limpiar(t):
    for icon in ['🧭','🎯','▶','👀','📝','💬','🌱']:
        t=t.replace(icon,'')
    t=t.replace('** Ejecutar','**Ejecutar')
    t=re.sub(r'\[!\[Abrir en Colab\].*?\n','',t)
    return t

for c in nb.cells:
    if c.cell_type=='markdown':
        text=limpiar(c.source)
        if c.id=='inicio':
            # La portada procede de los metadatos; mantener el enlace directo en texto.
            text=text[text.index('##  Orientarse'):]
            text='[Abrir la práctica en Colab](https://colab.research.google.com/github/mlacasa/EstadisticaQ2/blob/main/Tema_04_Validez/Tema_04_Validez_Diagnostico_Pronostico_Colab.ipynb)\n\n'+text
        if c.id in ['B01-texto','B04-texto','B08-texto','B11-texto','orientaciones']:
            chunks.append('\\newpage\n')
        chunks.append(text+'\n')
    else:
        if c.id in ['B00','preparacion','B12']:
            continue
        chunks.append('### Resultado de la ejecución verificada\n')
        for output in c.outputs:
            if 'text/markdown' in output.get('data',{}):
                chunks.append(limpiar(output.data['text/markdown'])+'\n')
        for fig in c.metadata.get('figures',[]):
            chunks.append(f'![{fig_captions[fig]}](recursos_tema4_20261023/{fig}.pdf){{width=95%}}\n')

source=BASE/'Guia_Tema_04_Validez.md'
source.write_text('\n'.join(chunks),encoding='utf-8')
# Guardar .tex permite revisar tablas, avisos y mantener una fuente editable.
subprocess.run(['pandoc',str(source.name),'--standalone','--to=latex','-o','Guia_Tema_04_Validez.tex'],cwd=BASE,check=True)
for _ in range(2):
    proc=subprocess.run(['xelatex','-interaction=nonstopmode','-halt-on-error','Guia_Tema_04_Validez.tex'],cwd=BASE,stdout=subprocess.PIPE,stderr=subprocess.STDOUT)
    (BASE/'compilacion_guia.txt').write_bytes(proc.stdout)
    if proc.returncode:
        print(proc.stdout.decode('utf-8',errors='replace')[-5000:])
        raise SystemExit(proc.returncode)
print('PDF creado desde el texto y los recursos de la ejecución; sin recalcular cifras.')
