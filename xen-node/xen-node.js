"use strict";
// xen-node: detecta el sistema del visitant, canvia de pestanya i copia les ordres.
(function () {
  const BASE = "https://github.com/qtorb/9xadn-web/releases/download/xen-node-v0.1.1/";
  const OS = {
    "windows": { nom: "Windows (amd64)", fitxer: "xen-node-windows-amd64.exe", boto: "Descarrega per a Windows", suma: "78902b2e3939e8854f62e6606a0e342d099436c423d5fc1825d8375afa7825b4", guia: "windows" },
    "mac-arm": { nom: "macOS · Apple Silicon (arm64)", fitxer: "xen-node-darwin-arm64", boto: "Descarrega per a macOS", suma: "e84f882588f43a20dad7fa93f2cfe625ec30b7de4d2c6c219f8ef944a88bc61c", guia: "mac" },
    "mac-intel": { nom: "macOS · Intel (amd64)", fitxer: "xen-node-darwin-amd64", boto: "Descarrega per a macOS", suma: "19e0613379deb33df82103c289ec6b93e8edc4db3ec9267c391f68cc4b9c1b48", guia: "mac" },
    "linux": { nom: "Linux (amd64)", fitxer: "xen-node-linux-amd64", boto: "Descarrega per a Linux", suma: "f26f963943d8cbca82b204274ab76d263306ee8d5d859fb2e20b1736c70d1cde", guia: "linux" },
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
