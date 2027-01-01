#!/bin/bash
cd "$HOME/.local/share/ai-vid/ComfyUI" || exit 1
exec ../comfy-env/bin/python main.py --offline --listen 127.0.0.1 --disable-all-custom-nodes --preview-method none --auto-launch
