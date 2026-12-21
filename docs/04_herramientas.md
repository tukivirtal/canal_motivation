# Herramientas: quién hace qué

| Herramienta | Papel | Cuándo |
|---|---|---|
| **Claude Code + GitHub + skills de la fábrica** | El cerebro y el armado: guiones, agentes, escena, render, sonido, control de calidad | Siempre |
| **kie.ai** (conectado) | Generar imágenes y video con IA a demanda | Mascota, fondos, planos especiales |
| **ElevenLabs** | La voz (la generas tú) | Cada video |
| **Metricool** (conectado) | Programar en YouTube, TikTok e IG y leer métricas | Al publicar y medir |
| **Make** | Automatizar pasos repetidos (por ejemplo: guion aprobado → aviso; video listo → borrador en Metricool) | Más adelante, cuando haya un paso que se repita igual cada semana |

## Ilustraciones: lo que más importa es la consistencia
En un canal de personaje, "impecable" quiere decir **la misma mascota idéntica en 300 videos**. Ningún generador garantiza eso si se le pide cada escena desde cero.

**Estrategia híbrida recomendada:**
1. **Diseñar la mascota una sola vez** con un generador de imágenes bueno en estilo y en seguir referencias (en kie: Nano Banana Pro o GPT Image). Hacer una hoja de personaje: frente, perfil y 6 emociones.
2. **Animar con la fábrica** (muñeco en capas + escenario en código). Así la mascota sale siempre igual y cada short cuesta casi nada.
3. **Fondos y utilería:** generados con la mascota como referencia, o dibujados con PIL.
4. **Video con IA** (Kling, Veo, Seedance en kie) **solo para 1–2 planos "wow" por short**: cuesta más por segundo y puede deformar al personaje.

Antes de elegir el modelo, hacer una **prueba comparativa**: el mismo personaje pedido a 2–3 modelos, elegir el mejor y guardar su prompt en el repo.
