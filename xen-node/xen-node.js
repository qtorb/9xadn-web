"use strict";
// xen-node: pàgina de descàrrega amb una targeta per sistema (macOS, Linux, Windows).
// Detecta el sistema de l'ordinador i només destaca la seva targeta: les tres es veuen sempre.
// En mòbil o tauleta, mostra l'avís que el programa és per a l'ordinador.
// Idioma: el de la pàgina (<html lang="ca|es|en">), amb anglès per defecte.
(function () {
  const T = {
    ca: {
      copia: "Copia", copiat: "Copiat",
      copiaEnllac: "Copia l’enllaç", enllacCopiat: "Enllaç copiat", copiaMa: "Copia’l a mà: 9xadn.com/ca/xen-node",
    },
    es: {
      copia: "Copiar", copiat: "Copiado",
      copiaEnllac: "Copiar el enlace", enllacCopiat: "Enlace copiado", copiaMa: "Cópialo a mano: 9xadn.com/es/xen-node",
    },
    en: {
      copia: "Copy", copiat: "Copied",
      copiaEnllac: "Copy the link", enllacCopiat: "Link copied", copiaMa: "Copy it manually: 9xadn.com/xen-node",
    },
  };
  const codi = (document.documentElement.getAttribute("lang") || "en").toLowerCase().slice(0, 2);
  const L = T[codi] || T.en;
  const ENLLAC = location.origin + location.pathname;

  function destaca(os) {
    for (const c of document.querySelectorAll(".x-os")) {
      const seu = !!os && c.dataset.os === os;
      c.classList.toggle("x-os-detectat", seu);
    }
    for (const c of document.querySelectorAll(".x-os")) {
      const pill = c.querySelector(".x-os-det");
      if (!pill) continue;
      if (c.classList.contains("x-os-detectat")) {
        if (!pill.id) pill.id = "det-" + c.dataset.os;
        c.setAttribute("aria-describedby", pill.id);
      } else {
        c.removeAttribute("aria-describedby");
      }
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
    for (const b of document.querySelectorAll(".x-copia")) b.addEventListener("click", () => copia(b));
    // Continuïtat després del clic: mostra el fitxer triat sense afirmar que la descàrrega ja ha acabat.
    const seguent = document.getElementById("seguent");
    if (seguent) {
      const mostraSeguent = (fitxer) => {
        const seg = document.getElementById("seguent-fitxer");
        if (seg && fitxer) seg.textContent = fitxer;
        seguent.hidden = false;
      };
      for (const a of document.querySelectorAll("#dl a[download]")) {
        a.addEventListener("click", () => {
          const href = a.getAttribute("href") || "";
          mostraSeguent(href.split("/").pop());
        });
      }
    }
    const copiaBtn = document.getElementById("copia-enllac");
    if (copiaBtn) copiaBtn.addEventListener("click", (e) => copiaEnllac(e.currentTarget));
    const mostra = document.getElementById("mostra-dl");
    if (mostra) mostra.addEventListener("click", () => {
      document.getElementById("dl").hidden = false;
      const primer = document.querySelector("#dl a.go");
      if (primer) primer.focus();
    });

    if (esMobil()) {
      document.getElementById("mobil").hidden = false;
      document.getElementById("dl").hidden = true;
      destaca(null);
      return;
    }
    destaca(detecta());
  });
})();
