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
