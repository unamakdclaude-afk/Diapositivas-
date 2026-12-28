// Cambio de pestañas desde el menú. Todo lo demás (filtros, mapa, gráficos y
// tabla) lo maneja Shiny en app.R.
var PESTANAS = ["mapa", "estadisticas", "directorio"];

function mostrar(nombre) {
  var portada = PESTANAS.indexOf(nombre) < 0;
  document.getElementById("view-inicio").classList.toggle("oculta", !portada);
  document.getElementById("panel").classList.toggle("oculta", portada);
  if (!portada) {
    PESTANAS.forEach(function (p) {
      document.getElementById("tab-" + p).classList.toggle("oculta", p !== nombre);
    });
  }
  document.querySelectorAll("#menu a").forEach(function (a) {
    a.classList.toggle("on", a.getAttribute("href") === "#" + nombre);
  });
  document.getElementById("menu").classList.remove("open");
  window.dispatchEvent(new Event("resize"));   // el mapa ajusta su tamaño
  if (nombre === "nosotros") document.getElementById("nosotros").scrollIntoView();
  else window.scrollTo(0, 0);
}

// Cualquier enlace #mapa, #estadisticas, etc. cambia de pestaña, incluso los que
// Shiny crea después
document.addEventListener("click", function (e) {
  var a = e.target.closest('a[href^="#"]');
  if (!a || a.getAttribute("href") === "#") return;
  e.preventDefault();
  mostrar(a.getAttribute("href").slice(1));
});

document.getElementById("burger").onclick = function () {
  document.getElementById("menu").classList.toggle("open");
};

// Tipo: con todos marcados, el primer clic deja solo ese tipo; los siguientes suman
// o quitan. Si no queda ninguno, vuelven todos. Se hace en fase de captura (true)
// para que Shiny lea las casillas ya corregidas.
document.addEventListener("change", function (e) {
  if (!e.target.matches("#tipo input")) return;
  var casillas = Array.from(document.querySelectorAll("#tipo input"));
  var marcadas = casillas.filter(function (c) { return c.checked; }).length;
  if (!e.target.checked && marcadas === casillas.length - 1) {
    casillas.forEach(function (c) { c.checked = c === e.target; });
  } else if (marcadas === 0) {
    casillas.forEach(function (c) { c.checked = true; });
  }
}, true);

// Al elegir una sugerencia se cierra la lista
document.addEventListener("click", function (e) {
  if (e.target.closest(".sugg")) document.activeElement.blur();
});

// app.R pide abrir una pestaña, por ejemplo al pulsar "Ver" en el directorio
Shiny.addCustomMessageHandler("mostrar", mostrar);
