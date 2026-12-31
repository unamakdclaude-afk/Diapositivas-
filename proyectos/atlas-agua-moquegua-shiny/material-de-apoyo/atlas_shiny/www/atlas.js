// Cambio de pestañas. Todo lo demás (filtros, mapa, gráficos y tabla) lo hace Shiny
// en app.R; los gráficos son de ggplot2.
function mostrar(id) {
  var vista = document.getElementById(id);
  if (!vista || !vista.classList.contains("vista")) id = "inicio";
  document.querySelectorAll(".vista").forEach(function (v) {
    v.classList.toggle("oculta", v.id !== id);
  });
  document.querySelectorAll("#menu a").forEach(function (a) {
    a.classList.toggle("on", a.getAttribute("href") === "#" + id);
  });
  document.body.classList.toggle("en-inicio", id === "inicio");
  window.scrollTo(0, 0);
  window.dispatchEvent(new Event("resize"));   // el mapa ajusta su tamaño
}

// Guarda la pestaña en la dirección, para que funcione el botón Atrás del navegador
function abrir(id) {
  if (location.hash !== "#" + id) history.pushState(null, "", "#" + id);
  mostrar(id);
}

// Sirve también para los enlaces que Shiny crea después, como "Ver gráficos"
document.addEventListener("click", function (e) {
  var a = e.target.closest('a[href^="#"]');
  if (!a || a.getAttribute("href") === "#") return;
  e.preventDefault();
  abrir(a.getAttribute("href").slice(1));
});
window.addEventListener("popstate", function () { mostrar(location.hash.slice(1)); });
if (location.hash) mostrar(location.hash.slice(1));
// El navegador baja solo hasta el ancla y taparía los filtros: se vuelve arriba
window.addEventListener("load", function () {
  setTimeout(function () { window.scrollTo(0, 0); }, 0);
});

// app.R pide abrir el mapa al pulsar "Ver" en el directorio
Shiny.addCustomMessageHandler("ir_a", abrir);
