"use strict";
// Demo del panell de brots: simulació 100% al navegador del panell local de xen-node.
// Cap crida de xarxa: tot l'estat viu a la memòria. La cadena d'auditoria es calcula
// amb SHA-256 real (crypto.subtle).
(function () {
  const $ = (id) => document.getElementById(id);
  const NODES = [
    { id: "dispositiu:portatil-personal", classe: "dispositiu", local: true },
    { id: "nuvol:servidor-personal", classe: "nuvol", local: false },
  ];
  const PREFIXOS_SECRETS = ["ghp_", "gho_", "ghu_", "ghs_", "ghr_", "github_pat_", "sk-", "xai-", "akia", "asia", "xoxb-", "xoxp-", "xoxa-", "aiza", "glpat-", "npm_", "bearer ", "basic ", "-----begin "];
  const VIUS = ["quarantena", "actiu"];

  function conteSecret(s) {
    const low = String(s).toLowerCase().trim();
    if (PREFIXOS_SECRETS.some((p) => low.includes(p))) return true;
    const i = low.indexOf("://");
    if (i >= 0) {
      let rest = low.slice(i + 3);
      const slash = rest.indexOf("/");
      if (slash >= 0) rest = rest.slice(0, slash);
      if (rest.includes("@")) return true;
    }
    return false;
  }

  async function sha256(text) {
    const buf = await crypto.subtle.digest("SHA-256", new TextEncoder().encode(text));
    return Array.from(new Uint8Array(buf), (b) => b.toString(16).padStart(2, "0")).join("");
  }

  function el(tag, text, cls) {
    const e = document.createElement(tag);
    if (text !== undefined && text !== null) e.textContent = String(text);
    if (cls) e.className = cls;
    return e;
  }
  function curt(h) { return h.slice(0, 12) + "…" + h.slice(-8); }
  function id(prefix) {
    const a = new Uint8Array(8);
    crypto.getRandomValues(a);
    return prefix + "-" + Array.from(a, (b) => b.toString(16).padStart(2, "0")).join("");
  }
  function hora() {
    return new Date().toLocaleTimeString("ca-ES", { hour: "2-digit", minute: "2-digit", second: "2-digit" });
  }

  let S;
  let cua = Promise.resolve();

  function inicial() {
    return {
      aturat: false,
      pols: 0,
      darrerPols: "",
      solicituds: [],
      brots: [
        {
          id: "brot-3f9a1c07e2b84d51", estat: "actiu", proposit: "porta la llista de projectes oberts al portàtil",
          origen: "nuvol:servidor-personal", desti: "dispositiu:portatil-personal", ttl: 7, pare: "organisme-arrel", profunditat: 1,
          direccio: "rebut", coneixement: "nuvol:servidor-personal = 4 projectes oberts",
        },
      ],
      registre: [],
      cadenaOK: true,
      guia: { aprova: false, pols: false, atura: false, repren: false },
      viatge: null,
    };
  }

  // Registre encadenat: h(i) = SHA-256(h(i-1) + "|" + text)
  function registra(text) {
    const entrada = { text, hora: hora(), anterior: "", hash: "" };
    const idx = S.registre.push(entrada) - 1;
    cua = cua.then(async () => {
      entrada.anterior = idx ? S.registre[idx - 1].hash : "0".repeat(64);
      entrada.hash = await sha256(entrada.anterior + "|" + entrada.text);
      await verifica();
      pinta();
    });
    return cua;
  }

  async function verifica() {
    let anterior = "0".repeat(64);
    for (const e of S.registre) {
      if (e.anterior !== anterior || (await sha256(anterior + "|" + e.text)) !== e.hash) { S.cadenaOK = false; return; }
      anterior = e.hash;
    }
    S.cadenaOK = S.registre.every((e) => e.hash);
  }

  function missatge(t, err) {
    const m = $("missatge");
    m.textContent = t || "";
    m.className = "x-msg" + (err ? " err" : "");
  }

  function pasActual() {
    const g = S.guia;
    if (!g.aprova) return 0;
    if (!g.pols) return 1;
    if (!g.atura || !g.repren) return 2;
    return 3;
  }

  function nomNode(n) { return n; }

  function pinta() {
    // guia
    const pas = pasActual();
    Array.from($("guia").children).forEach((li, i) => {
      li.dataset.e = i < pas ? "fet" : i === pas ? "ara" : "espera";
      if (i === pas) li.setAttribute("aria-current", "step"); else li.removeAttribute("aria-current");
    });

    $("aturada").hidden = !S.aturat;
    $("b-atura").hidden = S.aturat;
    $("b-pols").disabled = S.aturat;
    $("b-pols").classList.toggle("destaca", pas === 1 && !S.aturat);

    const c = $("c-cadena");
    const complet = S.registre.every((e) => e.hash);
    c.textContent = !complet ? "verificant…" : S.cadenaOK ? "Cadena verificada" : "Cadena alterada";
    c.className = "x-badge " + (S.cadenaOK ? "verificada" : "alterada");
    $("c-entrades").textContent = S.registre.length;
    $("c-pols").textContent = S.darrerPols || "cap encara";

    // nodes
    const nodes = $("nodes");
    nodes.replaceChildren();
    for (const n of NODES) {
      const li = el("li");
      li.append(el("strong", n.id + (n.local ? " (aquest node)" : "")), el("div", n.classe + (S.aturat ? " · congelat" : " · aparellat"), "meta"));
      nodes.append(li);
    }

    // aprovacions
    const pend = $("pendents");
    pend.replaceChildren();
    const obertes = S.solicituds.filter((s) => s.estat === "pendent" || s.estat === "aprovada");
    $("n-pendents").textContent = obertes.length ? String(obertes.length) : "";
    let primeraPendent = true;
    for (const s of obertes) {
      const li = el("li", null, "x-item");
      const tit = el("div", null, "x-tit");
      tit.append(el("span", s.estat === "aprovada" ? "aprovada, pendent d'executar" : "pendent", "x-badge " + s.estat));
      tit.append(el("strong", s.proposit));
      li.append(tit);
      li.append(el("div", "organisme-arrel demana replica de " + nomNode(s.origen) + " a " + nomNode(s.desti), "meta"));
      li.append(el("div", s.id + " · TTL " + s.ttl + " dies", "meta"));
      if (s.estat === "pendent") {
        if (pas === 0 && primeraPendent) li.classList.add("destaca");
        primeraPendent = false;
        const yn = el("div", null, "x-yn");
        const a = el("button", "Aprova", "b1");
        a.type = "button";
        a.disabled = S.aturat;
        a.onclick = () => decideix(s.id, true);
        const d = el("button", "Denega", "b2");
        d.type = "button";
        d.disabled = S.aturat;
        d.onclick = () => decideix(s.id, false);
        yn.append(a, d);
        li.append(yn);
      } else {
        li.append(el("div", "Prem «Fes un pols ara» perquè surti cap al destí.", "meta"));
      }
      pend.append(li);
    }
    if (!pend.children.length) pend.append(el("li", S.aturat ? "La colònia està aturada." : "Cap aprovació pendent.", "x-buit"));

    // brots
    const b = $("brots");
    b.replaceChildren();
    const recompte = {};
    for (const br of S.brots) recompte[br.estat] = (recompte[br.estat] || 0) + 1;
    $("per-estat").textContent = Object.entries(recompte).map(([k, v]) => k + ": " + v).join(" · ");
    for (const br of S.brots) {
      const li = el("li");
      const tit = el("div", null, "x-tit");
      tit.append(el("span", br.estat, "x-badge " + br.estat), el("strong", br.proposit));
      li.append(tit);
      li.append(el("div", br.id + " · pare " + br.pare + " · profunditat " + br.profunditat + " · " + br.direccio, "meta"));
      li.append(el("div", br.origen + " → " + br.desti + " · TTL " + br.ttl + " dies", "meta"));
      if (br.coneixement) li.append(el("div", "memòria: " + br.coneixement, "meta"));
      if (br.motiu) li.append(el("div", br.motiu, "meta"));
      b.append(li);
    }
    if (!b.children.length) b.append(el("li", "Cap brot.", "x-buit"));

    const v = $("viatge");
    v.hidden = !S.viatge;
    if (S.viatge) {
      const ol = $("viatge-llista");
      ol.replaceChildren();
      for (const t of S.viatge) ol.append(el("li", t));
    }

    // registre
    const r = $("registre");
    r.replaceChildren();
    S.registre.forEach((e, i) => {
      const li = el("li");
      li.append(el("span", "#" + (i + 1), "i"));
      li.append(el("span", e.hora + " · " + e.text));
      li.append(el("code", e.hash ? "sha256 " + curt(e.hash) + "  ←  " + curt(e.anterior) : "calculant…"));
      r.append(li);
    });
  }

  function decideix(sid, aprova) {
    const s = S.solicituds.find((x) => x.id === sid);
    if (!s || s.estat !== "pendent" || S.aturat) return;
    s.estat = aprova ? "aprovada" : "denegada";
    if (aprova) {
      S.guia.aprova = true;
      missatge("Sol·licitud aprovada. Ara fes un pols perquè el brot surti cap a " + s.desti + ".");
      registra("aprovació " + s.id + " aprovada pel propietari");
    } else {
      missatge("Sol·licitud denegada. El brot no sortirà.");
      registra("aprovació " + s.id + " denegada pel propietari");
    }
    pinta();
  }

  function pols() {
    if (S.aturat) { missatge("La colònia està aturada. Reprèn-la abans de fer un pols.", true); return; }
    S.pols++;
    S.darrerPols = hora();
    const fets = [];
    const nous = [];
    // 1. Les germinacions aprovades surten: neixen en quarantena i viatgen signades i xifrades.
    for (const s of S.solicituds) {
      if (s.estat !== "aprovada") continue;
      s.estat = "executada";
      const br = {
        id: id("brot"), estat: "quarantena", proposit: s.proposit, origen: s.origen, desti: s.desti, ttl: s.ttl,
        pare: "organisme-arrel", profunditat: 1, direccio: "enviat", fase: "enviat",
      };
      S.brots.unshift(br);
      nous.push(br);
      fets.push("brot " + br.id + " germinat en quarantena i segellat en .9x per a " + br.desti);
    }
    // 2. El destí recull el .9x, en verifica la signatura i el desxifra: segueix en quarantena.
    const rebuts = [];
    for (const br of S.brots) {
      if (br.estat === "quarantena" && br.fase === "enviat") {
        rebuts.push(br);
        br.fase = "rebut";
        br.direccio = "rebut";
        fets.push(br.desti + " recull " + br.id + ", en verifica la signatura i el desxifra: quarantena");
      }
    }
    // 3. Al pols següent, el brot rebut i verificat s'activa al destí.
    for (const br of S.brots) {
      if (br.estat === "quarantena" && br.fase === "rebut" && !rebuts.includes(br)) {
        br.estat = "actiu";
        br.fase = "actiu";
        br.deltaPendent = true;
        fets.push(br.id + " activat a " + br.desti);
      }
    }
    // 4. El delta del destí torna a l'origen, que l'absorbeix.
    for (const br of S.brots) {
      if (br.estat === "actiu" && br.deltaPendent) {
        br.deltaPendent = false;
        br.coneixement = br.desti + " = propòsit complert";
        fets.push(br.origen + " absorbeix el delta de " + br.id);
      }
    }
    if (fets.length) {
      const ultim = S.brots.find((br) => fets.some((f) => f.includes(br.id)));
      if (ultim) {
        const v = [ultim.origen + " germina el brot i el segella en un fitxer .9x signat (Ed25519) i xifrat (X25519).", "El fitxer queda a la bústia personal compartida."];
        if (ultim.fase !== "enviat") v.push(ultim.desti + " el recull, verifica la signatura i el desxifra: entra en quarantena.");
        if (ultim.estat === "actiu") v.push(ultim.desti + " l'activa.");
        if (ultim.coneixement && ultim.estat === "actiu") v.push(ultim.origen + " absorbeix el delta: la memòria del brot queda al dia.");
        S.viatge = v;
      }
    }
    if (fets.some((f) => f.includes("recull"))) S.guia.pols = true;
    if (!fets.length) {
      const aprovada = S.solicituds.some((s) => s.estat === "pendent");
      missatge(aprovada ? "Pols fet: hi ha una aprovació pendent. Aprova-la i torna a fer un pols." : "Pols fet: no hi ha res de nou a la bústia.");
    } else {
      const quarentena = S.brots.some((br) => br.estat === "quarantena");
      missatge("Pols fet. " + (quarentena ? "El brot és en quarantena: fes un altre pols perquè s'activi al destí." : "Fet: el delta ha tornat a l'origen."));
    }
    registra("pols " + S.pols + (fets.length ? ": " + fets.join("; ") : ": sense canvis"));
    pinta();
  }

  function aturaTot() {
    if (S.aturat) return;
    if (!confirm("Aturar tota la colònia a tots els nodes personals?")) return;
    S.aturat = true;
    let n = 0;
    for (const br of S.brots) {
      if (VIUS.includes(br.estat)) { br.estat = "aturat"; br.motiu = "aturat per l'ordre global atura_tot"; n++; }
    }
    S.guia.atura = true;
    S.viatge = null;
    missatge("Ordre d'aturada global publicada: " + n + (n === 1 ? " brot aturat." : " brots aturats."));
    registra("ordre atura_tot signada i publicada: colònia congelada, " + n + " brots aturats");
    pinta();
  }

  function repren() {
    if (!S.aturat) return;
    if (!confirm("Reprendre la colònia? Els brots aturats no es reactiven.")) return;
    S.aturat = false;
    S.guia.repren = true;
    missatge("Colònia represa. Els brots aturats no es reactiven; en pots germinar de nous.");
    registra("colònia represa pel propietari; els brots aturats segueixen aturats");
    pinta();
  }

  function germina(ev) {
    ev.preventDefault();
    if (S.aturat) { missatge("La colònia està aturada: no es pot germinar cap brot fins que la reprenguis.", true); return; }
    const desti = $("g-desti").value;
    const prop = $("g-prop").value.trim();
    const ttl = parseInt($("g-ttl").value, 10);
    if (!prop) { missatge("Cal un propòsit: el brot ha de dir per a què és.", true); $("g-prop").focus(); return; }
    if (conteSecret(prop)) { missatge("El propòsit sembla contenir un secret (per exemple, un token ghp_). El perímetre no el deixa sortir.", true); $("g-prop").focus(); return; }
    if (!(ttl >= 1 && ttl <= 30)) { missatge("El TTL ha de ser entre 1 i 30 dies.", true); $("g-ttl").focus(); return; }
    const origen = NODES.find((n) => n.id !== desti).id;
    const s = { id: id("apr"), estat: "pendent", proposit: prop, origen, desti, ttl };
    S.solicituds.unshift(s);
    $("g-prop").value = "";
    missatge("Brot pendent d'aprovació (" + s.id + ").");
    registra("germinació demanada de " + origen + " a " + desti + ": pendent d'aprovació " + s.id);
    pinta();
  }

  function reinicia() {
    S = inicial();
    S.solicituds.push({ id: "apr-1282308dfdb63c17", estat: "pendent", proposit: "porta el resum del dia al servidor", origen: "dispositiu:portatil-personal", desti: "nuvol:servidor-personal", ttl: 3 });
    missatge("");
    $("d-germina").open = false;
    registra("nodes aparellats: dispositiu:portatil-personal ↔ nuvol:servidor-personal");
    registra("brot-3f9a1c07e2b84d51 actiu a dispositiu:portatil-personal");
    registra("germinació demanada: pendent d'aprovació apr-1282308dfdb63c17");
    pinta();
  }

  window.addEventListener("DOMContentLoaded", () => {
    if (!(window.crypto && crypto.subtle)) {
      missatge("Aquest navegador no pot calcular SHA-256 aquí (cal HTTPS).", true);
    }
    $("b-pols").onclick = pols;
    $("b-atura").onclick = aturaTot;
    $("b-repren").onclick = repren;
    $("b-reinicia").onclick = reinicia;
    $("f-germina").onsubmit = germina;
    reinicia();
  });
})();
