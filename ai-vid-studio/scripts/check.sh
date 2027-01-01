#!/bin/bash
set -u
base="$HOME/.local/share/ai-vid"
missing=0
for file in "$base"/{studio,studio.py,montage_local.py,ComfyUI/main.py,ComfyUI/models/checkpoints/sd15.safetensors,OpenMontage/tools/video/video_stitch.py,supertonic-3/onnx/tts.json,node-runtime/node_modules/.bin/nodetool-mcp} "$base"/{tts,voice,comfy,montage}-env/bin/python "$HOME"/.codex/{3dv-env/local.sh,3dv-repo/kit/GUIDE.md,3dv-repo/kit/Inter.ttf,3dv-repo/kit/Baloo2.ttf}; do
 if [[ ! -s "$file" ]]; then echo "Missing $file"; missing=1; fi
done
for tool in ffmpeg ffprobe node; do
 command -v "$tool" || missing=1
done
if ! compgen -G "$base/speech-models/models--Systran--faster-whisper-small/snapshots/*/model.bin" >/dev/null; then
 echo "Missing Whisper Small"; missing=1
fi
if [[ "$missing" == 0 ]]; then echo "Core files present"; fi
exit "$missing"
