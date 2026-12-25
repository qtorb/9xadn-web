"use strict";
// demo-hub: simulació interactiva de 3 escenes del Hub (dades d'exemple, projecte Tramuntana).
// No es connecta a cap assistent ni desa res: només canvia l'estat visual del diagrama.
(function () {
  const root = document.getElementById("demo-hub");
  if (!root) return;
  const win = root.querySelector(".hub-win");
  const tabs = Array.from(root.querySelectorAll(".dh-tab"));
  const live = root.querySelector(".dh-live");
  const codi = (document.documentElement.getAttribute("lang") || "ca").toLowerCase().slice(0, 2);
  const MSG = {
    ca: { escena: "Escena", aprovat: "Has aprovat aquesta proposta", rebutjat: "Has rebutjat aquesta proposta", pausat: "Coordinació pausada", reinici: "La simulació torna a l’escena 1" },
    es: { escena: "Escena", aprovat: "Has aprobado esta propuesta", rebutjat: "Has rechazado esta propuesta", pausat: "Coordinación pausada", reinici: "La simulación vuelve a la escena 1" },
    en: { escena: "Scene", aprovat: "You approved this proposal", rebutjat: "You rejected this proposal", pausat: "Coordination paused", reinici: "The simulation is back at scene 1" },
  };
  const M = MSG[codi] || MSG.ca;
  let escena = 1;
  let decisio = null;

  function mostra(n, focus) {
    escena = n;
    if (n !== 3) decisio = null;
    win.dataset.escena = String(n);
    if (decisio) win.dataset.decisio = decisio; else delete win.dataset.decisio;
    tabs.forEach((t) => {
      const on = Number(t.dataset.escena) === n;
      t.setAttribute("aria-selected", on ? "true" : "false");
      t.tabIndex = on ? 0 : -1;
    });
    const panell = root.querySelector(".dh-panell");
    if (panell) panell.setAttribute("aria-labelledby", "dh-tab-" + n);
    if (focus) tabs[n - 1].focus();
  }

  function anuncia(text) {
    if (live) live.textContent = text;
  }

  tabs.forEach((t, i) => {
    t.addEventListener("click", () => {
      mostra(Number(t.dataset.escena));
      anuncia(M.escena + " " + t.dataset.escena + ": " + t.dataset.nom);
    });
    t.addEventListener("keydown", (e) => {
      let j = null;
      if (e.key === "ArrowRight" || e.key === "ArrowDown") j = (i + 1) % tabs.length;
      if (e.key === "ArrowLeft" || e.key === "ArrowUp") j = (i - 1 + tabs.length) % tabs.length;
      if (e.key === "Home") j = 0;
      if (e.key === "End") j = tabs.length - 1;
      if (j === null) return;
      e.preventDefault();
      mostra(Number(tabs[j].dataset.escena), true);
      anuncia(M.escena + " " + tabs[j].dataset.escena + ": " + tabs[j].dataset.nom);
    });
  });

  root.querySelectorAll("[data-ves]").forEach((b) => {
    b.addEventListener("click", () => {
      const n = Number(b.dataset.ves);
      mostra(n, true);
      anuncia(M.escena + " " + n + ": " + tabs[n - 1].dataset.nom);
    });
  });

  root.querySelectorAll("[data-decisio]").forEach((b) => {
    b.addEventListener("click", () => {
      decisio = b.dataset.decisio;
      win.dataset.decisio = decisio;
      const txt = decisio === "aprovat" ? M.aprovat : decisio === "rebutjat" ? M.rebutjat : M.pausat;
      anuncia(txt);
      const res = root.querySelector('.dh-res[data-res="' + decisio + '"]');
      if (res) res.focus();
    });
  });

  root.querySelectorAll("[data-reinicia]").forEach((b) => {
    b.addEventListener("click", () => {
      decisio = null;
      mostra(1, true);
      anuncia(M.reinici);
    });
  });

  root.classList.add("dh-js");
  mostra(1);
})();
