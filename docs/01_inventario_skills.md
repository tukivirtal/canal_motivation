# Inventario de las skills del curso: qué sirve y qué no

Material revisado:
- `skill-udnia-2.0.zip` (en este repo): expansión intermedia.
- `Skill_UDNIA_1.zip` (29 MB, fuera del repo): fábrica básica `shorts-animados-claude` + escenario 3D `ricksclips-short-style`.

Criterio: **trabajamos desde GitHub con Claude Code en la nube**, no en el escritorio de Windows.
La nube ya tiene `ffmpeg`, `node` y `python3`, así que la fábrica puede renderizar aquí.

## ✅ Sirve tal cual (es el núcleo, no depende del nicho)

| Pieza | Por qué sirve |
|---|---|
| Fórmula del guion (`METODO.md` §2) | Gancho en 2ª persona, cadena "pero… así que…", cierre que vuelve al inicio. Funciona igual para filosofía. |
| `YOUTUBE_2026.md` | Política de contenido "no auténtico", visto vs. deslizado, checklist antes de subir. |
| Agente **evaluador** (2.0) | Filtro del guion antes de gastar créditos de voz. |
| Control de calidad (`06_calidad.md` + `popscan.py`) | Comandos ffmpeg; corren en la nube sin cambios. |
| Herramientas de voz: `preparar_voz.py`, `transcribe.py`, `palabras_stage.py` | Voz de ElevenLabs → tiempos por palabra. |
| `miniatura.py`, `caritas.py`, `make_cards.py` | Miniatura y utilería con PIL, gratis. |
| Motor de sonido (`ejemplos/motor_sonido/`) | Música y efectos sin derechos de autor. |
| Short de ejemplo `short_mosquito/` | Plantilla de código para copiar y adaptar. |
| `07_ahorrar_uso.md` | Trabajar por lotes, un agente a la vez, sesiones limpias. |

## 🔧 Sirve con ajustes

| Pieza | Ajuste necesario |
|---|---|
| Los 5 agentes (investigador, guionista, productor, miniaturista, analista) | La estructura sirve. Hay que **reescribir los criterios del investigador y del guionista para el nicho nuevo** (hoy están escritos para "¿Qué pasaría si…?" de ciencia). |
| `SCRIPT_plantilla.md` | Cambiar título, hashtags y tabla de ideas al nicho nuevo. |
| Motor 3D `ricksclips-short-style` | El motor (three.js → mp4) sirve. El **estilo está copiado de un canal concreto (@ricksclips3000)**: hay que poner paleta, mascota y fondos propios para no caer en contenido "no auténtico". Generar personajes depende de Higgsfield (de pago); renderizar no. |
| Biblioteca de muñecos y fondos | Sirve para pruebas. Para el canal, la mascota y los mundos tienen que ser nuestros. |
| `nuevo_canal.py` | Rutas pensadas para Windows; adaptar a la estructura de este repo. |
| `subir_youtube.py` / `analizar_youtube.py` | Necesitan login de Google en navegador: se corren en tu PC, **o** se usa el conector **Metricool**, que ya está conectado a esta sesión (programa y lee métricas). Las llaves nunca van a GitHub. |
| `01_videos_largos.md`, `02_otros_idiomas.md` | Útiles más adelante, cuando un formato de short ya funcione. |

## ❌ No sirve (o no ahora)

| Pieza | Motivo |
|---|---|
| `INSTALAR.md`, comandos `winget`, PowerShell, `%USERPROFILE%` | Es para el escritorio de Windows; en la nube ya está todo instalado. |
| `LECCIONES_REALES.md` como reglas | Son datos del canal de ejemplo ("¿Qué pasaría si…?"). Sirve como **método** (medir y anotar), no como reglas para otro nicho. |
| `03_motor_blender.md` | Pesado y lento; no aporta hasta tener un formato validado. |
| "Módulo 5 caras reales" | Se menciona en el LEEME del 2.0 pero **no viene en el zip**. |
| Skills `yt-viral`, `yt-retention`, `yt-package` | Se nombran en los agentes pero **no vienen en el paquete**. |
| Hora de Perú fija en `subir_youtube.py` | Cambiar a la zona horaria del público del canal. |

## Siguiente paso propuesto
Cuando el nicho esté decidido, armar en este repo una carpeta `fabrica/` con **solo** lo de ✅ y 🔧 ya adaptado, y los agentes reescritos para el nicho.
