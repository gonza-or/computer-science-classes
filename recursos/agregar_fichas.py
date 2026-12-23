# Agrega la ficha curricular a las clases que ya existían, sin cambiar su diseño.

import os

RAIZ = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

FICHAS = {
    "AI.html": {
        "grado": "7.º · Tramo 5",
        "volver": "nivel-7.html",
        "duracion": "Pensada para un bloque de aula. En remoto se puede recorrer en 45 minutos priorizando ejemplos, actividad y ticket de salida.",
        "competencia": "CE5.4. Reconoce, de forma mediada, la presencia y alcance del uso de algoritmos y las Ciencias de la Computación en la vida cotidiana.",
        "contenidos": "Inteligencia artificial: concepto, implicancia, uso (redes sociales, motores de búsqueda, personalización, deepfakes).",
        "criterios": "Reconoce la presencia e incidencia de la Inteligencia Artificial en su entorno.",
    },
    "AI PROMPTS.html": {
        "grado": "7.º · Tramo 5",
        "volver": "nivel-7.html",
        "duracion": "La presentación marca unos 49 minutos. En un bloque remoto de 45 se puede acortar la transformación de prompts.",
        "competencia": "CE5.4 y CE5.1. Uso de inteligencia artificial y cuidado de datos personales.",
        "contenidos": "Inteligencia artificial: concepto, implicancia y uso. Protección de datos personales. Análisis de contenidos: credibilidad y exactitud.",
        "criterios": "Reconoce la presencia e incidencia de la Inteligencia Artificial en su entorno. Reconoce la importancia de la privacidad de los datos personales.",
    },
    "scratch.html": {
        "grado": "7.º · Tramo 5",
        "volver": "nivel-7.html",
        "duracion": "Introducción breve. En 45 minutos remotos se puede abrir el editor y hacer el primer programa del gato.",
        "competencia": "CE5.6. Identifica y resuelve problemas sencillos mediante lógica computacional y lenguajes informáticos.",
        "contenidos": "Lenguajes de programación por bloques (Scratch). Programas y desarrollos sencillos.",
        "criterios": "Desarrolla programas sencillos en lenguajes de bloques, integrando instrucciones secuenciales.",
    },
    "flowchart.html": {
        "grado": "7.º · Tramo 5",
        "volver": "nivel-7.html",
        "duracion": "Presentación breve. En 45 minutos se puede sumar un diagrama propio en el cuaderno.",
        "competencia": "CE5.4 y CE5.5. Concepto de algoritmo y estrategias para desarrollar soluciones.",
        "contenidos": "Algoritmia: concepto de algoritmo, funcionamiento e implicancia. Planificación y análisis.",
        "criterios": "Interpreta y reconoce la utilidad de los algoritmos. Propone soluciones poniendo en juego imaginación y creatividad.",
    },
    "operadores-logicos.html": {
        "grado": "7.º · Tramo 5",
        "volver": "nivel-7.html",
        "duracion": "Nueve diapositivas. Entra en un bloque remoto de 45 minutos con la actividad del cuaderno.",
        "competencia": "CE5.6. Identifica y resuelve problemas sencillos mediante lógica computacional.",
        "contenidos": "Expresiones lógicas y usos en programación.",
        "criterios": "Desarrolla programas sencillos integrando estructuras de selección.",
    },
    "condiciones-y-decisiones.html": {
        "grado": "7.º · Tramo 5",
        "volver": "nivel-7.html",
        "duracion": "La clase está armada en 90 minutos. Para dictado remoto de 45 se puede partir en dos bloques: decisiones y diagrama, después laboratorio y ticket.",
        "competencia": "CE5.6. Identifica y resuelve problemas sencillos mediante lógica computacional.",
        "contenidos": "Expresiones lógicas. Estructuras selectivas. Estrategias: depuración, pruebas y presentación de la solución.",
        "criterios": "Desarrolla programas sencillos integrando estructuras de selección. Emplea depuración y presentación de la solución.",
    },
    "rebelion-de-robots.html": {
        "grado": "8.º · Tramo 5",
        "volver": "nivel-8.html",
        "duracion": "La clase dura 30 minutos. En un bloque remoto de 45 se puede completar con puesta en común del diseño del robot.",
        "competencia": "CE5.5 y CE5.4. Dispositivos, robótica e inteligencia artificial en el entorno.",
        "contenidos": "Sensores y actuadores. Robótica educativa. Inteligencia artificial: uso e impacto. Algoritmos y toma de decisiones.",
        "criterios": "Propone soluciones con integración de tecnología. Identifica usos de algoritmos e inteligencia artificial. Toma decisiones considerando aspectos éticos.",
    },
}


def bloque(datos):
    return """
<link rel="stylesheet" href="recursos/ficha.css">
<button type="button" class="ficha-boton" id="fichaBoton">Programa</button>
<aside class="ficha-panel" id="fichaPanel">
  <h2>%s</h2>
  <p>%s</p>
  <p><strong>Competencia:</strong> %s</p>
  <p><strong>Contenidos:</strong> %s</p>
  <p><strong>Criterios de logro:</strong> %s</p>
  <p>Material propio. No es material oficial de ANEP, Ceibal ni BIOS.</p>
  <p><a href="%s">Volver al grado</a> · <a href="index.html">Inicio</a></p>
</aside>
<script src="recursos/ficha.js"></script>
""" % (
        datos["grado"],
        datos["duracion"],
        datos["competencia"],
        datos["contenidos"],
        datos["criterios"],
        datos["volver"],
    )


def main():
    for nombre in FICHAS:
        ruta = os.path.join(RAIZ, nombre)
        archivo = open(ruta, "r", encoding="utf-8")
        html = archivo.read()
        archivo.close()

        if "fichaBoton" in html:
            print("Ya tenía ficha: " + nombre)
            continue

        marca = "</body>"
        if marca not in html:
            print("No encontré </body> en " + nombre)
            continue

        html = html.replace(marca, bloque(FICHAS[nombre]) + marca, 1)
        archivo = open(ruta, "w", encoding="utf-8")
        archivo.write(html)
        archivo.close()
        print("Ficha agregada: " + nombre)


if __name__ == "__main__":
    main()
