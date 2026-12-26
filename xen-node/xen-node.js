"use strict";
// xen-node: detecta si el visitant és en un mòbil o tauleta, o el sistema de l'ordinador,
// canvia la descàrrega (paquets natius per a macOS i Linux) i copia l'enllaç o les ordres.
// Idioma: el de la pàgina (<html lang="ca|es|en">), amb /xen-node/ en anglès per defecte.
(function () {
  const BASE = "https://github.com/qtorb/9xadn-web/releases/download/xen-node-v0.04.2/";
  const T = {
    ca: {
      enllac: "https://9xadn.com/ca/xen-node/",
      os: {
        "windows": { nom: "Windows", fitxer: "xen-node-windows-amd64.exe", boto: "Descarrega per a Windows", desc: "v0.04.2 · un sol fitxer, sense instal·lador", avis: "windows", pas: "windows" },
        "mac-arm": { nom: "macOS · Apple Silicon", fitxer: "9xADN-macos-apple-silicon.zip", boto: "Descarrega per a macOS", desc: "v0.04.2 · 9xADN.app (.zip)", avis: "mac", pas: "mac" },
        "mac-intel": { nom: "macOS · Intel", fitxer: "9xADN-macos-intel.zip", boto: "Descarrega per a macOS", desc: "v0.04.2 · 9xADN.app (.zip)", avis: "mac", pas: "mac" },
        "linux": { nom: "Linux", fitxer: "9xADN-linux-amd64.deb", boto: "Descarrega per a Linux", desc: "v0.04.2 · .deb per a Ubuntu, Debian i Mint · doble clic per instal·lar", avis: "linux", pas: "linux" },
      },
      detectat: "Detectat: el teu sistema", detectatMac: "Detectat: macOS", quinMac: "Quin Mac tens?", perA: "Descàrrega per a",
      copia: "Copia", copiat: "Copiat",
      copiaEnllac: "Copia l’enllaç", enllacCopiat: "Enllaç copiat", copiaMa: "Copia’l a mà: 9xadn.com/ca/xen-node",
    },
    es: {
      enllac: "https://9xadn.com/es/xen-node/",
      os: {
        "windows": { nom: "Windows", fitxer: "xen-node-windows-amd64.exe", boto: "Descargar para Windows", desc: "v0.04.2 · un solo archivo, sin instalador", avis: "windows", pas: "windows" },
        "mac-arm": { nom: "macOS · Apple Silicon", fitxer: "9xADN-macos-apple-silicon.zip", boto: "Descargar para macOS", desc: "v0.04.2 · 9xADN.app (.zip)", avis: "mac", pas: "mac" },
        "mac-intel": { nom: "macOS · Intel", fitxer: "9xADN-macos-intel.zip", boto: "Descargar para macOS", desc: "v0.04.2 · 9xADN.app (.zip)", avis: "mac", pas: "mac" },
        "linux": { nom: "Linux", fitxer: "9xADN-linux-amd64.deb", boto: "Descargar para Linux", desc: "v0.04.2 · .deb para Ubuntu, Debian y Mint · doble clic para instalar", avis: "linux", pas: "linux" },
      },
      detectat: "Detectado: tu sistema", detectatMac: "Detectado: macOS", quinMac: "¿Qué Mac tienes?", perA: "Descarga para",
      copia: "Copiar", copiat: "Copiado",
      copiaEnllac: "Copiar el enlace", enllacCopiat: "Enlace copiado", copiaMa: "Cópialo a mano: 9xadn.com/es/xen-node",
    },
    en: {
      enllac: "https://9xadn.com/xen-node/",
      os: {
        "windows": { nom: "Windows", fitxer: "xen-node-windows-amd64.exe", boto: "Download for Windows", desc: "v0.04.2 · a single file, no installer", avis: "windows", pas: "windows" },
        "mac-arm": { nom: "macOS · Apple Silicon", fitxer: "9xADN-macos-apple-silicon.zip", boto: "Download for macOS", desc: "v0.04.2 · 9xADN.app (.zip)", avis: "mac", pas: "mac" },
        "mac-intel": { nom: "macOS · Intel", fitxer: "9xADN-macos-intel.zip", boto: "Download for macOS", desc: "v0.04.2 · 9xADN.app (.zip)", avis: "mac", pas: "mac" },
        "linux": { nom: "Linux", fitxer: "9xADN-linux-amd64.deb", boto: "Download for Linux", desc: "v0.04.2 · .deb for Ubuntu, Debian and Mint · double-click to install", avis: "linux", pas: "linux" },
      },
      detectat: "Detected: your system", detectatMac: "Detected: macOS", quinMac: "Which Mac do you have?", perA: "Download for",
      copia: "Copy", copiat: "Copied",
      copiaEnllac: "Copy the link", enllacCopiat: "Link copied", copiaMa: "Copy it manually: 9xadn.com/xen-node",
    },
  };
  const codi = (document.documentElement.getAttribute("lang") || "en").toLowerCase().slice(0, 2);
  const L = T[codi] || T.en;
  const OS = L.os;
  const ENLLAC = L.enllac;

  const macTria = document.getElementById("mac-tria");
  const fitxerLinia = document.querySelector("#dl .fitxer");

  // macOS: el navegador no diu si el Mac és Apple Silicon o Intel.
  // No triem Apple Silicon en silenci: mostrem les dues opcions al mateix nivell.
  function mostraMac() {
    for (const b of document.querySelectorAll(".x-tria")) b.setAttribute("aria-pressed", "false");
    document.getElementById("dl-k").textContent = L.detectatMac;
    document.getElementById("dl-nom").textContent = L.quinMac;
    document.getElementById("dl-enllac").hidden = true;
    if (fitxerLinia) fitxerLinia.hidden = true;
    document.getElementById("linux-alt").hidden = true;
    if (macTria) macTria.hidden = false;
    for (const c of document.querySelectorAll(".x-avis-os")) {
      c.classList.toggle("x-destacat", c.dataset.avis === "mac");
    }
    for (const p of document.querySelectorAll("[data-pas]")) {
      p.hidden = p.dataset.pas !== "mac";
    }
  }

  function tria(os, detectat) {
    const o = OS[os];
    if (!o) return;
    if (macTria) macTria.hidden = true;
    document.getElementById("dl-enllac").hidden = false;
    if (fitxerLinia) fitxerLinia.hidden = false;
    for (const b of document.querySelectorAll(".x-tria")) {
      b.setAttribute("aria-pressed", b.dataset.os === os ? "true" : "false");
    }
    document.getElementById("dl-k").textContent = detectat ? L.detectat : L.perA;
    document.getElementById("dl-nom").textContent = o.nom;
    document.getElementById("dl-fitxer").textContent = o.fitxer;
    const seg = document.getElementById("seguent-fitxer");
    if (seg) seg.textContent = o.fitxer;
    document.getElementById("dl-desc").textContent = o.desc;
    const a = document.getElementById("dl-enllac");
    a.href = BASE + o.fitxer;
    a.firstChild.textContent = o.boto + " ";
    document.getElementById("linux-alt").hidden = os !== "linux";
    for (const c of document.querySelectorAll(".x-avis-os")) {
      c.classList.toggle("x-destacat", c.dataset.avis === o.avis);
    }
    for (const p of document.querySelectorAll("[data-pas]")) {
      p.hidden = p.dataset.pas !== o.pas;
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
    if (/mac/.test(s)) return "mac";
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
    btn.textContent = L.copiat;
    setTimeout(() => { btn.textContent = L.copia; }, 1800);
  }

  async function copiaEnllac(btn) {
    const ok = await escriuPortaretalls(ENLLAC);
    btn.textContent = ok ? L.enllacCopiat : L.copiaMa;
    setTimeout(() => { btn.textContent = L.copiaEnllac; }, 2400);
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
    // Continuïtat després del clic: mostra el pas següent sense afirmar que la descàrrega ja ha acabat.
    const seguent = document.getElementById("seguent");
    if (seguent) {
      const mostraSeguent = (fitxer) => {
        const seg = document.getElementById("seguent-fitxer");
        if (seg && fitxer) seg.textContent = fitxer;
        seguent.hidden = false;
      };
      const principal = document.getElementById("dl-enllac");
      principal.addEventListener("click", () => mostraSeguent(document.getElementById("dl-fitxer").textContent));
      const tar = document.getElementById("linux-tar");
      if (tar) tar.addEventListener("click", () => mostraSeguent("9xADN-linux-amd64.tar.gz"));
      const macArm = document.getElementById("mac-arm");
      if (macArm) macArm.addEventListener("click", () => mostraSeguent("9xADN-macos-apple-silicon.zip"));
      const macIntel = document.getElementById("mac-intel");
      if (macIntel) macIntel.addEventListener("click", () => mostraSeguent("9xADN-macos-intel.zip"));
    }
    document.getElementById("copia-enllac").addEventListener("click", (e) => copiaEnllac(e.currentTarget));
    document.getElementById("mostra-dl").addEventListener("click", () => {
      document.getElementById("dl").hidden = false;
      document.getElementById("dl-enllac").focus();
    });

    if (esMobil()) {
      document.getElementById("mobil").hidden = false;
      document.getElementById("dl").hidden = true;
      if (macTria) macTria.hidden = true;
      tria("windows", false);
      document.getElementById("dl-k").textContent = L.perA;
      for (const p of document.querySelectorAll("[data-pas]")) p.hidden = p.dataset.pas !== "tots";
      for (const c of document.querySelectorAll(".x-avis-os")) c.classList.remove("x-destacat");
      return;
    }
    const d = detecta();
    if (d === "mac") mostraMac();
    else if (d) tria(d, true);
    else {
      tria("windows", false);
      for (const p of document.querySelectorAll("[data-pas]")) p.hidden = p.dataset.pas !== "tots";
    }
  });
})();
