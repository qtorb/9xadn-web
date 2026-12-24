"use strict";
// xen-node: detecta si el visitant és en un mòbil o tauleta, o el sistema de l'ordinador,
// canvia la descàrrega i copia l'enllaç o les ordres.
(function () {
  const BASE = "https://github.com/qtorb/9xadn-web/releases/download/xen-node-v0.2.2/";
  const ENLLAC = "https://9xadn.com/xen-node/";
  const OS = {
    "windows": { nom: "Windows", fitxer: "xen-node-windows-amd64.exe", boto: "Descarrega per a Windows", avis: "windows" },
    "mac-arm": { nom: "macOS · Apple Silicon", fitxer: "xen-node-darwin-arm64", boto: "Descarrega per a macOS", avis: "mac" },
    "mac-intel": { nom: "macOS · Intel", fitxer: "xen-node-darwin-amd64", boto: "Descarrega per a macOS", avis: "mac" },
    "linux": { nom: "Linux", fitxer: "xen-node-linux-amd64", boto: "Descarrega per a Linux", avis: "" },
  };

  function tria(os, detectat) {
    const o = OS[os];
    if (!o) return;
    for (const b of document.querySelectorAll(".x-tria")) {
      b.setAttribute("aria-pressed", b.dataset.os === os ? "true" : "false");
    }
    document.getElementById("dl-k").textContent = detectat ? "Detectat: el teu sistema" : "Descàrrega per a";
    document.getElementById("dl-nom").textContent = o.nom;
    document.getElementById("dl-fitxer").textContent = o.fitxer;
    const a = document.getElementById("dl-enllac");
    a.href = BASE + o.fitxer;
    a.firstChild.textContent = o.boto + " ";
    for (const c of document.querySelectorAll(".x-avis-os")) {
      c.classList.toggle("x-destacat", !!o.avis && c.dataset.avis === o.avis);
    }
  }

  function esMobil() {
    const ua = navigator.userAgent || "";
    const p = (navigator.userAgentData && navigator.userAgentData.platform) || navigator.platform || "";
    const s = (p + " " + ua).toLowerCase();
    if (/android|iphone|ipad|ipod|windows phone|mobile|tablet|silk|kindle/.test(s)) return true;
    if (navigator.userAgentData && navigator.userAgentData.mobile) return true;
    // iPadOS es presenta com un Mac d'escriptori, però té pantalla tàctil.
    if (/mac/.test(s) && navigator.maxTouchPoints > 1) return true;
    return false;
  }

  function detecta() {
    const ua = navigator.userAgent || "";
    const p = (navigator.userAgentData && navigator.userAgentData.platform) || navigator.platform || "";
    const s = (p + " " + ua).toLowerCase();
    if (/win/.test(s)) return "windows";
    if (/mac/.test(s)) return "mac-arm";
    if (/linux|x11|cros/.test(s)) return "linux";
    return null;
  }

  async function escriuPortaretalls(text) {
    try {
      await navigator.clipboard.writeText(text);
      return true;
    } catch (e) {
      const ta = document.createElement("textarea");
      ta.value = text;
      ta.setAttribute("readonly", "");
      ta.style.position = "fixed";
      ta.style.opacity = "0";
      document.body.append(ta);
      ta.select();
      let ok = false;
      try { ok = document.execCommand("copy"); } catch (e2) { ok = false; }
      ta.remove();
      return ok;
    }
  }

  async function copia(btn) {
    const pre = document.getElementById(btn.dataset.copia);
    await escriuPortaretalls(pre ? pre.textContent : "");
    btn.textContent = "Copiat";
    setTimeout(() => { btn.textContent = "Copia"; }, 1800);
  }

  async function copiaEnllac(btn) {
    const ok = await escriuPortaretalls(ENLLAC);
    btn.textContent = ok ? "Enllaç copiat" : "Copia’l a mà: 9xadn.com/xen-node";
    setTimeout(() => { btn.textContent = "Copia l’enllaç"; }, 2400);
  }

  window.addEventListener("DOMContentLoaded", () => {
    for (const b of document.querySelectorAll(".x-tria")) {
      b.addEventListener("click", () => {
        tria(b.dataset.os, false);
        document.getElementById("altres-sys").open = false;
        document.getElementById("dl-enllac").focus();
      });
    }
    for (const b of document.querySelectorAll(".x-copia")) b.addEventListener("click", () => copia(b));
    document.getElementById("copia-enllac").addEventListener("click", (e) => copiaEnllac(e.currentTarget));
    document.getElementById("mostra-dl").addEventListener("click", () => {
      document.getElementById("dl").hidden = false;
      document.getElementById("dl-enllac").focus();
    });

    if (esMobil()) {
      document.getElementById("mobil").hidden = false;
      document.getElementById("dl").hidden = true;
      tria("windows", false);
      document.getElementById("dl-k").textContent = "Descàrrega per a";
      return;
    }
    const d = detecta();
    tria(d || "windows", !!d);
  });
})();
