#!/bin/bash
# Rebuild missing local components on Apple Silicon. Requires an explicit invocation.
set -euo pipefail
here=$(cd "$(dirname "$0")" && pwd)
if [[ "${1:-}" != "--install" ]]; then
  exec bash "$here/check.sh"
fi
[[ "$(uname -s)" == Darwin && "$(uname -m)" == arm64 ]] || { echo 'Requires Apple Silicon macOS'; exit 1; }
export PATH="/opt/homebrew/bin:$PATH"
for command in python3.13 git ffmpeg ffprobe npm node curl; do command -v "$command"; done
base="$HOME/.local/share/ai-vid"
kit="$HOME/.codex/3dv-repo/kit"
mkdir -p "$base/checkpoints" "$HOME/.codex" "$HOME/Applications"
cd "$base"
checkout() {
  local path=$1 repo=$2 revision=$3
  if [[ ! -e "$path" ]]; then
    git init -q "$path"
    git -C "$path" remote add origin "https://github.com/$repo.git"
  fi
  if ! git -C "$path" rev-parse --verify HEAD >/dev/null 2>&1; then
    [[ "$(git -C "$path" remote get-url origin)" == "https://github.com/$repo.git" ]]
    git -C "$path" fetch --depth 1 origin "$revision"
    git -C "$path" checkout --detach "$revision"
  fi
  [[ "$(git -C "$path" rev-parse HEAD)" == "$revision" ]] || { echo "Check existing revision in $path"; exit 1; }
}
checkout OpenMontage OpenMontageInc/OpenMontage cdf36a075870201b164c1d865c00dbf7243c9ac0
checkout ComfyUI Comfy-Org/ComfyUI 507b58302b1a4c466d64be50aca5173c88c30da6
checkout "$HOME/.codex/3dv-repo" davidalfasunarna/3d-engineering-video-claude-skills 8978568bee82b51a956087b24992b36214931e2e
environment() {
  local path=$1
  shift
  if [[ ! -x "$path/bin/python" ]]; then python3.13 -m venv "$path"; fi
  "$path/bin/python" -m pip install "$@"
  "$path/bin/python" -m pip check
}
environment "$HOME/.codex/3dv-env" bpy==5.3.0 pillow numpy scipy pytesseract
environment montage-env -r OpenMontage/requirements.txt mcp==1.30.0
environment comfy-env -r ComfyUI/requirements.txt
environment tts-env supertonic==1.3.1
environment voice-env faster-whisper==1.2.1 av==16.1.0 ctranslate2==4.9.5
if [[ ! -x node-runtime/node_modules/.bin/nodetool-mcp ]]; then
 npm install --prefix ./node-runtime --no-audit --no-fund @nodetool-ai/cli-mcp@0.8.32 @nodetool-ai/cli@0.8.32
fi
fetch() {
  local output=$1 url=$2
  if [[ ! -s "$output" ]]; then
    curl -fL --retry 3 "$url" -o "$output.part"
    mv -n "$output.part" "$output"
  fi
}
fetch "$kit/Inter.ttf" 'https://raw.githubusercontent.com/google/fonts/main/ofl/inter/Inter%5Bopsz,wght%5D.ttf'
fetch "$kit/Baloo2.ttf" 'https://raw.githubusercontent.com/google/fonts/main/ofl/baloo2/Baloo2%5Bwght%5D.ttf'
fetch checkpoints/sd15.safetensors 'https://huggingface.co/stable-diffusion-v1-5/stable-diffusion-v1-5/resolve/main/v1-5-pruned-emaonly.safetensors'
echo '6ce0161689b3853acaa03779ec93eafe75a02f4ced659bee03f50797806fa2fa  checkpoints/sd15.safetensors' | shasum -a 256 -c -
if [[ ! -e ComfyUI/models/checkpoints/sd15.safetensors ]]; then
 ln -s "$base/checkpoints/sd15.safetensors" ComfyUI/models/checkpoints/sd15.safetensors
fi
tts-env/bin/python -c 'from supertonic import TTS; TTS(model_dir="supertonic-3")'
voice-env/bin/python -c 'from faster_whisper import WhisperModel; WhisperModel("small",device="cpu",compute_type="int8",download_root="speech-models")'
copy_missing() {
  if [[ ! -e "$2" ]]; then install -m 755 "$here/../assets/$1" "$2"; fi
}
for file in studio studio.py montage_local.py; do copy_missing "$file" "$base/$file"; done
copy_missing local.sh "$HOME/.codex/3dv-env/local.sh"
copy_missing "ComfyUI Local.command" "$HOME/Applications/ComfyUI Local.command"
if [[ ! -d "$HOME/Applications/Nodetool.app" && ! -d /Applications/Nodetool.app ]]; then
 fetch Nodetool-0.8.32-arm64.zip 'https://github.com/nodetool-ai/nodetool/releases/download/v0.8.32/Nodetool-0.8.32-arm64.zip'
 stage=$(mktemp -d "$base/desktop.XXXXXXXX")
 ditto -x -k Nodetool-0.8.32-arm64.zip "$stage"
 codesign --verify --deep --strict "$stage/Nodetool.app"
 mv -n "$stage/Nodetool.app" "$HOME/Applications/"
fi
bash "$here/check.sh"
