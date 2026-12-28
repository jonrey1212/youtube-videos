#!/bin/bash
# Installs the free voice model and drawing libraries. Safe to run again.
set -e
mkdir -p ~/kokoro; for f in kokoro-v1.0.int8.onnx voices-v1.0.bin; do [ -s ~/kokoro/$f ] || curl -fsSL -o ~/kokoro/$f https://github.com/thewh1teagle/kokoro-onnx/releases/download/model-files-v1.0/$f; done
pip install --break-system-packages -q kokoro-onnx soundfile cairocffi scipy pillow numpy
fc-list | grep -qi anton && echo "font ok" || echo "WARNING: Anton font missing"
