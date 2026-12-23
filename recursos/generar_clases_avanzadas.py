# Genera las tres clases de ciberseguridad avanzada.
# El HTML publicado tiene que coincidir con este archivo.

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
        extra = ""
        if opcion.get("ok"):
            extra = extra + ' data-ok="' + escapar(opcion["ok"]) + '"'
        if opcion.get("mal"):
            extra = extra + ' data-mal="' + escapar(opcion["mal"]) + '"'
        partes.append(
            '<button type="button" class="opcion" data-correcta="'
            + correcta
            + '"'
            + extra
            + ">"
            + opcion["texto"]
            + "</button>"
        )
    partes.append("</div>")
    partes.append('<p class="mensaje" aria-live="polite"></p>')
    return "".join(partes)


def html_tabla(filas):
    partes = ['<table class="tabla">', "<tr>"]
    for celda in filas[0]:
        partes.append("<th>" + celda + "</th>")
    partes.append("</tr>")
    for fila in filas[1:]:
        partes.append("<tr>")
        for celda in fila:
            partes.append("<td>" + celda + "</td>")
        partes.append("</tr>")
    partes.append("</table>")
    return "".join(partes)


def html_flujo(pasos):
    partes = ['<div class="flujo">']
    for i in range(len(pasos)):
        partes.append('<div class="paso">')
        partes.append("<strong>" + pasos[i]["titulo"] + "</strong>")
        partes.append("<span>" + pasos[i]["texto"] + "</span>")
        partes.append("</div>")
        if i < len(pasos) - 1:
            partes.append('<div class="flecha" aria-hidden="true">→</div>')
    partes.append("</div>")
    return "".join(partes)


def html_capas(capas):
    partes = ['<div class="capas">']
    for capa in capas:
        partes.append('<div class="capa">')
        partes.append("<strong>" + capa["titulo"] + "</strong>")
        partes.append("<span>" + capa["texto"] + "</span>")
        partes.append("</div>")
    partes.append("</div>")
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

    if diapo["tipo"] == "portada":
        partes.append('<div class="portada">')
        partes.append("<div>")
        partes.append('<span class="insignia">' + diapo["insignia"] + "</span>")
        partes.append("<h1>" + diapo["titulo"] + "</h1>")
        if diapo.get("texto"):
            partes.append('<p class="introduccion">' + diapo["texto"] + "</p>")
        partes.append("</div>")
        partes.append('<aside class="tarjeta-portada">')
        partes.append("<p>" + diapo["destacado"] + "</p>")
        partes.append("<small>" + diapo["detalle"] + "</small>")
        partes.append("</aside></div>")
        partes.append('<div class="ficha">')
        partes.append("<p><strong>" + diapo["nivel"] + "</strong> · " + diapo["duracion"] + "</p>")
        partes.append("<p><strong>Objetivos:</strong></p>")
        partes.append(html_lista(diapo["objetivos"]))
        partes.append("<p><strong>Contenidos:</strong></p>")
        partes.append(html_lista(diapo["contenidos"]))
        partes.append("<p>" + diapo["aviso_ficha"] + "</p>")
        partes.append("</div>")
    else:
        if "insignia" in diapo:
            partes.append('<span class="insignia">' + diapo["insignia"] + "</span>")
        if diapo.get("titulo"):
            partes.append("<h2>" + diapo["titulo"] + "</h2>")
        if diapo.get("texto"):
            partes.append('<p class="introduccion">' + diapo["texto"] + "</p>")
        if "definicion" in diapo:
            partes.append('<p class="definicion">' + diapo["definicion"] + "</p>")
        if "flujo" in diapo:
            partes.append(html_flujo(diapo["flujo"]))
        if "capas" in diapo:
            partes.append(html_capas(diapo["capas"]))
        if "tabla" in diapo:
            partes.append(html_tabla(diapo["tabla"]))
        if "codigo" in diapo:
            partes.append('<code class="codigo">' + escapar(diapo["codigo"]) + "</code>")
        if "tarjetas" in diapo:
            partes.append(html_tarjetas(diapo["tarjetas"], diapo.get("columnas", 2)))
        if "opciones" in diapo:
            partes.append(html_opciones(diapo["opciones"]))
        if "aviso" in diapo:
            partes.append(
                '<div class="aviso"><div><strong>'
                + diapo.get("aviso_titulo", "Para recordar")
                + "</strong><p>"
                + diapo["aviso"]
                + "</p></div></div>"
            )

    partes.append("</div></section>")
    return "\n".join(partes)


def generar_clase(clase):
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
  <link rel="stylesheet" href="recursos/clase-avanzada.css">
</head>
<body>
  <div class="tema">%s</div>
  <a class="volver" href="%s">← Volver a la sección</a>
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


def portada(nivel, duracion, insignia, titulo, texto, destacado, detalle, objetivos, contenidos, aviso_ficha, nota):
    return {
        "tipo": "portada",
        "nivel": nivel,
        "duracion": duracion,
        "insignia": insignia,
        "titulo": titulo,
        "texto": texto,
        "destacado": destacado,
        "detalle": detalle,
        "objetivos": objetivos,
        "contenidos": contenidos,
        "aviso_ficha": aviso_ficha,
        "nota": nota,
    }


AVISO_FICHA = (
    "Material propio. No es material oficial de ANEP, Ceibal ni BIOS. "
    "Los ejemplos son ficticios. No se usan contraseñas reales ni sistemas reales."
)

NIVEL = "Ciberseguridad avanzada · adultos"
DURACION = "45 minutos · aula remota"

CLASES = []

CLASES.append({
    "archivo": "identidad-autenticacion-criptografia.html",
    "titulo_pagina": "Identidad, autenticación y criptografía · Avanzado",
    "descripcion": "Clase de 45 minutos sobre hashing, almacenamiento de contraseñas, TLS, sesiones, MFA y passkeys.",
    "etiqueta": "AVANZADO · IDENTIDAD",
    "volver": "ciberseguridad-avanzada.html",
    "diapositivas": [
        portada(
            NIVEL,
            DURACION,
            "Clase 1 de 3 · 45 minutos",
            "Identidad, autenticación<br>y criptografía",
            "Un sistema tiene que saber quién pide un recurso, cómo lo prueba y qué puede hacer después.",
            "La contraseña no se guarda. Se guarda un hash lento, con salt, y el login compara el resultado.",
            "Trabajamos con el Portal Norte, un sistema ficticio de una cooperativa. No uses tus credenciales reales.",
            [
                "Distinguir identificación, autenticación y autorización.",
                "Explicar la diferencia entre hash y cifrado, y por qué una contraseña se almacena hasheada.",
                "Describir salt, bcrypt y Argon2 como mecanismos de almacenamiento.",
                "Relacionar criptografía simétrica, asimétrica, certificados y TLS.",
                "Explicar sesiones, tokens, MFA y passkeys.",
            ],
            [
                "Identificación, autenticación y autorización.",
                "Hashing frente a cifrado. Salt, bcrypt y Argon2.",
                "Criptografía simétrica y asimétrica. Certificados y TLS.",
                "Sesiones, tokens, MFA y passkeys.",
            ],
            AVISO_FICHA,
            "Presentá la clase en 3 minutos. Pedí que no escriban contraseñas reales en el chat.",
        ),
        {
            "tipo": "contenido",
            "insignia": "Identidad · 5 min",
            "titulo": "Identificar, autenticar y autorizar son pasos distintos.",
            "definicion": "<strong>Identificación:</strong> declarar quién sos. <strong>Autenticación:</strong> probarlo. <strong>Autorización:</strong> decidir qué puede hacer esa identidad ya autenticada.",
            "columnas": 3,
            "tarjetas": [
                {"titulo": "Identificación", "texto": "ana.rios escribe su usuario en el Portal Norte. El sistema todavía no sabe si es ella."},
                {"titulo": "Autenticación", "texto": "Presenta una prueba: contraseña, passkey o un segundo factor. El servidor verifica esa prueba."},
                {"titulo": "Autorización", "texto": "Con la sesión abierta, el servidor decide si ana.rios puede leer el padrón o solo su propia ficha."},
            ],
            "aviso": "Un login correcto no alcanza. Cada pedido posterior tiene que volver a autorizarse en el servidor.",
            "nota": "Pedí un ejemplo de cada paso con el Portal Norte. Si alguien dice 'entré, entonces puedo todo', marcá la diferencia con autorización.",
        },
        {
            "tipo": "contenido",
            "insignia": "Hash y cifrado · 5 min",
            "titulo": "El hash resume. El cifrado oculta y se puede revertir.",
            "tabla": [
                ["", "Hash", "Cifrado"],
                ["Qué hace", "Produce un resumen de largo fijo a partir de cualquier entrada.", "Transforma datos con una clave para que no se lean en claro."],
                ["Vuelta atrás", "No está pensado para recuperar la entrada.", "Sí, con la clave correcta."],
                ["Uso típico", "Integridad de un archivo. Almacenar contraseñas.", "Confidencialidad en tránsito o en disco."],
                ["Ejemplo", "SHA-256 de un instalador, para detectar un cambio.", "AES-256 sobre un volumen o sobre el tráfico TLS."],
            ],
            "aviso": "Si un servicio puede mandarte la contraseña original, no la está hasheando: la tiene recuperable.",
            "nota": "Si aparece 'encriptar la contraseña', corregí el término: para guardarla se usa hash, no cifrado reversible.",
        },
        {
            "tipo": "contenido",
            "insignia": "Contraseñas · 6 min",
            "titulo": "Salt, bcrypt y Argon2 encarecen cada intento.",
            "flujo": [
                {"titulo": "Entrada", "texto": "Contraseña ficticia del alta, más un salt aleatorio de ese usuario."},
                {"titulo": "Función lenta", "texto": "bcrypt o Argon2, con costo de tiempo y, en Argon2, de memoria."},
                {"titulo": "Registro", "texto": "Se guardan algoritmo, parámetros, salt y hash. La contraseña no queda."},
                {"titulo": "Login", "texto": "Se recalcula con el salt guardado y se compara. No se 'descifra' nada."},
            ],
            "columnas": 2,
            "tarjetas": [
                {"titulo": "Salt", "texto": "Valor aleatorio distinto por usuario. Dos personas con la misma contraseña ficticia quedan con hashes distintos. También invalida tablas precalculadas."},
                {"titulo": "bcrypt y Argon2", "texto": "bcrypt usa un factor de costo. Argon2id permite fijar memoria, tiempo y paralelismo. SHA-256 solo es demasiado rápido para este uso: un atacante prueba muchísimos candidatos por segundo."},
            ],
            "codigo": "Registro ficticio, formato ilustrativo:\n$argon2id$v=19$m=65536,t=3,p=1$c2FsdEZhbHNv$R3J1cG9IYXNoRmFsc28K\n\nEl servidor no guarda:  rio-azul-17",
            "aviso": "El costo se sube cuando el hardware mejora. Un hash lento no impide una contraseña débil: reduce la velocidad de prueba.",
            "nota": "El texto rio-azul-17 es ficticio. No pidas que hasheen una contraseña propia. Mostrá el formato, no una herramienta de cracking.",
        },
        {
            "tipo": "contenido",
            "insignia": "Claves · 5 min",
            "titulo": "Simétrica y asimétrica resuelven problemas distintos.",
            "columnas": 2,
            "tarjetas": [
                {"titulo": "Simétrica", "texto": "La misma clave cifra y descifra. AES es el algoritmo habitual. Es rápida para volúmenes grandes. El problema es repartir esa clave sin que viaje en claro."},
                {"titulo": "Asimétrica", "texto": "Hay un par: clave pública y clave privada. Lo que se cifra o verifica con una se opera con la otra. RSA y las curvas elípticas entran acá. La privada no se comparte."},
            ],
            "definicion": "En la práctica se combinan. El tramo asimétrico autentica y acuerda material de clave. El tramo simétrico cifra el grueso de los datos, porque es más eficiente.",
            "aviso": "Publicar la clave pública es correcto. Filtrar la privada compromete todo lo que dependa de ese par.",
            "nota": "No hace falta la matemática de RSA. Sí hace falta el papel de cada clave y por qué TLS no cifra todo el tráfico con RSA.",
        },
        {
            "tipo": "contenido",
            "insignia": "TLS · 6 min",
            "titulo": "El certificado ata un nombre a una clave pública.",
            "flujo": [
                {"titulo": "Cliente", "texto": "El navegador abre portal.norte.example y propone TLS."},
                {"titulo": "Servidor", "texto": "Presenta su certificado y la cadena hasta una autoridad."},
                {"titulo": "Verificación", "texto": "El cliente comprueba firma, vigencia y que el nombre coincida."},
                {"titulo": "Canal", "texto": "Acuerdan claves de sesión y cifran HTTP. Eso es HTTPS."},
            ],
            "columnas": 2,
            "tarjetas": [
                {"titulo": "Qué prueba el certificado", "texto": "Que una autoridad en la que el cliente confía firmó la unión entre portal.norte.example y esa clave pública. TLS 1.3 negocia algoritmos y deriva claves de sesión."},
                {"titulo": "Qué no prueba", "texto": "El candado indica canal cifrado hacia ese nombre. Un sitio fraudulento también puede tener certificado válido para su propio dominio."},
            ],
            "aviso": "Si el nombre no coincide o la cadena no llega a una CA de confianza, el cliente tiene que cortar. Aceptar igual anula la autenticación del servidor.",
            "nota": "Usá el dominio ficticio portal.norte.example. No abras sitios reales con certificados vencidos para 'mostrar el error'.",
        },
        {
            "tipo": "contenido",
            "insignia": "Sesión · 5 min",
            "titulo": "Después del login, la sesión reemplaza a la contraseña en cada pedido.",
            "columnas": 2,
            "tarjetas": [
                {"titulo": "Sesión en el servidor", "texto": "Tras autenticar, el servidor crea un identificador aleatorio y lo manda en una cookie. En cada pedido busca esa sesión y recupera la identidad."},
                {"titulo": "Cookie", "texto": "HttpOnly impide que un script de la página lea la cookie. Secure la limita a HTTPS. SameSite reduce el envío en pedidos cruzados."},
                {"titulo": "Token", "texto": "A veces el cliente presenta un token firmado, por ejemplo un JWT. El servidor verifica la firma y la vigencia. Un JWT habitual va firmado, no cifrado: el contenido se puede leer."},
                {"titulo": "Cierre", "texto": "Cerrar sesión implica invalidar el identificador en el servidor. Borrar la cookie del navegador no alcanza si el identificador sigue válido."},
            ],
            "aviso": "Quien obtiene el identificador de sesión puede actuar como esa persona hasta que expire o se revoque.",
            "nota": "Si preguntan por localStorage, marcá el riesgo: un XSS lee localStorage con más facilidad que una cookie HttpOnly.",
        },
        {
            "tipo": "contenido",
            "insignia": "MFA y passkeys · 5 min",
            "titulo": "Un segundo factor y una passkey no prueban lo mismo.",
            "columnas": 2,
            "tarjetas": [
                {"titulo": "MFA", "texto": "Suma una prueba de otra categoría: algo que tenés, además de la contraseña. TOTP genera un código de corta vida a partir de un secreto compartido. Una llave física firma un desafío."},
                {"titulo": "Límites del SMS", "texto": "El código por SMS depende de la red telefónica y del número. Un desvío de línea o un cambio fraudulento de SIM deja pasar ese factor. Sirve más que la contraseña sola; es más débil que TOTP o una llave."},
                {"titulo": "Passkey", "texto": "El dispositivo guarda una clave privada. El servidor guarda la pública. En el login, el autenticador firma un desafío. La firma queda atada al origen del sitio, así que un clon de la página no obtiene una firma usable."},
                {"titulo": "Recuperación", "texto": "Los códigos de respaldo son de un solo uso y se guardan fuera de línea. Recuperar una cuenta por un canal débil anula el MFA."},
            ],
            "aviso": "MFA reduce el daño de una contraseña filtrada. No reemplaza el hash lento ni el cierre de sesiones abiertas.",
            "nota": "No pidas que muestren códigos TOTP reales. Alcanza con el flujo: desafío, firma o código, verificación en el servidor.",
        },
        {
            "tipo": "contenido",
            "insignia": "Actividad · 8 min",
            "titulo": "Revisá el alta y el login del Portal Norte.",
            "texto": "El equipo dejó estas notas ficticias. En el chat o en el cuaderno, marcá qué está mal y qué cambiarías.",
            "columnas": 3,
            "tarjetas": [
                {"estilo": "alerta", "titulo": "Nota A", "texto": "Al registrarse, el sistema manda un correo: 'Tu contraseña es rio-azul-17'."},
                {"estilo": "alerta", "titulo": "Nota B", "texto": "En la tabla usuarios, dos cuentas distintas tienen exactamente el mismo hash SHA-256."},
                {"estilo": "ok", "titulo": "Nota C", "texto": "El login pide contraseña y un código TOTP. El registro guarda salt y hash Argon2id."},
            ],
            "opciones": [
                {"texto": "La nota A está bien: el correo llega solo a la persona.", "correcta": False, "mal": "Si el sistema puede reenviar la contraseña, la tiene recuperable."},
                {"texto": "La nota B sugiere que no hay salt, o que se usó el mismo salt y la misma contraseña ficticia.", "correcta": True, "ok": "Correcto. Sin salt por usuario, hashes iguales delatan entradas iguales. SHA-256 solo además es rápido."},
                {"texto": "La nota C es débil porque TOTP reemplaza el hash.", "correcta": False, "mal": "TOTP suma un factor. El almacenamiento sigue necesitando salt y una función lenta."},
            ],
            "nota": "Respuestas orientativas: A revela almacenamiento reversible; B revela hash rápido sin salt por usuario; C es el diseño esperable. Dejá 5 minutos de trabajo y 3 de puesta en común.",
        },
        {
            "tipo": "contenido",
            "insignia": "Cierre · 3 min",
            "titulo": "Ticket de salida",
            "columnas": 3,
            "tarjetas": [
                {"titulo": "Hash y cifrado", "texto": "Una diferencia de uso entre los dos."},
                {"titulo": "Salt", "texto": "Qué problema evita en la tabla de usuarios."},
                {"titulo": "Passkey", "texto": "Qué queda en el servidor y qué queda en el dispositivo."},
            ],
            "aviso": "Escribí las tres respuestas en el chat, sin datos reales.",
            "nota": "Cerrá con identificación, autenticación, autorización y almacenamiento con salt y función lenta.",
        },
    ],
})

CLASES.append({
    "archivo": "seguridad-redes-aplicaciones.html",
    "titulo_pagina": "Seguridad de redes y aplicaciones · Avanzado",
    "descripcion": "Clase de 45 minutos sobre superficie de ataque, segmentación, mínimo privilegio e inyección, XSS, CSRF y control de acceso.",
    "etiqueta": "AVANZADO · REDES Y APPS",
    "volver": "ciberseguridad-avanzada.html",
    "diapositivas": [
        portada(
            NIVEL,
            DURACION,
            "Clase 2 de 3 · 45 minutos",
            "Seguridad de redes<br>y aplicaciones",
            "Cada puerto abierto, cada formulario y cada permiso de más agranda lo que hay que defender.",
            "La defensa se diseña en capas: menos servicios, zonas separadas, privilegio mínimo y el servidor validando cada pedido.",
            "Seguimos con el Portal Norte ficticio. Se explica el mecanismo y la defensa. No se prueba ningún sistema.",
            [
                "Identificar la superficie de ataque de un servicio publicado.",
                "Relacionar puertos, servicios, segmentación y firewalls.",
                "Aplicar mínimo privilegio a cuentas, procesos y conexiones a datos.",
                "Explicar el mecanismo y la defensa de inyección, XSS, CSRF y control de acceso roto.",
            ],
            [
                "Superficie de ataque, puertos y servicios.",
                "Segmentación, firewalls y mínimo privilegio.",
                "Inyección, XSS, CSRF y control de acceso roto.",
            ],
            AVISO_FICHA,
            "Dejá claro que no se van a escanear redes ni probar formularios de sitios reales.",
        ),
        {
            "tipo": "contenido",
            "insignia": "Superficie · 5 min",
            "titulo": "La superficie de ataque es todo lo que puede recibir una entrada.",
            "definicion": "<strong>Superficie de ataque:</strong> puertos, formularios, APIs, cargas de archivos, cuentas, paneles, actualizaciones pendientes y cualquier canal por el que un dato o una acción llega al sistema.",
            "columnas": 2,
            "tarjetas": [
                {"titulo": "Portal Norte, vista externa", "items": ["HTTPS en 443 para socios", "Panel /admin publicado en Internet", "API de consulta de fichas", "SSH abierto para 'cualquier urgencia'"]},
                {"titulo": "Cómo se reduce", "items": ["Apagar el servicio que no se usa", "Sacar el panel de la red pública", "Autenticar y autorizar la API", "Dejar SSH solo desde una red de administración"]},
            ],
            "aviso": "Un inventario viejo miente. Si nadie sabe que el puerto sigue abierto, ese puerto igual cuenta.",
            "nota": "Pedí que listen superficie, no herramientas. Si aparece 'escaneo', redirigí a inventario y exposición.",
        },
        {
            "tipo": "contenido",
            "insignia": "Puertos · 5 min",
            "titulo": "Un puerto abierto es un servicio esperando conexiones.",
            "tabla": [
                ["Puerto", "Servicio habitual", "Pregunta de defensa"],
                ["443", "HTTPS", "¿El certificado y TLS están al día?"],
                ["22", "SSH", "¿Hace falta en Internet, o solo en la red de administración?"],
                ["3306", "Motor de base de datos", "¿Por qué se vería desde fuera de la aplicación?"],
                ["8080", "Aplicación alternativa", "¿Es un resto de prueba que nadie apagó?"],
            ],
            "definicion": "Si el proceso escucha en todas las interfaces, acepta tráfico de cualquier red a la que el equipo esté conectado. El firewall decide después si ese tráfico llega. Un servicio desactualizado en un puerto 'correcto' sigue siendo superficie.",
            "aviso": "Cerrar un puerto que nadie usa baja la superficie sin tocar la aplicación.",
            "nota": "No pidas que listen puertos de su casa o del trabajo. Quedate en la tabla ficticia.",
        },
        {
            "tipo": "contenido",
            "insignia": "Segmentación · 6 min",
            "titulo": "Separar zonas limita hasta dónde llega un compromiso.",
            "capas": [
                {"titulo": "Internet", "texto": "Cualquier origen. Acá no debería verse la base ni el panel interno."},
                {"titulo": "Firewall externo", "texto": "Deja pasar 443 hacia la web. Deniega el resto por defecto."},
                {"titulo": "DMZ", "texto": "El servidor web del Portal Norte. Comprometido, no tiene que ver discos internos."},
                {"titulo": "Firewall interno", "texto": "Solo la aplicación habla con la base, en el puerto del motor."},
                {"titulo": "Red interna", "texto": "Base de datos, archivos y copias. Sin ruta directa desde Internet."},
            ],
            "definicion": "<strong>Firewall:</strong> filtra según origen, destino, puerto y, si es stateful, según el estado de la conexión. <strong>Segmentar:</strong> poner recursos de distinta confianza en redes distintas, con reglas entre ellas.",
            "aviso": "La política por defecto es denegar. Una regla amplia 'por si acaso' abre de nuevo la zona que se quiso cerrar.",
            "nota": "Dibujá las cinco capas en voz alta. Preguntá qué pasa si la base acepta conexiones desde Internet.",
        },
        {
            "tipo": "contenido",
            "insignia": "Privilegio · 4 min",
            "titulo": "Mínimo privilegio acota el daño de una cuenta tomada.",
            "columnas": 3,
            "tarjetas": [
                {"titulo": "Persona", "texto": "ana.rios consulta fichas. No administra el servidor ni el motor de base."},
                {"titulo": "Aplicación", "texto": "El portal se conecta a la base con un usuario que lee y escribe las tablas del padrón, no con el administrador del motor."},
                {"titulo": "Proceso", "texto": "El servicio web corre con una cuenta de sistema propia, sin permiso de instalar software ni de leer copias de respaldo."},
            ],
            "aviso": "Un permiso extra 'para no trabar el despliegue' queda disponible también para quien use esa cuenta después.",
            "nota": "Relacioná con la clase anterior: autenticar a ana.rios no le da privilegios de administración.",
        },
        {
            "tipo": "contenido",
            "insignia": "Inyección · 5 min",
            "titulo": "Hay inyección cuando un dato de afuera se interpreta como instrucción.",
            "definicion": "<strong>Mecanismo:</strong> la aplicación arma una consulta o un comando pegando texto que vino del usuario. El motor deja de tratar ese texto solo como dato y ejecuta parte como instrucción. El mismo error aparece en SQL, en comandos del sistema o en filtros de búsqueda.",
            "columnas": 2,
            "tarjetas": [
                {"estilo": "alerta", "titulo": "Qué se rompe", "texto": "El atacante no necesita la contraseña de la base. Usa el canal previsto, el formulario, para que el motor haga otra cosa: leer de más, cambiar un registro o saltarse un filtro."},
                {"estilo": "ok", "titulo": "Defensa", "items": ["Consultas parametrizadas: la instrucción y el dato viajan separados", "Validar tipo y rango en el servidor", "Cuenta de base con mínimo privilegio", "Errores internos fuera de la respuesta al usuario"]},
            ],
            "aviso": "Filtrar comillas en el navegador no alcanza. La validación que cuenta es la del servidor, y la consulta no se arma por concatenación.",
            "nota": "Explicá el mecanismo y la defensa. No escribas ni pidas cadenas de prueba. Si alguien propone 'probar en el portal real', cortá: el sistema es ficticio y no se ataca.",
        },
        {
            "tipo": "contenido",
            "insignia": "XSS · 5 min",
            "titulo": "XSS ocurre cuando el navegador trata un dato como marcado.",
            "definicion": "<strong>Mecanismo:</strong> la página inserta texto no confiable en el HTML sin codificarlo. El navegador de quien mira interpreta ese texto como marcado o script y lo ejecuta en el origen del Portal Norte, con la sesión de esa persona.",
            "columnas": 2,
            "tarjetas": [
                {"titulo": "Dónde entra", "texto": "Un campo de comentario, un nombre de ficha o un parámetro de la URL que la aplicación vuelve a mostrar. Si se guarda, afecta a quien abra esa ficha después."},
                {"estilo": "ok", "titulo": "Defensa", "items": ["Codificar la salida según el contexto: HTML, atributo o script", "Tratar el dato como texto, no como HTML", "Content-Security-Policy como capa extra", "Cookie de sesión HttpOnly"]},
            ],
            "aviso": "Escapar al mostrar es distinto de validar al guardar. Un dato válido para la base puede seguir siendo peligroso si se pega crudo en la página.",
            "nota": "No muestres un payload. Alcanza con 'el navegador ejecuta lo que cree que es marcado'. Relacioná HttpOnly con la clase de sesiones.",
        },
        {
            "tipo": "contenido",
            "insignia": "CSRF y acceso · 5 min",
            "titulo": "La cookie viaja sola. El identificador del recurso no autoriza.",
            "columnas": 2,
            "tarjetas": [
                {"titulo": "CSRF", "texto": "El navegador adjunta la cookie de sesión a pedidos hacia el Portal Norte. Si otro sitio dispara una acción y el servidor solo mira la cookie, se ejecuta un cambio que la persona no pidió en esa pantalla."},
                {"estilo": "ok", "titulo": "Defensa CSRF", "texto": "Token anti-CSRF ligado a la sesión, cookies SameSite y confirmación en acciones sensibles. El servidor rechaza el pedido que no trae esa prueba."},
                {"titulo": "Control de acceso roto", "texto": "ana.rios abre /ficha?id=1842. El servidor entrega ese registro porque el número vino en la URL, sin comprobar que la sesión pueda verlo."},
                {"estilo": "ok", "titulo": "Defensa de acceso", "texto": "Autorizar en el servidor en cada pedido, con la identidad de la sesión. El identificador del recurso no es una prueba de permiso."},
            ],
            "aviso": "Ocultar el botón en la interfaz no es control de acceso. El pedido directo al servidor tiene que fallar igual.",
            "nota": "No armes un formulario de ataque. El ejemplo de id=1842 es ficticio y alcanza para el control de acceso.",
        },
        {
            "tipo": "contenido",
            "insignia": "Actividad · 8 min",
            "titulo": "Marcá exposición, zona y fallo de autorización.",
            "texto": "Diagrama ficticio: Internet llega al firewall; el firewall publica 443 y también 3306; la web concatena el campo socio en la consulta; /ficha?id= muestra cualquier número si hay sesión.",
            "columnas": 2,
            "tarjetas": [
                {"titulo": "1. Superficie", "texto": "¿Qué no debería verse desde Internet?"},
                {"titulo": "2. Segmentación", "texto": "¿Dónde tendría que quedar el motor de base?"},
                {"titulo": "3. Inyección", "texto": "¿Qué cambia si la consulta pasa a ser parametrizada?"},
                {"titulo": "4. Acceso", "texto": "¿Qué tiene que comprobar el servidor al abrir /ficha?id=1842?"},
            ],
            "opciones": [
                {"texto": "Si hay sesión, cualquier id de ficha es válido.", "correcta": False, "mal": "La sesión identifica. La autorización decide si esa identidad puede ver ese registro."},
                {"texto": "3306 no se publica; la consulta va parametrizada; el servidor autoriza el id contra la sesión.", "correcta": True, "ok": "Correcto. Cerrás superficie, separás la instrucción del dato y autorizás en el servidor."},
                {"texto": "Alcanza con ocultar el enlace a las fichas ajenas en el menú.", "correcta": False, "mal": "El menú no controla un pedido directo al servidor."},
            ],
            "nota": "Respuestas: 1 y 2, el puerto 3306 y la base en red interna; 3, el dato deja de interpretarse como SQL; 4, que la sesión pueda ver 1842. Cinco minutos de trabajo, tres de puesta en común.",
        },
        {
            "tipo": "contenido",
            "insignia": "Cierre · 3 min",
            "titulo": "Ticket de salida",
            "columnas": 3,
            "tarjetas": [
                {"titulo": "Superficie", "texto": "Un elemento del Portal Norte que no debería estar publicado."},
                {"titulo": "Mínimo privilegio", "texto": "Un permiso que la aplicación no necesita."},
                {"titulo": "Una defensa", "texto": "Parametrizar, codificar la salida, token CSRF o autorizar el id en el servidor."},
            ],
            "aviso": "Una respuesta por punto, en el chat.",
            "nota": "Cerrá con superficie, segmentación, privilegio y autorización en el servidor.",
        },
    ],
})

CLASES.append({
    "archivo": "deteccion-respuesta-incidentes.html",
    "titulo_pagina": "Detección y respuesta a incidentes · Avanzado",
    "descripcion": "Clase de 45 minutos sobre logs, monitoreo, malware a nivel conceptual, copias de respaldo, endurecimiento y respuesta a incidentes.",
    "etiqueta": "AVANZADO · INCIDENTES",
    "volver": "ciberseguridad-avanzada.html",
    "diapositivas": [
        portada(
            NIVEL,
            DURACION,
            "Clase 3 de 3 · 45 minutos",
            "Detección y respuesta<br>a incidentes",
            "Sin registros con hora común, un incidente se reconstruye tarde y mal.",
            "Detectar es comparar lo que ocurre con lo esperable. Responder es contener, erradicar, recuperar y dejar el proceso mejor que antes.",
            "El caso del Portal Norte es ficticio. No se analizan equipos reales ni muestras de malware.",
            [
                "Definir qué registrar, cómo conservar logs y para qué sirve el monitoreo.",
                "Describir comportamientos de malware a nivel conceptual y señales de detección.",
                "Explicar copias de respaldo y endurecimiento como medidas de impacto y de superficie.",
                "Ordenar las fases de respuesta a un incidente.",
            ],
            [
                "Logs, retención e integridad de registros.",
                "Monitoreo y alertas con dueño.",
                "Malware: comportamientos y detección conceptual.",
                "Copias de respaldo, endurecimiento y fases de respuesta.",
            ],
            AVISO_FICHA,
            "Si alguien trae un caso real, pedí que lo anonimice. No se descargan archivos sospechosos.",
        ),
        {
            "tipo": "contenido",
            "insignia": "Logs · 5 min",
            "titulo": "Un log sirve si tiene tiempo, actor, origen y evento.",
            "columnas": 2,
            "tarjetas": [
                {"titulo": "Qué registrar", "items": ["Autenticaciones fallidas y exitosas", "Cambios de privilegio y de correo de recuperación", "Acceso a datos sensibles", "Cambios de configuración y de reglas de firewall"]},
                {"titulo": "Condiciones para usarlo", "items": ["Relojes sincronizados con NTP", "Copia fuera del equipo que genera el log", "Retención definida", "Acceso de lectura restringido: el log puede tener datos personales"]},
            ],
            "codigo": "2026-04-12T02:16:04Z portal-norte auth ok user=ana.rios src=203.0.113.40\n2026-04-12T02:18:11Z portal-norte perfil cambio=correo user=ana.rios\n2026-04-12T02:40:55Z portal-norte export padron filas=412 user=ana.rios",
            "aviso": "Si el único log está en el servidor comprometido, hay que asumir que pudo alterarse. Por eso se envía a un sistema aparte.",
            "nota": "Las direcciones 203.0.113.0/24 son de documentación. El extracto es ficticio. Pedí qué falta: todavía no sabemos si el login de las 02:16 era esperable.",
        },
        {
            "tipo": "contenido",
            "insignia": "Monitoreo · 5 min",
            "titulo": "Monitorear es comparar la señal con una línea de base.",
            "definicion": "<strong>Monitoreo:</strong> observar métricas y logs de forma continua. <strong>Alerta:</strong> un umbral que alguien tiene que atender. Sin destinatario y sin acción, la alerta es ruido.",
            "columnas": 2,
            "tarjetas": [
                {"titulo": "Señales útiles", "items": ["Muchos fallos de login en poco tiempo", "Un servicio nuevo escuchando", "Una exportación masiva fuera de horario", "Un certificado próximo a vencer"]},
                {"titulo": "Falsos positivos", "texto": "Una alerta sin incidente. Si se disparan de más, el equipo deja de mirarlas. El umbral se ajusta con la línea de base del Portal Norte, no con un número copiado de otro lado."},
            ],
            "aviso": "Detectar tarde suele ser un problema de registro o de dueño de la alerta, no de falta de una herramienta nueva.",
            "nota": "Preguntá quién atendería a las 02:16 un login exitoso después de 18 fallos. Si nadie, el monitoreo no está cerrado.",
        },
        {
            "tipo": "contenido",
            "insignia": "Malware · 5 min",
            "titulo": "El malware se describe por lo que hace en el equipo y en la red.",
            "flujo": [
                {"titulo": "Entrada", "texto": "Adjunto, credencial robada o servicio expuesto."},
                {"titulo": "Persistencia", "texto": "Queda después de reiniciar."},
                {"titulo": "Privilegio", "texto": "Pasa de usuario común a más permisos."},
                {"titulo": "Movimiento", "texto": "Usa la red interna hacia otros equipos."},
                {"titulo": "Acción", "texto": "Robo de datos, cifrado de archivos u otro uso del equipo."},
            ],
            "columnas": 2,
            "tarjetas": [
                {"titulo": "Señales", "texto": "Proceso desconocido, conexión saliente rara, archivos que cambian de extensión en masa, cuenta que inicia sesión fuera de horario."},
                {"titulo": "Límite de esta clase", "texto": "Miramos comportamiento y detección. No se analiza una muestra, no se reproduce el código y no se practica ocultamiento."},
            ],
            "aviso": "Un antivirus suma una capa. No reemplaza parches, mínimo privilegio ni copias de respaldo fuera del equipo.",
            "nota": "Si preguntan cómo se escribe o se esconde, volvé a comportamiento y defensa. No hay laboratorio de muestras.",
        },
        {
            "tipo": "contenido",
            "insignia": "Respaldos · 5 min",
            "titulo": "Una copia en el mismo servidor no sobrevive al cifrado de ese disco.",
            "columnas": 2,
            "tarjetas": [
                {"titulo": "3-2-1", "texto": "Tres copias, en dos tipos de medio, una fuera del sitio. El número ordena la conversación; lo que importa es que un solo incidente no borre todas."},
                {"titulo": "Restauración", "texto": "Hay que probarla. Un respaldo que nunca se restauró es una hipótesis. El tiempo de restauración también se mide: un padrón que vuelve en cuatro días no cubre la operación."},
                {"titulo": "Versiones", "texto": "Si el cifrado ocurre y después corre la copia, la última versión también queda cifrada. Hace falta una versión anterior."},
                {"titulo": "Cuentas", "texto": "Las copias se escriben y se leen con cuentas distintas a las de producción. Si la aplicación puede borrar el respaldo, el respaldo no está separado."},
            ],
            "aviso": "El respaldo cubre disponibilidad e integridad de los datos. No reemplaza la investigación de cómo entraron.",
            "nota": "Relacioná con ransomware solo a nivel de impacto: archivos cifrados y copias alcanzables. No describas el binario.",
        },
        {
            "tipo": "contenido",
            "insignia": "Endurecimiento · 4 min",
            "titulo": "Endurecer es dejar menos servicio, menos cuenta y menos permiso.",
            "columnas": 2,
            "tarjetas": [
                {"titulo": "Sistema y servicios", "items": ["Instalar solo lo necesario", "Actualizar sistema, servicios y dependencias", "Cerrar puertos y cuentas sin uso", "Cambiar valores por defecto: usuarios, rutas, banners"]},
                {"titulo": "Accesos", "items": ["MFA en paneles y acceso remoto", "SSH fuera de Internet", "Cuentas nominadas, no compartidas", "Registro de cambios de configuración"]},
            ],
            "aviso": "Cada medida baja superficie o impacto. Un checklist sin dueño no endurece nada.",
            "nota": "Pedí una medida de la clase 2 y una de esta: por ejemplo, sacar 3306 de Internet y activar MFA en el panel.",
        },
        {
            "tipo": "contenido",
            "insignia": "Respuesta · 6 min",
            "titulo": "La respuesta tiene fases. El orden evita perder evidencia y reabrir el incidente.",
            "capas": [
                {"titulo": "1. Preparación", "texto": "Inventario, contactos, copias, umbrales y un procedimiento escrito antes del incidente."},
                {"titulo": "2. Detección y análisis", "texto": "Confirmar que hay incidente, alcance, sistemas tocados y evidencia disponible."},
                {"titulo": "3. Contención", "texto": "Limitar el daño: aislar un equipo, revocar sesiones, deshabilitar una cuenta."},
                {"titulo": "4. Erradicación", "texto": "Sacar la causa: credencial, malware, regla abierta, versión vulnerable."},
                {"titulo": "5. Recuperación", "texto": "Volver a operar desde un estado conocido, con monitoreo reforzado."},
                {"titulo": "6. Lecciones", "texto": "Qué falló en detección o en proceso, y qué se cambia en preparación."},
            ],
            "aviso": "Contener no es lo mismo que borrar rastros. Si hace falta investigar, se preservan logs y discos antes de reinstalar.",
            "nota": "Usá el orden de NIST SP 800-61 como referencia de trabajo, sin presentarlo como norma de ANEP. Preguntá por qué reinstalar primero complica el análisis.",
        },
        {
            "tipo": "contenido",
            "insignia": "Actividad · 8 min",
            "titulo": "Ordená el incidente ficticio del Portal Norte.",
            "texto": "02:14 dieciocho fallos de login de ana.rios desde 203.0.113.40. 02:16 login exitoso. 02:18 cambia el correo de recuperación. 02:40 exporta el padrón. 03:05 la copia que estaba en el mismo servidor aparece cifrada.",
            "columnas": 2,
            "tarjetas": [
                {"titulo": "Detección", "texto": "¿Qué alerta tendría que haber saltado a las 02:16?"},
                {"titulo": "Contención", "texto": "¿Qué se revoca o se aísla primero?"},
                {"titulo": "Respaldo", "texto": "¿Por qué esa copia no alcanzó?"},
                {"titulo": "Lecciones", "texto": "¿Qué cambia en preparación?"},
            ],
            "opciones": [
                {"texto": "Reinstalar a las 02:20 y seguir, sin guardar logs.", "correcta": False, "mal": "Sin evidencia no se sabe el alcance. Primero se contiene y se preserva."},
                {"texto": "Revocar sesiones de ana.rios, deshabilitar la cuenta, preservar logs y restaurar desde una copia fuera del servidor.", "correcta": True, "ok": "Correcto. Contención, evidencia y una copia que el cifrado del servidor no alcanza."},
                {"texto": "Esperar al lunes porque el padrón ya se exportó.", "correcta": False, "mal": "La cuenta sigue activa y las sesiones también. La contención no espera."},
            ],
            "nota": "Respuestas: alerta por fallos seguidos de éxito y cambio de correo; revocar sesión y cuenta; la copia estaba en el mismo servidor y sin versión anterior útil; MFA, umbral de login y 3-2-1. Cinco minutos de trabajo.",
        },
        {
            "tipo": "contenido",
            "insignia": "Cierre · 3 min",
            "titulo": "Ticket de salida",
            "columnas": 3,
            "tarjetas": [
                {"titulo": "Un log", "texto": "Un evento que el Portal Norte tiene que registrar."},
                {"titulo": "Una medida", "texto": "Endurecimiento o respaldo, con el motivo."},
                {"titulo": "Las fases", "texto": "Nombralas en orden, de preparación a lecciones."},
            ],
            "aviso": "Tres líneas en el chat. Sin datos de sistemas reales.",
            "nota": "Cerrá con registro, copia fuera del equipo y el orden de las fases.",
        },
    ],
})


def main():
    for clase in CLASES:
        generar_clase(clase)


if __name__ == "__main__":
    main()
