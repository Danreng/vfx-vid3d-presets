# PLAN — "Las cinco maletas de mi suegra" (2D cartoon short)

Medido el 2026-11-24 con `scripts/timing.py` sobre la voz de Dan:
`workspace/user/files/mi__suegra_video.mp3` — **35,87 s**, 86 palabras, 25 frases, 1076 fotogramas a 30 fps.
Las pausas reales caen a final de frase, así que la sincronía es fiable (±0,3 s).
Detalle completo por frase en `phrases.json` (mismo directorio).

## Escenas (1 ubicación + 1 luz por escena, máx. 10 s por generación Flow)

| Escena | Lugar / luz | Ventana | Frases | Duración |
|---|---|---|---|---|
| 1 | Sala, día | 0,00–5,66 | 1–3: anuncio + "viene con cinco maletas" | 5,7 s |
| 2 | Aeropuerto, día | 6,02–12,87 | 4–6: carrito de mudanza + "Yo sonrío… por fuera" | 6,9 s |
| 3 | Cocina, tarde | 13,28–19,75 | 7–12: maletas 1–3 (queso, chiles y mole, tortillas) | 6,5 s |
| 4 | Cocina, tarde | 20,02–30,45 | 13–22: maleta 4 (dulces, café, olla reliquia) + quinta vacía | **10,4 s ⚠️** |
| 5 | Comedor, noche cálida | 30,45–35,87 | 23–25: pavo bañado en mole + "El mejor Thanksgiving" | 5,4 s |

## ⚠️ Escena 4: 0,4 s por encima del límite de 10 s

La Escena 4 dura 10,43 s y una generación Flow cubre 10 s. Dos opciones (decide Dan):
- **A — dividir en 6 escenas** (recomendado por la skill): Cocina-4a 20,02–24,54
  (maleta 4) y Cocina-4b 24,93–30,45 (la quinta vacía). Corte limpio en
  "¿Y la quinta?" (24,93), misma ubicación e imagen de fondo.
- **B — mantener 5 escenas**: generar 10 s y estirar el clip ~4 % en el editor
  hasta 10,43 s (dentro del límite de ±8 % de la skill).

## Beats por escena (1 beat por frase, fusionando las mini-frases)

- **Escena 1 (3 beats):** 0,00–2,34 esposa anuncia la visita (yerno tranquilo);
  2,74–4,29 "Y no viene sola:" (yerno se pone pálido, punch-in); 4,29–5,66
  "viene con cinco maletas" + sello **5 MALETAS**.
- **Escena 2 (3 beats):** 6,02–10,68 suegra empuja el carrito con las 5 maletas
  de colores; 11,08–11,63 "Yo sonrío…"; 12,14–12,87 "…por fuera" (sonrisa tensa).
- **Escena 3 (3 beats):** 13,28–15,27 maleta 1 queso; 15,27–16,64 maleta 2 chiles
  y mole; 16,85–19,75 maleta 3 tortillas y más tortillas.
- **Escena 4 (4 beats):** 20,02–22,34 maleta 4 dulces, café y olla; 22,34–24,54
  "según ella, es reliquia de familia"; 24,93–26,34 "¿Y la quinta? Vacía.";
  26,75–30,45 "Es para llevarme lo que sobre", dice, toda seria.
- **Escena 5 (3 beats):** 30,45–31,15 "Esa noche,"; 31,15–33,95 pavo bañado en
  mole; 33,95–35,87 "El mejor Thanksgiving de nuestras vidas" (cierre, golpe
  suave; la música se corta aquí según la skill).

## Textos en pantalla (montaje final, NO en los prompts de Flow)

Dan pidió textos estilo TikTok como en sus 3 capturas. Omni deforma el texto,
así que van en el montaje, con estas ventanas medidas:
- Sello rojo **5 MALETAS**: 4,29–5,66 (sobre "viene con cinco maletas").
- Subtítulos blancos con borde negro, palabra clave en amarillo, en bloques
  cortos siguiendo las 25 frases de `phrases.json` (ej. "CINCO MALETAS",
  "QUESO", "MOLE", "VACÍA", "PAVO BAÑADO EN MOLE").

## Estado

- Paquete 1 (prompts de imagen: Familia-Style + 3 personajes + 4 escenarios)
  entregado por el agente principal el 2026-11-24 23:38 UTC. Falta que Dan
  genere las 8 imágenes en Flow y las suba para revisión.
- Cuando lleguen: revisarlas una por una y entregar el prompt de vídeo de la
  Escena 1 (Paquete 2), escena por escena.
- Plazo natural: el corto es de Thanksgiving, que es el jueves 2026-11-26.
