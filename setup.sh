#!/usr/bin/env bash
# Deja listo el estudio de video de Dan en un solo paso:
#   1. Dependencias Node del estudio 3D (three + playwright).
#      El motor 2D de inhouse-2d-short reutiliza estos mismos módulos
#      (su render2d.js carga Playwright desde make-3d-video/studio),
#      así que no necesita un npm install aparte.
#   2. Navegador Chromium para Playwright.
#   3. Entorno virtual .venv con edge-tts (y numpy) para las herramientas
#      de audio/tiempos de cartoon-audio-short-flow e inhouse-2d-short.
#
# Uso:  bash setup.sh
set -e
cd "$(dirname "$0")"

echo "==> 1/3 Dependencias Node (make-3d-video/studio)"
(cd make-3d-video/studio && npm install)

echo "==> 2/3 Chromium para Playwright"
(cd make-3d-video/studio && npx playwright install chromium) \
  || echo "    AVISO: la descarga de Chromium falló; el estudio 3D/2D la necesitará antes de renderizar."

echo "==> 3/3 Entorno virtual Python (.venv) con edge-tts"
python3 -m venv .venv
.venv/bin/pip install --upgrade pip
.venv/bin/pip install edge-tts numpy

echo ""
echo "Estudio listo:"
echo "  - 3D:  make-3d-video/studio/render.js (three.js, 1080x1920 por defecto)"
echo "  - 2D:  inhouse-2d-short/engine/render2d.js (Canvas 2D, reutiliza el node_modules del estudio)"
echo "  - Voz: .venv/bin/edge-tts (ojo: en la máquina de Muse un proxy bloquea el"
echo "         servidor de Microsoft; Dan suministra los audios de diálogo)."
