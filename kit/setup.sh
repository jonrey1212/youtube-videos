#!/bin/bash
# Installs the free voice, the speech checker and the drawing libraries. Safe to run again.
set -e
mkdir -p ~/vm; cd ~/vm; B=https://github.com/k2-fsa/sherpa-onnx/releases/download
for f in tts-models/sherpa-onnx-supertonic-3-tts-int8-2026-05-11 asr-models/sherpa-onnx-nemo-parakeet-tdt-0.6b-v2-int8; do [ -d "$(basename $f)" ] || curl -fsSL $B/$f.tar.bz2 | tar xj; done
pip install --break-system-packages -q sherpa-onnx soundfile cairocffi scipy pillow numpy opencv-python-headless
fc-list | grep -q "Inter Display" && echo "font ok" || echo "WARNING: Inter Display font missing"
