"use strict";
// xen-node: detecta el sistema del visitant, canvia de pestanya i copia les ordres.
(function () {
  const BASE = "https://github.com/qtorb/9xadn-web/releases/download/xen-node-v0.2.1/";
  const OS = {
    "windows": { nom: "Windows (amd64)", fitxer: "xen-node-windows-amd64.exe", boto: "Descarrega per a Windows", suma: "e16e21d0703a2ee692e1eb88b425044f6a99583d1ea07440a14396a6ba8eff20", guia: "windows" },
    "mac-arm": { nom: "macOS · Apple Silicon (arm64)", fitxer: "xen-node-darwin-arm64", boto: "Descarrega per a macOS", suma: "597bfbc8dbb03fbfe61c6abf2fe79ad6b0c6d58508b4b0422ec105a02a14eaa9", guia: "mac" },
    "mac-intel": { nom: "macOS · Intel (amd64)", fitxer: "xen-node-darwin-amd64", boto: "Descarrega per a macOS", suma: "0ed6bfe653ef6be0350e9e3051382e1679cd54671c92eb61622b9f7928b63d1f", guia: "mac" },
    "linux": { nom: "Linux (amd64)", fitxer: "xen-node-linux-amd64", boto: "Descarrega per a Linux", suma: "775e57a0ddabb583db7e54ca39ea1226f18d7014840759cbf53c5340433ec510", guia: "linux" },
  };

  function tria(os, detectat) {
    const o = OS[os];
    if (!o) return;
    for (const t of document.querySelectorAll(".x-tab")) {
      const sel = t.dataset.os === os;
      t.setAttribute("aria-selected", sel ? "true" : "false");
      t.tabIndex = sel ? 0 : -1;
    }
    document.getElementById("dl").setAttribute("aria-labelledby", "tab-" + os);
    document.getElementById("dl-k").textContent = detectat ? "Detectat: el teu sistema" : "Descàrrega";
    document.getElementById("dl-nom").textContent = o.nom;
    document.getElementById("dl-fitxer").textContent = o.fitxer;
    const a = document.getElementById("dl-enllac");
    a.href = BASE + o.fitxer;
    a.firstChild.textContent = o.boto + " ";
    document.getElementById("dl-suma").textContent = o.suma;
    const win = o.guia === "windows";
    document.querySelector('[data-guia="windows"]').hidden = !win;
    document.querySelector('[data-guia="unix"]').hidden = win;
    if (!win) {
      document.querySelector('[data-unix="mac"]').hidden = o.guia !== "mac";
      document.querySelector('[data-unix="linux"]').hidden = o.guia !== "linux";
    }
  }

  function detecta() {
    const ua = navigator.userAgent || "";
    const p = (navigator.userAgentData && navigator.userAgentData.platform) || navigator.platform || "";
    const s = (p + " " + ua).toLowerCase();
    if (/android|iphone|ipad|ipod/.test(s)) return null;
    if (/win/.test(s)) return "windows";
    if (/mac/.test(s)) return "mac-arm";
    if (/linux|x11|cros/.test(s)) return "linux";
    return null;
  }

  async function copia(btn) {
    const pre = document.getElementById(btn.dataset.copia);
    const text = pre ? pre.textContent : "";
    try {
      await navigator.clipboard.writeText(text);
    } catch (e) {
      const ta = document.createElement("textarea");
      ta.value = text;
      ta.setAttribute("readonly", "");
      ta.style.position = "fixed";
      ta.style.opacity = "0";
      document.body.append(ta);
      ta.select();
      try { document.execCommand("copy"); } catch (e2) { /* sense porta-retalls */ }
      ta.remove();
    }
    btn.textContent = "Copiat";
    setTimeout(() => { btn.textContent = "Copia"; }, 1800);
  }

  window.addEventListener("DOMContentLoaded", () => {
    const tabs = Array.from(document.querySelectorAll(".x-tab"));
    for (const t of tabs) t.addEventListener("click", () => tria(t.dataset.os, false));
    document.querySelector(".x-tabs").addEventListener("keydown", (e) => {
      if (e.key !== "ArrowRight" && e.key !== "ArrowLeft") return;
      const i = tabs.indexOf(document.activeElement);
      if (i < 0) return;
      const j = (i + (e.key === "ArrowRight" ? 1 : tabs.length - 1)) % tabs.length;
      tabs[j].focus();
      tria(tabs[j].dataset.os, false);
      e.preventDefault();
    });
    for (const b of document.querySelectorAll(".x-copia")) b.addEventListener("click", () => copia(b));
    const d = detecta();
    tria(d || "windows", !!d);
  });
})();
