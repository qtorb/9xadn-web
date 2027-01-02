Canonical: https://9xadn.com/es/signals/plantillas-9x-exportables-y-limites/
Updated: 2026-12-26

[← Todas las notas de Signals](https://9xadn.com/es/signals/) · Nota 3 · 26/12/2026

Por [Albert Garcia Pujadas](https://www.qtorb.com/)

Verificado contra el código: v0.06.12 · 27 dic 2026

# Plantillas .9x gratuitas exportables y límites honestos

Crea, replica y gobierna tus organismos digitales.

Un organismo digital se entiende mejor cuando puedes empezar a partir de uno. Puedes crear desde cero, compartir memoria entre tus IA, o partir de una plantilla actual. Activar abre una pantalla de confirmación en 9xADN en este ordenador. Tú creas el organismo allí.

- **Crea desde cero** · Escribe tus reglas, memoria y límites. Lleva el mismo organismo a los dispositivos que autorices. Activar: http://127.0.0.1:18790/?activa=personal&lang=es
- **Memoria compartida para tus IA** · Una sola memoria y las mismas reglas que Claude Desktop y Grok Build pueden leer. Las reglas, las notas protegidas y las propuestas esperan tu aprobación. Activar: http://127.0.0.1:18790/?activa=multi-llm-context&lang=es
- **Defensa integral** · Muestra qué apps de IA y conectores se ejecutan en tus ordenadores, cuáles se pueden alcanzar desde tu red y qué ha cambiado. Tú decides. Las comprobaciones son de solo lectura, y la exploración queda apagada hasta que la enciendes. Activar: http://127.0.0.1:18790/?activa=integral-defense&lang=es
- **Guardián SEO técnico** · Encuentra problemas técnicos en tu web, como una dirección canónica incorrecta o una redirección rota. Los hallazgos se guardan como notas de evidencia; cambiar una nota protegida espera tu aprobación. Activar: http://127.0.0.1:18790/?activa=seo-technical-guardian&lang=es
- **Google Ads: rendimiento** · Mira qué términos de búsqueda han gastado sin convertir, y obtén una lista propuesta de palabras clave negativas. 9xADN no edita tus campañas. Activar: http://127.0.0.1:18790/?activa=google-ads-performance&lang=es
- **GEO: entidad y autoridad** · Mira cómo los asistentes de IA nombran y citan tu marca, con hechos y fuentes que puedes comprobar. Activar: http://127.0.0.1:18790/?activa=geo-entity-authority&lang=es
- **Digital Defense Explorer** · Revisa la Wi-Fi de este ordenador y una comprobación web de 20 puntos. Los hallazgos se guardan como notas de evidencia; cambiar una nota protegida espera tu aprobación. Activar: http://127.0.0.1:18790/?activa=digital-defense-explorer&lang=es

9xADN tiene que estar instalado y abierto en este ordenador. [Descargar 9xADN](https://9xadn.com/es/descarga/)

¿No se abre? Abre 9xADN. Si otro programa usa el puerto 18790, la app elige el siguiente libre (hasta 18809), e Inicio muestra las mismas plantillas.

Cualquier organismo se puede exportar como archivo `.9x-template.json` gratuito, y una plantilla se puede importar con un clic. La exportación contiene el nombre, la misión, la plantilla de origen, las reglas humanas, las reglas de gobernanza opcionales y los metadatos de formato: nunca notas privadas, memoria ni historial, y nunca secretos. 9xADN comprueba el formato y el tamaño (64 KiB como máximo) de una plantilla importada y rechaza los secretos. Puedes inspeccionar un ejemplo sintético exportado por 9xADN v0.06.12: [digital-defense-explorer.v0047.es.9x-template.json](https://9xadn.com/examples/digital-defense-explorer.v0047.es.9x-template.json).

## Plantillas especializadas (.9x-template.json)

Cuatro plantillas especializadas de nivel profesional separan la [EVIDENCIA] (datos primarios observados o medidos con fuente, herramienta y fecha) de la [HIPÓTESIS] (cualquier inferencia o recomendación no validada, con cómo se comprobará). Las puedes importar directamente en 9xADN v0.06.12 (Configuración → Importar un archivo .9x).

- [Guardián SEO técnico](https://9xadn.com/examples/seo-technical-guardian.es.9x-template.json) · `seo-technical-guardian.es.9x-template.json`
- [GEO: entidad y autoridad](https://9xadn.com/examples/geo-entity-authority.es.9x-template.json) · `geo-entity-authority.es.9x-template.json`
- [Google Ads: rendimiento y control de gasto](https://9xadn.com/examples/google-ads-performance.es.9x-template.json) · `google-ads-performance.es.9x-template.json`
- [Digital Defense Explorer](https://9xadn.com/examples/digital-defense-explorer.v0047.es.9x-template.json) · `digital-defense-explorer.v0047.es.9x-template.json`

Cada plantilla incluye ahora dos playbooks ejecutables, guardados como reglas humanas de solo lectura: Guardián SEO técnico (auditoría completa de rastreo e indexación; triaje de caída de tráfico en 48 h), GEO: entidad y autoridad (auditoría de entidad y citas de IA; brecha de citas frente a competidores) y Google Ads: rendimiento y control de gasto (auditoría semanal de términos de búsqueda, presupuesto y conversiones; control de calidad previo al lanzamiento). Cuando pides uno por su nombre, el asistente conectado sigue sus pasos, guarda la instantánea con `9x_memoria_desa` y envía cada cambio en vivo por `9x_accio_proposa` para que lo apruebes.

Las plantillas de nivel 2 añaden ejecución nativa (`organism.execucio`) y requieren la v0.04.4. Al importarlas, las capacidades quedan inactivas hasta que las activas en el panel. El dominio `example.com` es un marcador: sustitúyelo por tu dominio antes de activar las comprobaciones.

- [Guardián SEO técnico](https://9xadn.com/examples/seo-technical-guardian.level-2.es.9x-template.json) · `seo-technical-guardian.level-2.es.9x-template.json`
- [GEO: entidad y autoridad](https://9xadn.com/examples/geo-entity-authority.level-2.es.9x-template.json) · `geo-entity-authority.level-2.es.9x-template.json`
- [Google Ads: rendimiento y control de gasto](https://9xadn.com/examples/google-ads-performance.level-2.es.9x-template.json) · `google-ads-performance.level-2.es.9x-template.json`


Replicar, en 9xADN, significa que datos `.9x` se mueven entre tus propios dispositivos autorizados. Nunca significa ejecutables, y nunca significa extenderse a dispositivos que no son tuyos. Cada ordenador emparejado cifra de extremo a extremo lo que comparte para tus otros ordenadores emparejados y lo firma (Ed25519). Solo se aceptan datos firmados por los ordenadores emparejados. El servicio de sincronización solo ve archivos cifrados. Solo datos, nunca ejecutables. La sincronización transporta las reglas humanas y las notas de tus organismos. Solo se actualizan los organismos que ya existen en el otro ordenador con el mismo identificador. La gobernanza y los ajustes de acceso mínimo por asistente se quedan en el ordenador donde los configuras.

Y los límites siguen siendo los mismos: 9xADN no es un antivirus y no bloquea lo que un asistente hace directamente en el disco fuera de 9xADN. Tu aprobación cubre lo que los asistentes proponen a través de 9xADN. La v0.06.12 es una versión de pruebas sin firma de código, y la validación en ordenadores Windows y macOS reales todavía está pendiente.

[← Todas las notas de Signals](https://9xadn.com/es/signals/) · [Descarga 9xADN v0.06.12](https://9xadn.com/es/descarga/)

## Pruébalo con el organismo inicial

Descarga 9xADN v0.06.12 para Windows, macOS y Linux, o mira cómo funciona el organismo Multi-LLM Context con Claude Desktop y Grok Build.

[Descarga 9xADN v0.06.12](https://9xadn.com/es/descarga/) · [Cómo funciona](https://9xadn.com/es/como-funciona/)
