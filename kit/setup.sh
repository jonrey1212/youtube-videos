#!/bin/bash
# Installs the free voice, speech checker, audio tools and 3D library. Safe to run again. Run it inside your working copy of kit/.
set -e
D="$PWD"; mkdir -p ~/vm; cd ~/vm; B=https://github.com/k2-fsa/sherpa-onnx/releases/download
for f in tts-models/sherpa-onnx-supertonic-3-tts-int8-2026-05-11 asr-models/sherpa-onnx-nemo-parakeet-tdt-0.6b-v2-int8; do [ -d "$(basename $f)" ] || curl -fsSL $B/$f.tar.bz2 | tar xj; done
pip install --break-system-packages -q sherpa-onnx soundfile scipy numpy praat-parselmouth playwright
cd "$D"; [ -f package.json ] || npm init -y >/dev/null; npm i three@0.170 --silent
fc-list | grep -q "Inter Display" && echo "font ok" || echo "WARNING: Inter Display font missing"; ls /usr/bin/google-chrome
