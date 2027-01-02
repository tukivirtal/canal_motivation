# El Diván: recursos reutilizados del repo `tukivirtal/canal_caricaturas`

## Personajes (dibujos originales del canal, en `personajes/`)
| Personaje | Archivo | Voz ElevenLabs |
|---|---|---|
| Terapeuta (DOCTOR) | `Doctor.png` | `HQpgMW8Ge2z0VbRObe6q` |
| Juan | `Juan.png` | `xMJx4r6gDNw8TRLAPrI7` |
| María | `Maria.png` | `ApVAuUin4poWzufuvK44` |
| Fabricio | `Fabricio.png` | `sZZQhJBoI66hYDRWpJqm` |
| Juli | `Juli.png` | `FATQNOPvjI2pMF1A8M2D` |

- Cada dibujo es un cuadro de consultorio completo (fondo crema `#F5E6D3`, cuadro en la pared). Las 5 voces responden con la clave actual.
- Abajo a la derecha tienen la marca ✦ de Gemini: tapar o recortar al armar.

## Qué se aprende del pipeline viejo (`ESTRATEGIA.md`, `NOTAS_PENDIENTES.md`)
- El cuello de botella era Make (3-4 operaciones por línea de diálogo). Ahora la voz y el armado se hacen en código desde aquí: Make no hace falta para producir.
- Volumen de voces emparejado a −16 LUFS (se mantiene).
- Subtítulos con Anton; miniaturas con Luckiest Guy.
- Los Shorts eran escenas fijas alternadas: en 2.0 se suman expresiones, cartel y reacciones.
