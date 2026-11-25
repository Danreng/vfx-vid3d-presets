# inhouse-2d-short — Configuración creativa para cortos 2D hechos en casa

Motor 2D propio (Canvas 2D en Chromium headless, cuadro a cuadro + FFmpeg)
creado para Dan el 2026-11-24 porque la ruta de Google Flow le resultaba lenta.
Sin créditos, consistencia perfecta de personajes, render completo en minutos.
Primer corto con esta configuración: «Las cinco maletas de mi suegra»
(35,9 s, aprobado por Dan tras la v2 pulida).

## Archivos de esta skill
- `engine/render2d.js` — renderizador: abre la página, llama `drawFrame(t)`
  a 30 fps y captura los PNG en `frames/`.
- `engine/reference-page.html` — implementación de referencia completa
  (rig de personajes, fondos, props, transiciones, globos, subtítulos).
  Para un corto nuevo: copiarla y reemplazar las escenas y el array CAPS.
- `tools/build_caps.py` — generador de subtítulos CORREGIDO (ver «Subtítulos»).

## Pipeline
1. Guión original (reglas de historia de la skill cartoon-audio-short-flow).
2. Dan graba la voz y la sube (edge-tts no funciona desde esta máquina).
3. `timing.py` de la skill cartoon → `phrases.json`.
4. Guión marcado (palabras clave entre *asteriscos*, una línea por frase) →
   `tools/build_caps.py phrases.json guion-marcado.txt` → array CAPS.
5. Escenas en `page.html` sobre la línea de tiempo global de la voz.
6. `node render2d.js <duración> frames` → FFmpeg → `work/picture.mp4`.
7. Música/SFX con `mix.py` de la skill cartoon (música −6 dB, se detiene en
   el giro; SFX ≤ voz) → `finish.sh` → 1080×1920 a −14 LUFS.

## Estilo visual
- Vertical 1080×1920, 30 fps. Personajes planos color piel, contorno grueso
  marrón oscuro (#3a2415), fondos pintados planos con ambiente rico y
  relacionado con el tema (nada de sets vacíos).
- Cámara: solo acercamientos (push-in / punch-in), nada de paneos ni zooms out
  bruscos; en las pausas dramáticas, deriva de zoom o micro-movimiento para
  que freezedetect no marque cuadros congelados (ningún tramo ≥0,4 s quieto).
- Transiciones con nombre: cardSlide, inkSwipe, iris, flash blanco para
  saltos de tiempo.

## Reglas de personajes (Dan, 2026-11-24 — tras la v1 de «Las cinco maletas»)
- **Cuello visible en todos**: nada de cabezas flotantes.
- **Brazos pegados al cuerpo**: hombros a ±74 y manos de reposo a ±104.
- **Cada personaje con cara propia** (`headPath` en el rig): NO repetir la
  misma cabeza redonda y ojos ovalados en todos.
  - Yerno: forma `jaw` (redonda con mandíbula), ojos redondos 30×30.
  - Esposa: forma `oval` (alta, barbilla suave), ojos 28×35 **con pestañas**.
  - Suegra: forma `wide` (ancha con carrillos), ojos pequeños 23×27 tras las
    gafas, cabeza cerca del cuerpo (gap 8) y **piernas visibles** bajo el
    vestido (dobladillo en hipY+118, piernas de 118 px).
- **Respiración siempre**: vaivén senoidal de la cabeza con `GT` (1,5 Hz,
  ±2,4 px, fase distinta por personaje) + bob corporal; nadie estático.
- Expresividad para la gracia visual: ojos que se agrandan (eyesScale),
  bocas open/laugh, manos en las mejillas, squash & stretch, temblores
  nerviosos, gota de sudor.
- **Globos de pensamiento** (`thought()`): 3–4 por corto, con contenido de la
  escena (maletas, camión de mudanza, «?», el plato soñado).

## Subtítulos (estilo viral, como las referencias de Dan)
- Anton 100 px, MAYÚSCULAS, blanco puro, `-webkit-text-stroke` 12 px negro,
  sombra dura 8 px, SIN cajas de fondo. Bloques de 1–3 palabras con pop.
- Palabras clave en amarillo #FFD600 con `<span class="hl">`.
- **Corrección 1 — el amarillo debe verse** (fallo real en la v1/v2 de
  «Las cinco maletas»): el generador viejo pasaba el bloque a mayúsculas
  DESPUÉS de insertar el span y producía `CLASS="HL"`, que CSS no reconoce:
  ninguna palabra salió amarilla. `build_caps.py` pasa el texto a mayúsculas
  primero, inserta los spans en minúscula después y VERIFICA que existan
  antes de entregar (falla en voz alta si no).
- **Corrección 2 — sin retraso** (observación de Dan en la v2): los bloques
  llegaban un poco detrás de la narración. `build_caps.py` adelanta cada
  bloque 0,12 s (LEAD) y une los límites fin→inicio, sin huecos.

## Audio y QA
- Voz de Dan al frente; música alegre sintetizada o de librería; la música
  se corta en seco en el giro de la historia.
- QA obligatorio antes de entregar: freezedetect sin tramos ≥0,4 s, sin
  cuadros negros, −14 LUFS / pico −0,8 dBFS, y lectura visual de cuadros
  extraídos del MP4 FINAL (no solo de los stills de trabajo).

## Entrega
- Al reenviar una versión corregida, usar un nombre de archivo NUEVO
  (`-v2`, `-v3`…): con el mismo nombre, el cliente del usuario muestra la
  copia en caché y parece que no cambió nada (pasó el 2026-11-24).
