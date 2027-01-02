# Biblia de personajes y estilo (versión 1, 21-dic-2026)

## Estilo
- **Ilustración editorial semirealista y elegante:** trazo fino y limpio, sombreado suave, luz cálida y natural, estética cuidada. Aspiracional: el público quiere verse reflejado en alguien atractiva, no "grande".
- **Paleta base:** camel/terracota, marfil y crema, dorado suave. En las escenas de noche: azul frío de la luna contra la luz cálida de la lámpara.
- **Formato de escena:** vertical 9:16, con primer plano, plano medio y fondo, para que se sienta la profundidad.

## Protagonista: "ella" (el "tú" del canal)
- Referencia: `mascota/nanobanana_protagonista.jpg`.
- Treinta y pocos, elegante, a la que le va bien. Pelo castaño oscuro largo y ondulado, ojos marrón cálido, aros dorados, collar fino y reloj dorado.
- Ropa de día: blazer camel-terracota, top de seda marfil, pantalón crema, zapatos de taco bajo. De noche: pijama de seda crema.
- Personalidad: capaz, cálida, inteligente, cansada por dentro. Nunca caricaturizada ni "de revista falsa".
- Emociones de referencia: sonrisa segura, agotada, ansiosa (se muerde el dedo), triste, sorprendida, pensativa.

## Narrador: el diario (antes "la agenda"; ver docs/07)
- Referencia: `mascota/agenda_cuero.jpg` (diseño elegido).
- Agenda de cuero camel con costuras, esquinas de bronce, elástico y cinta marfil.
- Cara sutil grabada en dorado (ojos almendrados, cejas finas, boca de línea dorada). Brazos y piernas de alambre dorado, con manos finas.
- Papel: amiga sabia, adulta y cercana. Explica la idea (filósofo o estudio) y propone qué hacer.
- Puede abrir la tapa como gesto de "te explico".

## Cómo generar cada escena (kie.ai)
1. Imagen: `nano-banana-pro`, `aspect_ratio` 9:16, 2K, con las URLs de referencia de las dos (`mascota/elenco_refs.json`) en `image_input`. En el prompt: "exactly the same elegant semi-realistic editorial illustration style as the references", describir la escena y terminar con "No text".
2. Movimiento: `kling-2.6/image-to-video`, 5 s, sin sonido. En el prompt: "Keep the exact illustration style and character designs, no morphing, no new characters, no text".
3. Los prompts de la escena de prueba están en `mascota/prompts.json` (`escena_elenco`).

**Nota:** las URLs de kie son temporales. Si vencen, hay que subir de nuevo las imágenes de referencia a un host propio, por ejemplo un archivo público del repo.

## Costos (1 crédito ≈ 0,005 USD)
- Escena ilustrada: 18 créditos.
- Clip de Kling de 5 s: 63 créditos.

## Sistema visual: qué es fijo y qué cambia (como Psych2Go)
En Psych2Go no cambia el personaje: cambia el **papel**. Es siempre la misma familia de muñequitos blancos con brote, a la que se le agregan accesorios (lentes, pelo de colores), colores de fondo y escenarios según el tema y la serie.

**Fijo (da reconocimiento):**
- El estilo de ilustración y la paleta base.
- La agenda de cuero (narradora) en todos los videos.
- La protagonista como "tú" en la mayoría de las historias.

**Cambia según el tema (evita que el canal se vea repetido):**
- **Elenco secundario** en el mismo estilo, creado a medida: jefa o jefe, pareja, madre, amiga, "la que critica", "el que te usa"…
- **Escenario y vestuario:** oficina, cocina, auto, cena con amigas, casa de los padres.
- **Color por serie:**

| Serie | Color dominante |
|---|---|
| Lo que te pasa tiene nombre | terracota |
| ¿Qué haría ___? | verde salvia |
| Trampas de tu mente | azul noche |
| Personas que te drenan | borravino |

Esto además protege la monetización: YouTube castiga lo que parece hecho con la misma plantilla una y otra vez.
