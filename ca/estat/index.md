Canonical: https://9xadn.com/ca/estat/
Updated: 2026-12-25

# Què és real avui i què ve

Preferim dir-ho clar. Avui pots descarregar **xen-node v0.02.7** per a Windows, macOS i Linux: la memòria local compartida `.9x` i el panell Hub on aproves, rebutges o pauses el que els teus assistents d’IA proposen via MCP. És una versió de proves. La validació en ordinadors reals i amb usuaris ve després, i algunes peces estan en pausa conscient fins a tenir aquestes dades.
[Descarrega xen-node v0.02.7 ](https://9xadn.com/ca/xen-node/)[Com funciona](https://9xadn.com/ca/com-funciona/)

Actualitzat el 25/12/2026

## Publicat avui 16

- **xen-node v0.02.7 per a Windows, macOS i Linux** — Paquets per a Windows, macOS (Apple Silicon i Intel) i Linux (.deb i .tar.gz), amb les sumes SHA-256 publicades.

- **Panell Hub visual** — El panell mostra els assistents connectats al voltant del teu node local; quan hi ha una acció pendent, la targeta de decisió surt per sobre del Hub.

- **7 eines MCP** — Estat, memòria compartida (llegir i desar), reserves d’intenció (reclamar i alliberar) i accions (proposar i consultar-ne l’estat).

- **Memòria compartida .9x** — El que desa un assistent, un altre ho pot llegir via MCP. Cada entrada registra quin agent l’ha escrita.

- **Reserves d’intenció (leases)** — Un assistent reserva un recurs abans de treballar-hi perquè dos no hi treballin alhora.

- **Porta d’aprovació** — Les accions proposades esperen el teu sí al panell; l’assistent mai no les aprova.

- **Pausa i tancament ordenat** — «Pausa la coordinació» suspèn la coordinació que passa per 9xADN, i «Tanca 9xADN» atura el programa amb confirmació.

- **Memòria editable + «Només lectura»** — Des del panell pots llegir, crear, editar i esborrar les notes de la memòria compartida .9x, i marcar criteris com a «Només lectura»: els assistents els poden llegir via MCP, però no sobreescriure.

- **Connexió MCP en 1 clic** — Connecta Claude Desktop o Grok Build des del panell, sense editar JSON. Abans desa una còpia de seguretat amb data (.9xadn.bak) de la configuració i conserva els altres servidors.

- **Panell en CA · ES · EN** — El panell de xen-node es pot fer servir en català, castellà i anglès amb el selector d’idioma de la barra superior.

- **Novetats de la v0.02.7 · Onboarding guiat en 4 passos** — El primer ús guia per la memòria compartida: connectar el primer assistent, reiniciar-lo, crear la primera nota compartida i comprovar que es pot llegir.

- **Novetats de la v0.02.7 · Estats de connexió honestos i «Desconnecta»** — El panell distingeix «No configurat», «Configurat · pendent de comprovació» i «Connexió verificada», segons l’activitat MCP real. «Desconnecta» treu només l’entrada de 9xADN de la configuració de l’assistent, amb còpia de seguretat.

- **Novetats de la v0.02.7 · Quadern de memòria amb notes protegides** — La memòria es presenta com un quadern de notes del dia a dia, amb «Títol de la nota». Pots marcar una nota amb «Impedeix que els assistents modifiquin aquesta nota», i queda amb la insígnia «Protegida contra canvis de les IA».

- **Novetats de la v0.02.7 · Contrast WCAG 2.2 AA** — Botons primaris i enllaços amb contrast suficient per a AA, i controls d’almenys 44 px.

- **Novetats de la v0.02.7 · Registre d’activitat MCP endurit** — El registre local que permet distingir una connexió verificada només desa clients coneguts (Claude, Grok Build o desconegut) i eines conegudes, sense noms d’agent arbitraris.

- **Demo interactiva a /beta/brots/** — El panell de brots, al navegador, sense instal·lar res.

## Següent 3

- **Validació en ordinadors reals** — Provar la v0.02.7 en Windows i macOS reals, amb dos clients MCP (Claude Desktop i Grok Build) en un cas real de memòria compartida i aprovació.

- **Validació amb 5 persones** — Sessions curtes amb persones que fan servir dues o més IAs al dia, per veure on es queden: instal·lació, MCP o valor.

- **Guia visual dels avisos** — Captures reals dels avisos de SmartScreen (Windows) i Gatekeeper (macOS) per afegir una mini-guia a la descàrrega.

## En pausa conscient 2

- **Relay remot (server-beta)** — L’aprovació remota des del mòbil fora de casa queda congelada fins a validar l’ús local.

- **Signatura de codi de pagament** — Ajornada fins que es demostri un ús recurrent real. Mentrestant, Windows o macOS poden avisar la primera vegada.

## El que 9xADN no fa

- No és un antivirus ni un bloqueig del sistema operatiu: el control és cooperatiu i només cobreix el que passa pel seu servidor MCP.

- «Pausa la coordinació» no tanca els teus assistents: pausa la coordinació que passa per 9xADN.

- No impedeix que el que envies a un assistent remot, com Claude o ChatGPT, arribi a aquell proveïdor com sempre.

- Encara no té signatura de codi: és una versió de proves.

## Què ja és real i què volem validar

### Ja publicat

- Memòria compartida entre assistents — En fitxers .9x al teu ordinador, sense núvol obligatori ni telemetria.

- Tu decideixes al panell — Aprova, Rebutja o Pausa, en un sol lloc.

- Sincronització xifrada entre els teus dispositius — Els brots .9x viatgen xifrats d’extrem a extrem (X25519) i signats (Ed25519) per una carpeta que ja sincronitzis.

### El que volem validar

- Que s’instal·li sense fricció — En Windows i macOS reals, amb els avisos del sistema.

- Que la memòria compartida sigui útil — Entre dues IAs, en feina real del dia a dia.

- Que el panell Hub s’entengui — Qui treballa, qui espera permís i què comparteixen, d’un cop d’ull.

- Que hi hagi ús recurrent — Abans d’afegir funcions noves o pagar la signatura de codi.
[Com funciona xen-node v0.02.7 ](https://9xadn.com/ca/com-funciona/)

---
Beta amb compte: t’aviso quan obri https://9xadn.com/ca/estat/#llista · hola@9xadn.com
