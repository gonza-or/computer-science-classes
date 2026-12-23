/* Navegación de las clases nuevas: botones, teclado y notas del docente. */
var diapositivas = document.querySelectorAll(".diapositiva");
var puntoContenedor = document.getElementById("puntos");
var textoProgreso = document.getElementById("progreso");
var cajaNotas = document.getElementById("notas");
var textoNotas = document.getElementById("textoNotas");
var posicion = 0;
var inicioToque = 0;

for (var indice = 0; indice < diapositivas.length; indice++) {
  var punto = document.createElement("span");
  puntoContenedor.appendChild(punto);
}

function mostrarDiapositiva(nuevaPosicion) {
  if (nuevaPosicion < 0) {
    nuevaPosicion = 0;
  }
  if (nuevaPosicion >= diapositivas.length) {
    nuevaPosicion = diapositivas.length - 1;
  }

  diapositivas[posicion].classList.remove("activa");
  posicion = nuevaPosicion;
  diapositivas[posicion].classList.add("activa");

  var puntos = puntoContenedor.querySelectorAll("span");
  for (var contador = 0; contador < puntos.length; contador++) {
    if (contador === posicion) {
      puntos[contador].classList.add("activo");
    } else {
      puntos[contador].classList.remove("activo");
    }
  }

  textoProgreso.textContent = (posicion + 1) + " / " + diapositivas.length;
  document.getElementById("anterior").disabled = posicion === 0;
  document.getElementById("siguiente").disabled = posicion === diapositivas.length - 1;

  if (cajaNotas.classList.contains("visible")) {
    mostrarNotas();
  }
}

function mostrarNotas() {
  var nota = diapositivas[posicion].getAttribute("data-nota");
  if (nota) {
    textoNotas.textContent = nota;
  } else {
    textoNotas.textContent = "Sin notas para esta diapositiva.";
  }
}

function alternarNotas() {
  if (cajaNotas.classList.contains("visible")) {
    cajaNotas.classList.remove("visible");
  } else {
    mostrarNotas();
    cajaNotas.classList.add("visible");
  }
}

document.getElementById("anterior").onclick = function () {
  mostrarDiapositiva(posicion - 1);
};

document.getElementById("siguiente").onclick = function () {
  mostrarDiapositiva(posicion + 1);
};

document.getElementById("botonNotas").onclick = alternarNotas;

document.addEventListener("keydown", function (evento) {
  var etiqueta = evento.target.tagName;
  if (etiqueta === "INPUT" || etiqueta === "TEXTAREA" || etiqueta === "SELECT") {
    return;
  }
  if (evento.key === "ArrowRight" || evento.key === " ") {
    evento.preventDefault();
    mostrarDiapositiva(posicion + 1);
  }
  if (evento.key === "ArrowLeft") {
    mostrarDiapositiva(posicion - 1);
  }
  if (evento.key === "n" || evento.key === "N") {
    alternarNotas();
  }
});

document.addEventListener("touchstart", function (evento) {
  inicioToque = evento.changedTouches[0].screenX;
}, { passive: true });

document.addEventListener("touchend", function (evento) {
  var diferencia = evento.changedTouches[0].screenX - inicioToque;
  if (diferencia < -55) {
    mostrarDiapositiva(posicion + 1);
  }
  if (diferencia > 55) {
    mostrarDiapositiva(posicion - 1);
  }
}, { passive: true });

/* Preguntas de opción: cada botón indica si es la respuesta correcta. */
var botonesOpcion = document.querySelectorAll(".opcion");
for (var i = 0; i < botonesOpcion.length; i++) {
  botonesOpcion[i].onclick = function () {
    var grupo = this.parentNode;
    var mensaje = grupo.parentNode.querySelector(".mensaje");
    var opciones = grupo.querySelectorAll(".opcion");
    for (var j = 0; j < opciones.length; j++) {
      opciones[j].classList.remove("correcta");
      opciones[j].classList.remove("incorrecta");
    }
    if (this.getAttribute("data-correcta") === "si") {
      this.classList.add("correcta");
      if (mensaje) {
        mensaje.textContent = this.getAttribute("data-ok") || "Correcto.";
      }
    } else {
      this.classList.add("incorrecta");
      if (mensaje) {
        mensaje.textContent = this.getAttribute("data-mal") || "Todavía no. Probá otra opción.";
      }
    }
  };
}

mostrarDiapositiva(0);
