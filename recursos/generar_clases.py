# Genera las clases nuevas a partir de un esquema simple.
# Se deja en el repo para poder corregir una clase sin reescribir el HTML a mano.

import os

RAIZ = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))


def escapar(texto):
    return (
        texto.replace("&", "&amp;")
        .replace("<", "&lt;")
        .replace(">", "&gt;")
    )


def html_lista(items):
    partes = ["<ul>"]
    for item in items:
        partes.append("<li>" + item + "</li>")
    partes.append("</ul>")
    return "".join(partes)


def html_tarjetas(tarjetas, columnas):
    clase = "dos"
    if columnas == 3:
        clase = "tres"
    if columnas == 4:
        clase = "cuatro"
    partes = ['<div class="rejilla ' + clase + '">']
    for tarjeta in tarjetas:
        extra = ""
        if "estilo" in tarjeta:
            extra = " " + tarjeta["estilo"]
        partes.append('<article class="tarjeta' + extra + '">')
        if "icono" in tarjeta:
            partes.append('<div class="icono">' + tarjeta["icono"] + "</div>")
        partes.append("<h3>" + tarjeta["titulo"] + "</h3>")
        if "texto" in tarjeta:
            partes.append("<p>" + tarjeta["texto"] + "</p>")
        if "items" in tarjeta:
            partes.append(html_lista(tarjeta["items"]))
        partes.append("</article>")
    partes.append("</div>")
    return "".join(partes)


def html_opciones(opciones):
    partes = ['<div class="opciones">']
    for opcion in opciones:
        correcta = "no"
        if opcion.get("correcta"):
            correcta = "si"
        partes.append(
            '<button type="button" class="opcion" data-correcta="'
            + correcta
            + '">'
            + opcion["texto"]
            + "</button>"
        )
    partes.append("</div>")
    partes.append('<p class="mensaje" aria-live="polite"></p>')
    return "".join(partes)


def html_diapositiva(diapo, primera):
    clases = "diapositiva"
    if primera:
        clases = clases + " activa"
    nota = escapar(diapo.get("nota", ""))
    partes = [
        '<section class="' + clases + '" data-nota="' + nota + '">',
        '<div class="contenido">',
    ]

    tipo = diapo["tipo"]
    if tipo == "portada":
        partes.append('<div class="portada">')
        partes.append("<div>")
        partes.append('<span class="insignia">' + diapo["insignia"] + "</span>")
        partes.append("<h1>" + diapo["titulo"] + "</h1>")
        partes.append('<p class="introduccion">' + diapo["texto"] + "</p>")
        partes.append("</div>")
        partes.append('<aside class="tarjeta-portada">')
        partes.append('<div class="grande">' + diapo["icono"] + "</div>")
        partes.append("<p>" + diapo["destacado"] + "</p>")
        partes.append("<small>" + diapo["detalle"] + "</small>")
        partes.append("</aside></div>")
        partes.append('<div class="ficha">')
        partes.append("<p><strong>" + diapo["grado"] + "</strong> · " + diapo["duracion"] + "</p>")
        partes.append("<p><strong>Competencia:</strong> " + diapo["competencia"] + "</p>")
        partes.append("<p><strong>Contenidos:</strong></p>")
        partes.append(html_lista(diapo["contenidos"]))
        partes.append("<p><strong>Criterios de logro:</strong></p>")
        partes.append(html_lista(diapo["criterios"]))
        partes.append("</div>")
    else:
        if "insignia" in diapo:
            partes.append('<span class="insignia">' + diapo["insignia"] + "</span>")
        partes.append("<h2>" + diapo["titulo"] + "</h2>")
        if "texto" in diapo:
            partes.append('<p class="introduccion">' + diapo["texto"] + "</p>")
        if "tarjetas" in diapo:
            partes.append(html_tarjetas(diapo["tarjetas"], diapo.get("columnas", 2)))
        if "opciones" in diapo:
            partes.append(html_opciones(diapo["opciones"]))
        if "codigo" in diapo:
            partes.append('<code class="codigo">' + escapar(diapo["codigo"]) + "</code>")
        if "tabla" in diapo:
            partes.append('<table class="tabla">')
            partes.append("<tr>")
            for celda in diapo["tabla"][0]:
                partes.append("<th>" + celda + "</th>")
            partes.append("</tr>")
            for fila in diapo["tabla"][1:]:
                partes.append("<tr>")
                for celda in fila:
                    partes.append("<td>" + celda + "</td>")
                partes.append("</tr>")
            partes.append("</table>")
        if "aviso" in diapo:
            partes.append(
                '<div class="aviso"><span>💡</span><div><strong>'
                + diapo.get("aviso_titulo", "Para recordar")
                + ":</strong><p>"
                + diapo["aviso"]
                + "</p></div></div>"
            )

    partes.append("</div></section>")
    return "\n".join(partes)


def generar_clase(clase):
    tema_oscuro = ""
    if clase.get("oscuro"):
        tema_oscuro = ' class="tema-oscuro"'

    diapos = []
    for i in range(len(clase["diapositivas"])):
        diapos.append(html_diapositiva(clase["diapositivas"][i], i == 0))

    html = """<!doctype html>
<html lang="es">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <meta name="description" content="%s">
  <title>%s</title>
  <link rel="stylesheet" href="recursos/clase.css">
</head>
<body%s>
  <div class="tema">%s</div>
  <a class="volver" href="%s">← Volver al grado</a>
  <div class="progreso" id="progreso" aria-live="polite">1 / %s</div>

  <main class="presentacion" aria-label="%s">
%s
  </main>

  <div class="puntos" id="puntos" aria-hidden="true"></div>
  <button type="button" class="boton-notas" id="botonNotas">Notas</button>
  <aside class="notas" id="notas">
    <h3>Notas para el docente</h3>
    <p id="textoNotas"></p>
  </aside>
  <div class="navegacion">
    <button type="button" id="anterior" aria-label="Diapositiva anterior">← Atrás</button>
    <button type="button" id="siguiente" aria-label="Diapositiva siguiente">Siguiente →</button>
  </div>

  <script src="recursos/clase.js"></script>
</body>
</html>
""" % (
        escapar(clase["descripcion"]),
        escapar(clase["titulo_pagina"]),
        tema_oscuro,
        clase["etiqueta"],
        clase["volver"],
        str(len(clase["diapositivas"])),
        escapar(clase["titulo_pagina"]),
        "\n".join(diapos),
    )

    ruta = os.path.join(RAIZ, clase["archivo"])
    archivo = open(ruta, "w", encoding="utf-8")
    archivo.write(html)
    archivo.close()
    print("Escrita " + clase["archivo"])


def portada(grado, duracion, insignia, titulo, texto, icono, destacado, detalle, competencia, contenidos, criterios, nota):
    return {
        "tipo": "portada",
        "grado": grado,
        "duracion": duracion,
        "insignia": insignia,
        "titulo": titulo,
        "texto": texto,
        "icono": icono,
        "destacado": destacado,
        "detalle": detalle,
        "competencia": competencia,
        "contenidos": contenidos,
        "criterios": criterios,
        "nota": nota,
    }


CLASES = []

# ---------- 7.º ----------

CLASES.append({
    "archivo": "identidad-huella-digital.html",
    "titulo_pagina": "Identidad y huella digital · 7.º",
    "descripcion": "Clase de 45 minutos sobre identidad digital, huella digital y protección de datos personales.",
    "etiqueta": "7.º · CIUDADANÍA DIGITAL",
    "volver": "nivel-7.html",
    "diapositivas": [
        portada(
            "7.º · Tramo 5 · énfasis en alfabetización digital",
            "45 minutos · aula remota",
            "Clase de 45 minutos",
            "Identidad y<br><span class='azul'>huella digital</span>",
            "Lo que publicamos, aceptamos y compartimos deja rastros. Hoy vamos a reconocer cuáles son y cómo cuidar los datos personales.",
            "🪪",
            "La identidad digital no es solo un usuario: se arma con datos, fotos, permisos e interacciones.",
            "Material propio para trabajar en clase. No reemplaza el programa oficial.",
            "CE5.1. Reconoce algunos aspectos del uso crítico, seguro y respetuoso de los espacios digitales y de las tecnologías de la información, para el trabajo, el ocio y la comunicación.",
            [
                "Conceptos de identidad digital y huella digital.",
                "Datos e información que las construyen. Protección de datos personales.",
                "Información pública y privada: permisos de aplicaciones, geolocalización, asistentes de voz.",
            ],
            [
                "Reconoce la importancia de la privacidad de los datos personales e identifica los rastros de información que contribuyen en su identidad y huella digital.",
            ],
            "Presentá la clase en 3 minutos. Pedí que no compartan datos reales en el chat de la videollamada.",
        ),
        {
            "tipo": "contenido",
            "insignia": "Idea central · 6 min",
            "titulo": "Identidad no es lo mismo<br>que <span class='violeta'>huella</span>.",
            "texto": "Las dos se construyen con información, pero no cumplen el mismo papel.",
            "columnas": 2,
            "tarjetas": [
                {"icono": "👤", "titulo": "Identidad digital", "texto": "Es la imagen que se arma de una persona en los espacios digitales: nombre, foto, publicaciones, comentarios y vínculos.", "estilo": "azulada"},
                {"icono": "👣", "titulo": "Huella digital", "texto": "Son los rastros que quedan al usar tecnología: búsquedas, ubicaciones, horarios de conexión, permisos aceptados.", "estilo": "verdeada"},
            ],
            "aviso": "Aunque borremos una publicación, pueden quedar copias, capturas o registros de la actividad.",
            "nota": "Pedí un ejemplo de identidad y uno de huella. Si aparece 'contraseña', aclará que es un dato de acceso, no la identidad completa.",
        },
        {
            "tipo": "contenido",
            "insignia": "Datos · 7 min",
            "titulo": "Hay datos que conviene<br><span class='naranja'>proteger</span>.",
            "columnas": 3,
            "tarjetas": [
                {"icono": "🏠", "titulo": "Personales", "texto": "Nombre completo, dirección, documento, teléfono, centro educativo."},
                {"icono": "📍", "titulo": "De contexto", "texto": "Ubicación, rutinas, contactos, fotos donde se reconoce un lugar."},
                {"icono": "🔐", "titulo": "De acceso", "texto": "Contraseñas, códigos y respuestas de seguridad. No se publican ni se prestan."},
            ],
            "aviso": "Un dato aislado puede parecer inofensivo. Varios datos juntos permiten identificar a una persona.",
            "nota": "Trabajá con ejemplos ficticios. No pidas que muestren perfiles reales.",
        },
        {
            "tipo": "contenido",
            "insignia": "Público y privado · 7 min",
            "titulo": "Público o privado:<br>no todo se <span class='azul'>comparte igual</span>.",
            "columnas": 2,
            "tarjetas": [
                {"titulo": "Puede ser público", "estilo": "verdeada", "items": ["Un trabajo escolar autorizado", "Un apodo en un juego, sin datos reales", "Una opinión sobre un tema, sin exponer a otras personas"]},
                {"titulo": "Conviene mantener privado", "estilo": "roja", "items": ["Dirección y horarios de la casa", "Ubicación en tiempo real", "Fotos íntimas o de otras personas sin permiso", "Permisos de micrófono o cámara sin necesidad"]},
            ],
            "nota": "Relacioná con los ejemplos del programa: permisos de aplicaciones, geolocalización e interacciones con asistentes de voz.",
        },
        {
            "tipo": "contenido",
            "insignia": "Actividad · 10 min",
            "titulo": "¿Qué rastro deja<br>esta <span class='violeta'>acción</span>?",
            "texto": "En el chat o en el cuaderno, anotá qué dato queda y si es público o privado.",
            "columnas": 2,
            "tarjetas": [
                {"titulo": "1", "texto": "Acepto que una app de fotos use mi ubicación siempre."},
                {"titulo": "2", "texto": "Le pregunto a un asistente de voz qué hay cerca de casa."},
                {"titulo": "3", "texto": "Publico una historia desde la puerta del liceo."},
                {"titulo": "4", "texto": "Completo un formulario con nombre, edad y barrio."},
            ],
            "nota": "Dejá 6 minutos de trabajo y 4 de puesta en común. Respuestas orientativas: 1 ubicación; 2 voz y pedido; 3 imagen y lugar; 4 datos personales.",
        },
        {
            "tipo": "contenido",
            "insignia": "Cuidado · 6 min",
            "titulo": "Tres preguntas antes<br>de <span class='verde'>aceptar o publicar</span>.",
            "columnas": 3,
            "tarjetas": [
                {"icono": "❓", "titulo": "¿Lo necesito?", "texto": "Si la app pide un permiso que no usa para funcionar, puedo decir que no."},
                {"icono": "👀", "titulo": "¿Quién lo ve?", "texto": "Un grupo cerrado no es lo mismo que una cuenta abierta."},
                {"icono": "⏳", "titulo": "¿Puede quedar?", "texto": "Si no quiero que exista mañana, no lo subo hoy."},
            ],
            "nota": "Pedí que copien las tres preguntas en el cuaderno.",
        },
        {
            "tipo": "contenido",
            "insignia": "Comprobación · 4 min",
            "titulo": "Elegí la mejor<br><span class='azul'>decisión</span>.",
            "texto": "Una app de linterna pide acceso a contactos, micrófono y ubicación.",
            "opciones": [
                {"texto": "Acepto todo para no perder tiempo.", "correcta": False},
                {"texto": "Reviso si esos permisos hacen falta para encender la linterna.", "correcta": True},
                {"texto": "Publico la captura de los permisos con mi nombre.", "correcta": False},
            ],
            "nota": "La respuesta esperada es revisar la necesidad de cada permiso.",
        },
        {
            "tipo": "contenido",
            "insignia": "Cierre · 2 min",
            "titulo": "Cuidar los datos es parte<br>de la <span class='verde'>ciudadanía digital</span>.",
            "columnas": 3,
            "tarjetas": [
                {"titulo": "Identidad", "texto": "Se construye con lo que mostramos y con lo que otras personas ven."},
                {"titulo": "Huella", "texto": "Queda aunque no publiquemos nada."},
                {"titulo": "Privacidad", "texto": "Los datos personales no se regalan por costumbre."},
            ],
            "aviso": "Ticket de salida: nombrá un dato personal, un rastro de huella digital y una acción para cuidarlos.",
            "nota": "Cerrá con el criterio de logro: reconocer la privacidad e identificar rastros de identidad y huella.",
        },
    ],
})

CLASES.append({
    "archivo": "redes-bienestar-navegacion.html",
    "titulo_pagina": "Redes, bienestar y navegación · 7.º",
    "descripcion": "Clase de 45 minutos sobre redes sociales, bienestar digital y navegación segura.",
    "etiqueta": "7.º · CIUDADANÍA DIGITAL",
    "volver": "nivel-7.html",
    "diapositivas": [
        portada(
            "7.º · Tramo 5 · énfasis en alfabetización digital",
            "45 minutos · aula remota",
            "Clase de 45 minutos",
            "Redes, bienestar<br>y <span class='azul'>navegación</span>",
            "Usar espacios digitales también implica cuidarse, respetar a otras personas y revisar por dónde navegamos.",
            "🛡️",
            "La seguridad no es desconfiar de todo: es saber qué mirar antes de entrar, publicar o responder.",
            "Los ejemplos de riesgos se trabajan con cuidado y sin pedir relatos personales.",
            "CE5.1. Reconoce algunos aspectos del uso crítico, seguro y respetuoso de los espacios digitales y de las tecnologías de la información, para el trabajo, el ocio y la comunicación.",
            [
                "Redes sociales y la seguridad en el uso.",
                "Formas de acceso y navegación segura y responsable, por ejemplo https y validación de sitios.",
                "Cuidados en el manejo de la imagen. Riesgos: grooming, ciberbullying, sexting, reemplazo de identidades, netiquetas.",
                "Tiempo en pantalla: cuándo, cómo y para qué se utiliza.",
            ],
            [
                "Usa las redes sociales y los espacios digitales de forma segura y respetuosa, atendiendo a los cuidados necesarios respecto a sus datos personales así como al tiempo que le dedica a las pantallas.",
                "Valida sitios e información, navegando de forma segura y responsable.",
            ],
            "Avisá que no se van a contar experiencias personales de violencia. Si aparece una situación delicada, cortá el detalle y ofrecé hablar después con un adulto de confianza.",
        ),
        {
            "tipo": "contenido",
            "insignia": "Redes · 6 min",
            "titulo": "En una red no estamos<br><span class='violeta'>solos</span>.",
            "columnas": 3,
            "tarjetas": [
                {"icono": "💬", "titulo": "Netiqueta", "texto": "Normas de trato: no insultar, no suplantar, no reenviar rumores."},
                {"icono": "🖼️", "titulo": "Imagen", "texto": "Una foto o un video también es un dato. No se publica la imagen de otra persona sin permiso."},
                {"icono": "🔒", "titulo": "Cuenta", "texto": "Contraseña propia, cierre de sesión en equipos compartidos y revisión de quién puede escribirnos."},
            ],
            "nota": "Pedí dos ejemplos de netiqueta en un grupo de clase.",
        },
        {
            "tipo": "contenido",
            "insignia": "Riesgos · 8 min",
            "titulo": "Nombrar el riesgo ayuda<br>a <span class='rojo'>pedir ayuda</span>.",
            "texto": "Estos nombres aparecen en el programa. Se trabajan como situaciones a reconocer, no como historias para contar en público.",
            "columnas": 2,
            "tarjetas": [
                {"titulo": "Ciberbullying", "texto": "Acoso reiterado por medios digitales. No es un chiste si la otra persona no puede cortarlo."},
                {"titulo": "Grooming", "texto": "Una persona adulta busca ganarse la confianza de alguien menor para dañarla. Se corta el contacto y se avisa a un adulto."},
                {"titulo": "Sexting", "texto": "Envío de imágenes íntimas. Reenviarlas sin consentimiento agrava el daño."},
                {"titulo": "Reemplazo de identidad", "texto": "Alguien usa el nombre, la foto o la cuenta de otra persona para hacerse pasar por ella."},
            ],
            "aviso": "Si algo de esto ocurre, no se responde con más violencia: se guarda evidencia, se bloquea y se pide ayuda.",
            "nota": "Leé las definiciones con tono cuidado. No abras debate sobre casos reales del grupo.",
        },
        {
            "tipo": "contenido",
            "insignia": "Pantallas · 6 min",
            "titulo": "Tiempo en pantalla:<br>cuándo, cómo y <span class='naranja'>para qué</span>.",
            "columnas": 3,
            "tarjetas": [
                {"titulo": "Cuándo", "texto": "Hay momentos de estudio, de descanso y de sueño. No todo horario sirve para lo mismo."},
                {"titulo": "Cómo", "texto": "Con pausas, con postura y sin dejar que una notificación corte cada tarea."},
                {"titulo": "Para qué", "texto": "Aprender, hablar, crear o descansar. Si no puedo decir para qué, conviene parar."},
            ],
            "nota": "No pidas horas exactas de uso. Pedí un ejemplo de uso con propósito y uno sin propósito.",
        },
        {
            "tipo": "contenido",
            "insignia": "Navegación · 8 min",
            "titulo": "Antes de entrar,<br>miro el <span class='azul'>sitio</span>.",
            "columnas": 2,
            "tarjetas": [
                {"estilo": "azulada", "titulo": "Señales para revisar", "items": ["La dirección empieza con https", "El nombre del sitio coincide con lo que buscaba", "No pide contraseña en un aviso urgente", "El contenido tiene autor o institución clara"]},
                {"estilo": "amarilla", "titulo": "Señales de alerta", "items": ["Promesas exageradas o premios inmediatos", "Errores graves y ventanas que se abren solas", "Pedidos de datos que el sitio no necesita", "Direcciones parecidas, con letras cambiadas"]},
            ],
            "nota": "Mostrá en pantalla compartida la diferencia entre http y https si hay tiempo. No abras sitios dudosos.",
        },
        {
            "tipo": "contenido",
            "insignia": "Actividad · 8 min",
            "titulo": "¿Entrarías o<br><span class='verde'>validarías</span> primero?",
            "texto": "Respondé en el chat: entrar, validar o no entrar.",
            "columnas": 2,
            "tarjetas": [
                {"titulo": "A", "texto": "Un enlace dice: 'Tu cuenta se cierra en 10 minutos. Poné tu contraseña acá'."},
                {"titulo": "B", "texto": "La página del liceo, escrita a mano en el cuaderno, para ver el horario."},
                {"titulo": "C", "texto": "Un sitio desconocido ofrece 'descargar el juego gratis' y pide instalar un archivo."},
                {"titulo": "D", "texto": "Un resultado de búsqueda con https y el nombre de una biblioteca conocida."},
            ],
            "nota": "Orientación: A no entrar; B validar la dirección; C no entrar; D se puede revisar con más calma, igual mirando la dirección.",
        },
        {
            "tipo": "contenido",
            "insignia": "Cierre · 4 min",
            "titulo": "Usar redes también es<br><span class='verde'>cuidar y respetar</span>.",
            "aviso": "Ticket: una regla de netiqueta, una señal para validar un sitio y una pregunta sobre el tiempo en pantalla.",
            "columnas": 3,
            "tarjetas": [
                {"titulo": "Seguridad", "texto": "Cuentas, permisos y sitios se revisan."},
                {"titulo": "Respeto", "texto": "La imagen y el trato importan."},
                {"titulo": "Bienestar", "texto": "El tiempo en pantalla se decide, no se deja pasar."},
            ],
            "nota": "Recordá los dos criterios: uso seguro y respetuoso, y validación de sitios e información.",
        },
    ],
})

CLASES.append({
    "archivo": "contenidos-y-autoria.html",
    "titulo_pagina": "Contenidos y autoría · 7.º",
    "descripcion": "Clase de 45 minutos sobre credibilidad de contenidos, formatos y autoría.",
    "etiqueta": "7.º · CIUDADANÍA DIGITAL",
    "volver": "nivel-7.html",
    "diapositivas": [
        portada(
            "7.º · Tramo 5 · énfasis en alfabetización digital",
            "45 minutos · aula remota",
            "Clase de 45 minutos",
            "Contenidos<br>y <span class='azul'>autoría</span>",
            "No alcanza con encontrar información: hay que revisar si es creíble, presentarla con claridad y reconocer de dónde salió.",
            "🔎",
            "Una producción escolar también tiene autor, fuentes y un formato pensado para quien la lee.",
            "Las herramientas se usan cuando hacen falta para la tarea, no como tema en sí mismas.",
            "CE5.2. Expresa y comunica ideas en diferentes formatos digitales, individual o compartiendo responsabilidades en construcciones colectivas, explorando su potencial creativo mediante el uso pertinente de una o múltiples aplicaciones.",
            [
                "Análisis de contenidos: credibilidad, exactitud, objetividad.",
                "Accesibilidad y distintos formatos.",
                "Autoría de producciones digitales: citas y referencias de fuentes.",
            ],
            [
                "Presenta de forma creativa sus producciones, en formatos pertinentes y de manera organizada.",
                "Incorpora citas, referencias de fuentes y créditos, seleccionando información relevante y confiable.",
            ],
            "Aclará que no van a aprender un programa de presentaciones: van a decidir cómo comunicar una idea.",
        ),
        {
            "tipo": "contenido",
            "insignia": "Análisis · 8 min",
            "titulo": "Tres preguntas para<br>un <span class='violeta'>contenido</span>.",
            "columnas": 3,
            "tarjetas": [
                {"icono": "✅", "titulo": "Credibilidad", "texto": "¿Quién lo dice? ¿Tiene relación con el tema? ¿Se puede contrastar?"},
                {"icono": "📏", "titulo": "Exactitud", "texto": "¿Los datos coinciden con otras fuentes? ¿Hay fechas y cifras claras?"},
                {"icono": "⚖️", "titulo": "Objetividad", "texto": "¿Separa hechos de opiniones? ¿Muestra un solo lado?"},
            ],
            "nota": "Mostrá un titular ficticio exagerado y pedí las tres preguntas.",
        },
        {
            "tipo": "contenido",
            "insignia": "Formatos · 7 min",
            "titulo": "El formato también<br><span class='naranja'>comunica</span>.",
            "columnas": 3,
            "tarjetas": [
                {"titulo": "Texto", "texto": "Sirve para explicar con orden. Conviene títulos, párrafos cortos y contraste suficiente."},
                {"titulo": "Imagen o audio", "texto": "Ayuda a quien lee distinto. Una imagen necesita texto alternativo o explicación oral."},
                {"titulo": "Presentación", "texto": "Sirve para acompañar una exposición. No reemplaza lo que hay que decir."},
            ],
            "aviso": "Accesible no significa más adornos: significa que más personas puedan entender el mensaje.",
            "nota": "Pedí que elijan formato para explicar el recreo a una familia nueva en el liceo.",
        },
        {
            "tipo": "contenido",
            "insignia": "Autoría · 8 min",
            "titulo": "Si la idea no es mía,<br>la <span class='azul'>nombro</span>.",
            "columnas": 2,
            "tarjetas": [
                {"estilo": "verdeada", "titulo": "Sí corresponde", "items": ["Citar una frase textual", "Nombrar el libro, sitio o video usado", "Poner créditos de una imagen", "Anotar fecha de consulta si es una página"]},
                {"estilo": "roja", "titulo": "No alcanza", "items": ["Copiar y pegar sin decir de dónde", "Cambiar dos palabras y presentarlo como propio", "Usar una foto ajena sin crédito", "Inventar una fuente"]},
            ],
            "nota": "Mencioná que existen normas de cita, como APA, sin convertir la clase en un manual de formato.",
        },
        {
            "tipo": "contenido",
            "insignia": "Actividad · 10 min",
            "titulo": "Armá una ficha<br>de <span class='violeta'>fuente</span>.",
            "texto": "Elegí un dato que ya conozcas del liceo o de un tema visto. Completá en el cuaderno:",
            "columnas": 2,
            "tarjetas": [
                {"titulo": "Dato", "texto": "Una oración con la información."},
                {"titulo": "Fuente", "texto": "Quién la publicó y dónde."},
                {"titulo": "Revisión", "texto": "Una razón de credibilidad o una duda."},
                {"titulo": "Crédito", "texto": "Cómo lo escribirías al pie de un trabajo."},
            ],
            "nota": "Si están en remoto, pedí que lean una ficha en voz alta. No hace falta buscar en Internet si no hay tiempo.",
        },
        {
            "tipo": "contenido",
            "insignia": "Comprobación · 5 min",
            "titulo": "¿Qué falta en este<br><span class='azul'>trabajo</span>?",
            "texto": "Un afiche dice: 'El 80% de los jóvenes...'. No hay autor, ni fecha, ni de dónde salió el número.",
            "opciones": [
                {"texto": "Nada: el número ya convence.", "correcta": False},
                {"texto": "Falta la fuente y hay que revisar si el dato es exacto.", "correcta": True},
                {"texto": "Solo falta una imagen más grande.", "correcta": False},
            ],
            "nota": "La respuesta esperada es pedir fuente y revisar exactitud.",
        },
        {
            "tipo": "contenido",
            "insignia": "Cierre · 4 min",
            "titulo": "Comunicar bien es<br>elegir, ordenar y <span class='verde'>citar</span>.",
            "aviso": "Ticket: una pregunta para revisar un contenido y un ejemplo de crédito.",
            "nota": "Cerrá con los dos criterios: presentar con formato pertinente e incorporar citas y fuentes confiables.",
        },
    ],
})

CLASES.append({
    "archivo": "computadora-e-internet.html",
    "titulo_pagina": "Computadora e Internet · 7.º",
    "descripcion": "Clase de 45 minutos sobre hardware, software, sistema operativo e Internet.",
    "etiqueta": "7.º · ARQUITECTURA Y REDES",
    "volver": "nivel-7.html",
    "diapositivas": [
        portada(
            "7.º · Tramo 5 · énfasis en alfabetización digital",
            "45 minutos · aula remota",
            "Clase de 45 minutos",
            "Computadora<br>e <span class='azul'>Internet</span>",
            "Para usar tecnología con criterio hace falta entender, en términos simples, qué hay adentro y cómo viaja la información.",
            "💻",
            "Una computadora recibe datos, los procesa, los guarda y entrega resultados.",
            "Hoy miramos piezas, programas y el camino de un mensaje en la red.",
            "CE5.3. Comprende y analiza el funcionamiento de las computadoras, reconoce los distintos componentes y sus funcionalidades, identifica cómo se procesan datos e intercambia información en las redes informáticas.",
            [
                "Componentes, diferencias e interacción entre software y hardware.",
                "Entradas, salidas, procesamiento y almacenamiento de información.",
                "Sistema operativo: concepto y generalidades.",
                "Internet: nociones básicas sobre su infraestructura física y lógica (IP, DNS).",
            ],
            [
                "Comprende el concepto abstracto y funcionamiento de la computadora como dispositivo electrónico.",
                "Reconoce las conexiones de redes informáticas de su entorno y los diferentes dispositivos conectados.",
                "Entiende la función que cada dispositivo cumple en el proceso de la comunicación de datos en una red informática.",
                "Identifica la forma en que las computadoras intercambian información y cómo viaja la información en las redes de computadoras como Internet.",
            ],
            "Si hay equipos a mano, pedí que nombren un dispositivo de entrada y uno de salida sin desarmar nada.",
        ),
        {
            "tipo": "contenido",
            "insignia": "Hardware y software · 7 min",
            "titulo": "Lo que se toca y lo<br>que se <span class='violeta'>ejecuta</span>.",
            "columnas": 2,
            "tarjetas": [
                {"estilo": "azulada", "icono": "🧱", "titulo": "Hardware", "texto": "Las partes físicas: pantalla, teclado, placa, memoria, disco, cables."},
                {"estilo": "verdeada", "icono": "📦", "titulo": "Software", "texto": "Los programas: el sistema operativo, el navegador, un editor, un juego."},
            ],
            "aviso": "El software indica qué hacer. El hardware lo hace posible.",
            "nota": "Pedí tres ejemplos de cada uno en el entorno de la videollamada.",
        },
        {
            "tipo": "contenido",
            "insignia": "Ciclo · 7 min",
            "titulo": "Entrada, proceso,<br>salida y <span class='naranja'>memoria</span>.",
            "columnas": 4,
            "tarjetas": [
                {"titulo": "Entrada", "texto": "Teclado, micrófono, cámara, sensor."},
                {"titulo": "Proceso", "texto": "El procesador sigue instrucciones."},
                {"titulo": "Salida", "texto": "Pantalla, parlante, impresora."},
                {"titulo": "Almacén", "texto": "Guarda datos para usarlos después."},
            ],
            "nota": "Usá el ejemplo de escribir un mensaje: teclado, proceso, pantalla, archivo guardado.",
        },
        {
            "tipo": "contenido",
            "insignia": "Sistema operativo · 6 min",
            "titulo": "El sistema operativo<br><span class='azul'>organiza</span> el equipo.",
            "texto": "Es el programa base. Permite abrir otros programas, usar archivos y administrar recursos como memoria y dispositivos.",
            "columnas": 3,
            "tarjetas": [
                {"titulo": "Arranca", "texto": "Prepara el equipo al encenderlo."},
                {"titulo": "Administra", "texto": "Reparte el uso del hardware entre programas."},
                {"titulo": "Ofrece", "texto": "Una forma de abrir, guardar y cerrar trabajos."},
            ],
            "nota": "No hace falta comparar marcas. El criterio es entender la función general.",
        },
        {
            "tipo": "contenido",
            "insignia": "Internet · 8 min",
            "titulo": "Internet es una red<br>de <span class='violeta'>redes</span>.",
            "columnas": 2,
            "tarjetas": [
                {"titulo": "Camino físico", "texto": "Cables, antenas, routers y equipos que conectan casas, liceos y servidores."},
                {"titulo": "Camino lógico", "texto": "Reglas para encontrar destinos: la dirección IP identifica un equipo; el DNS traduce nombres como un sitio a esa dirección."},
            ],
            "aviso": "Cuando escribimos un nombre de sitio, el DNS ayuda a encontrar la IP y recién ahí viaja el pedido.",
            "nota": "Analogía útil: el nombre es el contacto de la agenda; la IP es el número. No profundices en protocolos.",
        },
        {
            "tipo": "contenido",
            "insignia": "Actividad · 8 min",
            "titulo": "¿Qué papel cumple<br>cada <span class='verde'>pieza</span>?",
            "columnas": 2,
            "tarjetas": [
                {"titulo": "Router de la casa", "texto": "Conecta los dispositivos de esa red y los comunica hacia afuera."},
                {"titulo": "Servidor de un sitio", "texto": "Entrega páginas o datos cuando alguien los pide."},
                {"titulo": "Celular en wifi", "texto": "Es un dispositivo de la red local."},
                {"titulo": "DNS", "texto": "Ayuda a pasar de un nombre fácil de recordar a una dirección IP."},
            ],
            "nota": "Pedí que ordenen: escribo el nombre, DNS, IP, pedido al servidor, respuesta.",
        },
        {
            "tipo": "contenido",
            "insignia": "Cierre · 4 min",
            "titulo": "Entender el camino<br>ayuda a <span class='verde'>usar mejor</span>.",
            "aviso": "Ticket: un ejemplo de hardware, uno de software y qué hace el DNS.",
            "nota": "El programa también menciona implementar configuraciones básicas de red. Si no hay equipos, dejalo como observación de la red del hogar o del liceo, sin cambiar configuraciones reales en clase remota.",
        },
    ],
})

CLASES.append({
    "archivo": "algoritmos-busqueda-impacto.html",
    "titulo_pagina": "Algoritmos, búsqueda e impacto · 7.º",
    "descripcion": "Clase de 45 minutos sobre algoritmos de búsqueda y ordenamiento, motores e impacto tecnológico.",
    "etiqueta": "7.º · ALGORITMOS E IMPACTO",
    "volver": "nivel-7.html",
    "diapositivas": [
        portada(
            "7.º · Tramo 5 · énfasis en alfabetización digital",
            "45 minutos · aula remota",
            "Clase de 45 minutos",
            "Algoritmos, búsqueda<br>e <span class='azul'>impacto</span>",
            "Buscar, ordenar y decidir qué tecnología usar también tiene efectos en la vida cotidiana, el trabajo y el ambiente.",
            "📚",
            "Un motor de búsqueda no 'sabe' como una persona: sigue estrategias para encontrar y ordenar datos.",
            "La inteligencia artificial de esta clase se mira desde su presencia en el entorno, no desde la programación.",
            "CE5.4. Reconoce, de forma mediada, la presencia y alcance del uso de algoritmos y las Ciencias de la Computación en la vida cotidiana, permitiéndole analizar el impacto en distintos aspectos de la sociedad.",
            [
                "Impacto de la tecnología en la vida cotidiana y el ambiente.",
                "Hitos de la historia de la computación y avances tecnológicos.",
                "Obsolescencia programada y percibida. Basura electrónica y desecho responsable.",
                "Concepto de algoritmo. Ejemplos de búsqueda y ordenamiento.",
                "Estrategias de búsqueda simples en motores de Internet.",
                "Inteligencia artificial: concepto, implicancia y uso en redes, buscadores, personalización y deepfakes.",
            ],
            [
                "Identifica el impacto de la tecnología y las Ciencias de la Computación en la vida cotidiana, en el mundo del trabajo y el ambiente.",
                "Analiza e interpreta el impacto de la obsolescencia y sus consecuencias en la vida cotidiana.",
                "Interpreta y reconoce utilidad de los algoritmos de búsqueda y ordenamiento para encontrar y clasificar datos.",
                "Utiliza diferentes estrategias en los motores de búsqueda para obtener la información que necesita.",
                "Reconoce la presencia e incidencia de la Inteligencia Artificial en su entorno.",
            ],
            "Si el grupo ya vio Introducción a la IA, esta clase retoma esa idea y la conecta con búsqueda e impacto.",
        ),
        {
            "tipo": "contenido",
            "insignia": "Algoritmo · 6 min",
            "titulo": "Un algoritmo es un<br>conjunto de <span class='violeta'>pasos</span>.",
            "texto": "Sirve para resolver un problema o lograr un resultado. Buscar y ordenar son dos usos muy comunes.",
            "columnas": 2,
            "tarjetas": [
                {"estilo": "azulada", "titulo": "Buscar", "texto": "Encontrar un dato en una lista: un apellido, un libro, un contacto."},
                {"estilo": "verdeada", "titulo": "Ordenar", "texto": "Acomodar datos con un criterio: alfabético, por fecha, por puntaje."},
            ],
            "nota": "Pedí que ordenen tres nombres en voz alta y que digan el criterio.",
        },
        {
            "tipo": "contenido",
            "insignia": "Búsqueda · 8 min",
            "titulo": "Dos formas simples<br>de <span class='naranja'>buscar</span>.",
            "columnas": 2,
            "tarjetas": [
                {"titulo": "Búsqueda lineal", "texto": "Miro un elemento después del otro hasta encontrar el dato o terminar la lista."},
                {"titulo": "Búsqueda en lista ordenada", "texto": "Si la lista ya está ordenada, puedo descartar mitades. Así se entiende, en chico, por qué ordenar ayuda a buscar."},
            ],
            "aviso": "Los motores de Internet combinan muchas estrategias. Hoy alcanza con entender que hay un procedimiento, no magia.",
            "nota": "Hacé una búsqueda lineal con 6 números dichos en voz alta.",
        },
        {
            "tipo": "contenido",
            "insignia": "Motores · 6 min",
            "titulo": "Buscar mejor también<br>es una <span class='azul'>estrategia</span>.",
            "columnas": 3,
            "tarjetas": [
                {"titulo": "Palabras precisas", "texto": "Mejor 'fotosíntesis 7.º causas' que solo 'plantas'."},
                {"titulo": "Comillas", "texto": "Buscan una frase exacta."},
                {"titulo": "Contrastar", "texto": "Un solo resultado no alcanza si el tema es importante."},
            ],
            "nota": "Si hay conexión, hagan una búsqueda corta. Si no, trabajen con ejemplos escritos.",
        },
        {
            "tipo": "contenido",
            "insignia": "Impacto · 8 min",
            "titulo": "La tecnología cambia<br>trabajo, vínculos y <span class='rojo'>ambiente</span>.",
            "columnas": 3,
            "tarjetas": [
                {"titulo": "Hitos", "texto": "Computadoras, redes e Internet cambiaron cómo se trabaja y cómo nos comunicamos."},
                {"titulo": "Obsolescencia programada", "texto": "Un producto se diseña para durar menos de lo posible."},
                {"titulo": "Obsolescencia percibida", "texto": "Se descarta algo que todavía funciona porque 'ya no es lo último'."},
            ],
            "aviso": "La basura electrónica necesita formas responsables de desecho: no va con la basura común.",
            "nota": "Pedí un ejemplo de cada tipo de obsolescencia sin nombrar marcas.",
        },
        {
            "tipo": "contenido",
            "insignia": "IA en el entorno · 6 min",
            "titulo": "La IA aparece en<br>lugares <span class='violeta'>cotidianos</span>.",
            "columnas": 2,
            "tarjetas": [
                {"titulo": "Usos frecuentes", "items": ["Recomendaciones en redes", "Orden de resultados de un buscador", "Personalización de contenidos"]},
                {"titulo": "Riesgo a reconocer", "texto": "Un deepfake imita la imagen o la voz de una persona. Hay que contrastar antes de creer o reenviar."},
            ],
            "nota": "No hace falta mostrar un deepfake. Alcanza con describir el riesgo.",
        },
        {
            "tipo": "contenido",
            "insignia": "Cierre · 5 min",
            "titulo": "Buscar, ordenar y<br>decidir tienen <span class='verde'>consecuencias</span>.",
            "aviso": "Ticket: un algoritmo de la vida diaria, una estrategia de búsqueda y un efecto ambiental de la tecnología.",
            "nota": "Repasá los cinco criterios de CE5.4 de este grado, en lenguaje de estudiante.",
        },
    ],
})

CLASES.append({
    "archivo": "datos-y-representacion.html",
    "titulo_pagina": "Datos y representación · 7.º",
    "descripcion": "Clase de 45 minutos sobre representación de datos, píxeles, vectores y código ASCII.",
    "etiqueta": "7.º · PROCESAMIENTO DE INFORMACIÓN",
    "volver": "nivel-7.html",
    "diapositivas": [
        portada(
            "7.º · Tramo 5 · énfasis en alfabetización digital",
            "45 minutos · aula remota",
            "Clase de 45 minutos",
            "Datos y<br><span class='azul'>representación</span>",
            "La computadora no guarda 'una foto' o 'una letra' como nosotros las vemos: las representa con códigos.",
            "🔢",
            "Codificar es pasar una información a una forma que el equipo pueda guardar y procesar. Decodificar es el camino inverso.",
            "También vamos a nombrar qué es una base de datos, sin diseñarla todavía.",
            "CE5.7. Comprende cómo se organiza, procesa y gestiona la información, seleccionando diferentes formas de representación según el problema o proyecto a modelar.",
            [
                "Concepto abstracto de computadora: entrada, salida, procesamiento y almacenamiento.",
                "Representación de datos: codificación y decodificación. Imágenes pixelares y vectoriales. Código ASCII.",
                "Base de datos: definición de dato, concepto y ejemplos de aplicación.",
            ],
            [
                "Recaba datos, los analiza y extrae resultados, aplicables a los problemas y proyectos interdisciplinares que realiza.",
                "Comprende cómo se almacena y se recupera la información, integrando estos conocimientos en la resolución de problemas o proyectos que modela.",
                "Identifica qué es una base de datos y cómo funciona, reconociendo su aplicación en el entorno.",
            ],
            "El programa ubica bases de datos como contenido a abordar en la unidad de DGES. Acá se presenta el concepto, sin pedir un diseño completo.",
        ),
        {
            "tipo": "contenido",
            "insignia": "Dato · 6 min",
            "titulo": "Un dato es un registro<br>que se puede <span class='violeta'>guardar</span>.",
            "columnas": 3,
            "tarjetas": [
                {"titulo": "Número", "texto": "Edad, puntaje, temperatura."},
                {"titulo": "Texto", "texto": "Nombre, barrio, respuesta."},
                {"titulo": "Imagen o sonido", "texto": "También se guardan como datos codificados."},
            ],
            "nota": "Pedí que clasifiquen: '12', 'Ana', una foto del patio.",
        },
        {
            "tipo": "contenido",
            "insignia": "Imágenes · 8 min",
            "titulo": "Píxeles o vectores:<br>dos maneras de <span class='naranja'>dibujar</span>.",
            "columnas": 2,
            "tarjetas": [
                {"estilo": "azulada", "titulo": "Imagen pixelar", "texto": "Una grilla de puntitos de color. Si la agrando mucho, se ven los cuadraditos."},
                {"estilo": "verdeada", "titulo": "Imagen vectorial", "texto": "Se describe con formas y medidas. Al agrandarla, no se pixela igual."},
            ],
            "aviso": "Ninguna es 'mejor' siempre: depende de si necesito una foto o un logo que se pueda escalar.",
            "nota": "Si podés compartir pantalla, mostrá un zoom de una foto y de un ícono simple.",
        },
        {
            "tipo": "contenido",
            "insignia": "ASCII · 8 min",
            "titulo": "Las letras también<br>tienen <span class='azul'>código</span>.",
            "texto": "ASCII asigna un número a caracteres. Por ejemplo, la A mayúscula se representa con 65.",
            "tabla": [
                ["Carácter", "Código ASCII"],
                ["A", "65"],
                ["B", "66"],
                ["C", "67"],
                ["a", "97"],
            ],
            "aviso": "Codificar 'HOLA' es pasar cada letra a su código. Decodificar es volver del número a la letra.",
            "nota": "Pedí que codifiquen CAB o que decodifiquen 66 65. No hace falta la tabla completa.",
        },
        {
            "tipo": "contenido",
            "insignia": "Actividad · 8 min",
            "titulo": "Recabar, mirar y<br><span class='verde'>concluir</span>.",
            "texto": "Datos de un recreo ficticio: 12 pidieron fruta, 7 pidieron agua, 5 no pidieron nada.",
            "columnas": 3,
            "tarjetas": [
                {"titulo": "Recabar", "texto": "Anotar los tres valores."},
                {"titulo": "Analizar", "texto": "Comparar cuál fue la opción más elegida."},
                {"titulo": "Resultado", "texto": "Escribir una oración con la conclusión."},
            ],
            "nota": "La conclusión esperada: la fruta fue lo más pedido. Relacioná con recabar datos y extraer resultados.",
        },
        {
            "tipo": "contenido",
            "insignia": "Bases de datos · 6 min",
            "titulo": "Una base de datos<br>organiza muchos <span class='violeta'>datos</span>.",
            "texto": "Sirve para guardar, buscar y recuperar información. Aparece en juegos, bancos, buscadores y redes.",
            "columnas": 2,
            "tarjetas": [
                {"titulo": "Qué permite", "texto": "Guardar registros, encontrar uno concreto y actualizarlo."},
                {"titulo": "Qué no es", "texto": "Una hoja suelta sin orden, o una captura que nadie puede consultar después."},
            ],
            "nota": "No diseñen tablas complejas. El criterio de este tramo, en la unidad de DGES, es identificar qué es y cómo se aplica.",
        },
        {
            "tipo": "contenido",
            "insignia": "Cierre · 4 min",
            "titulo": "Representar bien<br>ayuda a <span class='verde'>usar la información</span>.",
            "aviso": "Ticket: diferencia entre pixelar y vectorial, y qué significa codificar una letra.",
            "nota": "Cerrá con almacenamiento, recuperación y el concepto de base de datos.",
        },
    ],
})

if __name__ == "__main__":
    import sys
    sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
    import clases_8_9
    for clase in CLASES:
        generar_clase(clase)

