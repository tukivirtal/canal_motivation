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
