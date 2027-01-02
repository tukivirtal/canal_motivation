# Prueba de mascota (21-dic-2026)

3 conceptos × 2 modelos en kie.ai. Los prompts exactos están en `prompts.json`.
`comparar_<concepto>.jpg`: a la izquierda Nano Banana Pro, a la derecha Seedream 4.5.

| Modelo | Fortaleza | Debilidad |
|---|---|---|
| **Nano Banana Pro** (`nano-banana-pro`, 2K) | Sigue la consigna al pie de la letra: 4 vistas + 6 emociones en los 3 casos. El personaje es idéntico en todas las vistas. | Acabado algo más plano. |
| **Seedream 4.5** (`seedream/4.5-text-to-image`) | Acabado más pulido y "tierno". | No respetó la consigna (le faltan vistas, repite perfiles) y cambia la forma de la cara entre vistas. |

Costo total: 91,5 créditos de kie (de 330 a 238,5), incluida 1 tarea de prueba técnica.

## Para la mascota elegida
1. Volver a generarla con Nano Banana Pro, con la imagen elegida como referencia (`image_input`), para afinar los detalles.
2. Recortarla en capas (cabeza, cuerpo, brazos, piernas) para el muñeco de la fábrica.
3. Hacer 6 caras sueltas para animar.

## Decisión y segunda ronda
- **Mascota elegida: la libreta** (`nanobanana_libreta.jpg`).
- Humano "tú": a la versión de chico se le sumaron una **chica** y una versión **neutra**, hechas con Nano Banana Pro con la libreta como referencia de estilo (`comparar_humanos.jpg`: arriba chico, en el medio chica, abajo neutro).
- Costo de la segunda ronda: 36 créditos. Total acumulado: 127,5 créditos (quedan 202,5).

## Muñecos animables (21-dic-2026)
- Elección final: **libreta** (narradora) + **chico y chica** (el "tú", se alternan según la historia).
- Por cada personaje se generó una **hoja de piezas** (`piezas/`) con Nano Banana Pro y su hoja de personaje como referencia (54 créditos en total).
- `herramientas/armar_muneco.py` recorta las piezas y arma el muñeco en el formato del escenario 3D → `canal/puppets/{libreta,chico,chica}/` (rig.json + capas + preview.png).
- Prueba en el escenario de ejemplo: `prueba_escenario/sheet.jpg` (fotos fijas) y `prueba.mp4` (9 s, sin audio; el escenario y los subtítulos en inglés son del demo).
- Pendiente: caras de emociones por personaje (`faces`) y parpadeo (`eyes`).

## Protagonista para público de mujeres 30+ (21-dic-2026)
- `nanobanana_mujer35.jpg`: mujer de 35–40 a la que le va bien (blazer azul, suéter crema, aros dorados, reloj), con 6 emociones: sonrisa profesional, triste, ansiosa, agotada con mirada vacía, sorprendida y pensativa. 18 créditos.
- Observación: por la cabeza grande del estilo, se ve algo más joven que 35–40. Si se elige, la próxima versión debería tener proporciones algo más altas (cabeza un poco más chica) y alguna línea de expresión suave.

## Protagonista aspiracional (estilo semirealista)
- Dirección pedida: ilustración elegante y aspiracional, tipo editorial o Pinterest; "las mujeres no queremos vernos grandes".
- `nanobanana_protagonista.jpg`: protagonista propia (blazer camel-terracota, top de seda marfil, pantalón crema, aros, collar y reloj dorados) con 6 emociones, más la libreta al lado. 18 créditos.
- Para acercarla más a las referencias en la próxima versión: sombreado más suave, pestañas y rubor marcados, encuadres de medio cuerpo y primer plano.

## Agenda rediseñada (menos infantil), 3 propuestas
`comparar_agendas.jpg`: arriba **cuero**, en el medio **sin cara**, abajo **dorado**. Todas con Nano Banana Pro y la protagonista como referencia de estilo, 54 créditos.
- **Cuero** (`agenda_cuero.jpg`): agenda de cuero camel con esquinas de bronce, elástico y cinta; cara sutil grabada en dorado; brazos y piernas de alambre dorado.
- **Sin cara** (`agenda_sin_cara.jpg`): lino verde oliva con cierre de bronce; se expresa solo con el cuerpo (se inclina, se abre, la cinta se mueve).
- **Dorado** (`agenda_dorado.jpg`): tapa crema con cara de línea dorada, pestañas y rubor, birome dorada y botitas con taco.

## Elenco final y escena de prueba
- Elegidos: **protagonista aspiracional** + **agenda de cuero**. Ver `docs/05_biblia_personajes.md`.
- `escena_elenco.jpg` (Nano Banana Pro, 18 créditos) y `escena_elenco_kling.mp4` (Kling 2.6, 63 créditos): son las 3 a. m. y ella mira el celular preocupada; la agenda la mira desde la mesa de luz y levanta el brazo para consolarla.
