/* Abre y cierra la ficha curricular de las clases que ya existían. */
var botonFicha = document.getElementById("fichaBoton");
var panelFicha = document.getElementById("fichaPanel");

if (botonFicha && panelFicha) {
  botonFicha.onclick = function () {
    if (panelFicha.classList.contains("abierta")) {
      panelFicha.classList.remove("abierta");
    } else {
      panelFicha.classList.add("abierta");
    }
  };
}
