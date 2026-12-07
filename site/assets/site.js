"use strict";

const watch = "https://www.youtube.com/watch?v=LJ_hK7-59F0";
const player = document.getElementById("player");

if (player) {
  const fallback = document.getElementById("enlace-original");
  const startButton = document.getElementById("reproducir");
  const links = [...document.querySelectorAll("[data-time]")];
  const duration = 24 * 60 + 58;
  const format = seconds => [Math.floor(seconds / 60), seconds % 60]
    .map(value => String(value).padStart(2, "0")).join(":");

  function startTime() {
    const t = Number(new URL(location.href).searchParams.get("t"));
    return Number.isInteger(t) && t >= 0 && t < duration ? t : 0;
  }
  function mark(t) {
    fallback.href = watch + "&t=" + t + "s";
    const active = links.filter(link => Number(link.dataset.time) <= t).at(-1);
    links.forEach(link => {
      if (link === active) link.setAttribute("aria-current", "time");
      else link.removeAttribute("aria-current");
    });
    if (startButton.isConnected) {
      startButton.href = fallback.href;
      document.getElementById("punto-inicio").textContent = "Desde " + format(t) + " · Duración 24:58";
    }
  }
  function play(t, updateUrl) {
    if (updateUrl) {
      const url = new URL(location.href);
      url.searchParams.set("t", t);
      url.hash = "entrevista";
      history.replaceState(null, "", url);
    }
    mark(t);
    const frame = document.createElement("iframe");
    frame.src = "https://www.youtube-nocookie.com/embed/LJ_hK7-59F0?playsinline=1&autoplay=1&start=" + t;
    frame.title = "Entrevista a Román Maniglia desde " + format(t);
    frame.allow = "autoplay; encrypted-media; picture-in-picture; fullscreen";
    frame.referrerPolicy = "strict-origin-when-cross-origin";
    frame.allowFullscreen = true;
    frame.loading = "lazy";
    player.replaceChildren(frame);
    document.getElementById("video-status").textContent = "Reproductor abierto en " + format(t);
  }
  const ordinary = event => !event.metaKey && !event.ctrlKey && !event.shiftKey && !event.altKey;
  mark(startTime());
  startButton.addEventListener("click", event => {
    if (!ordinary(event)) return;
    event.preventDefault();
    play(startTime(), false);
    player.firstElementChild.focus();
  });
  links.forEach(link => link.addEventListener("click", event => {
    if (!ordinary(event)) return;
    event.preventDefault();
    play(Number(link.dataset.time), true);
    player.scrollIntoView({block: "nearest"});
  }));
}

const searchForm = document.getElementById("document-search");
if (searchForm) {
  const field = searchForm.elements.q;
  const results = document.getElementById("search-results");
  const status = document.getElementById("search-status");
  const normalize = value => value.normalize("NFD").replace(/[\u0300-\u036f]/g, "").toLowerCase();
  const index = fetch("datos/busqueda.json").then(response => {
    if (!response.ok) throw new Error("Índice no disponible");
    return response.json();
  }).catch(() => null);
  let revision = 0;

  async function render() {
    const id = ++revision;
    const query = field.value.trim();
    const terms = normalize(query).split(/\s+/).filter(Boolean);
    const data = await index;
    if (id !== revision) return;
    results.replaceChildren();
    if (!data) {
      status.textContent = "El índice requiere una conexión al servidor del sitio. Puedes consultar el índice de capítulos.";
      return;
    }
    if (!terms.length) {
      status.textContent = "Escribe una palabra o expresión para consultar la investigación.";
      return;
    }
    const matches = data.filter(record => {
      const content = normalize(record.titulo + " " + record.tema + " " + record.texto);
      return terms.every(term => content.includes(term));
    });
    status.textContent = matches.length + (matches.length === 1 ? " documento encontrado." : " documentos encontrados.");
    for (const record of matches) {
      const item = document.createElement("li");
      const label = document.createElement("small");
      label.textContent = record.tema;
      const link = document.createElement("a");
      link.href = record.ruta;
      link.textContent = record.titulo;
      const normalized = normalize(record.texto);
      const offset = Math.max(0, normalized.indexOf(terms[0]) - 60);
      const p = document.createElement("p");
      p.textContent = (offset ? "… " : "") + record.texto.slice(offset, offset + 200).trim() + "…";
      item.append(label, link, p);
      results.append(item);
    }
  }
  field.value = new URL(location.href).searchParams.get("q") || "";
  field.addEventListener("input", render);
  searchForm.addEventListener("submit", event => {
    event.preventDefault();
    const url = new URL(location.href);
    url.searchParams.set("q", field.value.trim());
    history.replaceState(null, "", url);
    render();
  });
  render();
}

/* Navegación móvil: centrar pestaña activa y colapsar índice lateral en pantallas pequeñas */
const activeNav = document.querySelector(".topnav a[aria-current]");
if (activeNav && window.matchMedia("(max-width: 700px)").matches) {
  activeNav.scrollIntoView({ inline: "center", block: "nearest" });
}

const sidebarDrawer = document.querySelector(".sidebar-drawer");
if (sidebarDrawer) {
  const mq = window.matchMedia("(max-width: 980px)");
  const syncDrawer = () => { sidebarDrawer.open = !mq.matches; };
  syncDrawer();
  mq.addEventListener("change", syncDrawer);
}

/* Visor a pantalla completa con zoom (100%–300%) para los 19 diagramas y 15 gráficas */
(() => {
  const figures = [...document.querySelectorAll("figure.chapter-figure, figure.front-figure, figure#atlas-figure")];
  if (!figures.length) return;

  const dialog = document.createElement("dialog");
  dialog.className = "figure-lightbox";
  dialog.setAttribute("aria-label", "Visor ampliado de figura");
  dialog.innerHTML =
    '<div class="lb-bar">' +
      '<div class="lb-title" id="lb-title"></div>' +
      '<div class="lb-controls" role="group" aria-label="Controles de zoom">' +
        '<button type="button" class="lb-btn" data-zoom="out" aria-label="Reducir zoom">−</button>' +
        '<span class="lb-pct" id="lb-pct" aria-live="polite">100 %</span>' +
        '<button type="button" class="lb-btn" data-zoom="in" aria-label="Aumentar zoom">+</button>' +
        '<button type="button" class="lb-btn" data-zoom="reset">Ajustar</button>' +
        '<button type="button" class="lb-btn lb-close" data-zoom="close" aria-label="Cerrar visor">Cerrar ✕</button>' +
      '</div>' +
    '</div>' +
    '<div class="lb-stage" id="lb-stage" tabindex="0"><div class="lb-canvas" id="lb-canvas"></div></div>' +
    '<p class="lb-hint">Use + / − para acercar hasta 300 % o deslice para recorrer los detalles.</p>';
  document.body.append(dialog);

  const lbTitle = dialog.querySelector("#lb-title");
  const lbPct = dialog.querySelector("#lb-pct");
  const lbStage = dialog.querySelector("#lb-stage");
  const lbCanvas = dialog.querySelector("#lb-canvas");
  let scale = 100;
  let lastTrigger = null;

  function applyScale(next) {
    scale = Math.max(100, Math.min(300, next));
    lbCanvas.style.width = scale + "%";
    lbPct.textContent = scale + " %";
  }

  function openFigure(fig, trigger) {
    const media = fig.querySelector(".figure-media svg, .figure-media img, #series-chart svg, svg.cover-chart");
    if (!media) return;
    lastTrigger = trigger || null;
    const heading = fig.querySelector("h2, h3");
    lbTitle.textContent = heading ? heading.textContent.trim() : "Figura ampliada";
    const clone = media.cloneNode(true);
    if (clone.tagName.toLowerCase() === "svg") {
      clone.removeAttribute("tabindex");
      clone.style.width = "100%";
      clone.style.height = "auto";
    } else if (clone.tagName.toLowerCase() === "img") {
      clone.style.width = "100%";
      clone.style.height = "auto";
    }
    lbCanvas.replaceChildren(clone);
    applyScale(window.matchMedia("(max-width: 700px)").matches ? 150 : 100);
    if (typeof dialog.showModal === "function") dialog.showModal();
    else dialog.setAttribute("open", "");
    lbStage.scrollTo(0, 0);
  }

  function closeLightbox() {
    if (dialog.open && typeof dialog.close === "function") dialog.close();
    else dialog.removeAttribute("open");
    if (lastTrigger && lastTrigger.isConnected) lastTrigger.focus();
  }

  dialog.addEventListener("click", event => {
    const btn = event.target.closest("[data-zoom]");
    if (btn) {
      const action = btn.dataset.zoom;
      if (action === "in") applyScale(scale + 50);
      else if (action === "out") applyScale(scale - 50);
      else if (action === "reset") applyScale(100);
      else if (action === "close") closeLightbox();
      return;
    }
    if (event.target === dialog) closeLightbox();
  });

  dialog.addEventListener("keydown", event => {
    if (event.key === "+" || event.key === "=") { event.preventDefault(); applyScale(scale + 50); }
    else if (event.key === "-") { event.preventDefault(); applyScale(scale - 50); }
    else if (event.key === "0") { event.preventDefault(); applyScale(100); }
  });

  lbStage.addEventListener("dblclick", () => applyScale(scale > 100 ? 100 : 200));

  for (const fig of figures) {
    const btn = document.createElement("button");
    btn.type = "button";
    btn.className = "fig-zoom-btn";
    const titleText = fig.querySelector("h2, h3")?.textContent?.trim() || "figura";
    btn.innerHTML = '<span aria-hidden="true">⤢</span> Ampliar con zoom';
    btn.setAttribute("aria-label", "Ampliar con zoom: " + titleText);
    btn.addEventListener("click", () => openFigure(fig, btn));

    const mediaWrap = fig.querySelector(".figure-media") || fig.querySelector("#series-chart") || fig.querySelector("svg.cover-chart");
    if (mediaWrap) {
      const bar = document.createElement("div");
      bar.className = "fig-zoom-bar";
      bar.append(btn);
      mediaWrap.after(bar);
    }
  }
})();

/* Indicador discreto de desplazamiento horizontal en tablas anchas */
for (const box of document.querySelectorAll(".table-scroll")) {
  box.setAttribute("tabindex", "0");
}
