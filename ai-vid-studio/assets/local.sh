source "$HOME/.codex/3dv-env/bin/activate"
export PATH="$VIRTUAL_ENV/bin:/opt/homebrew/bin:$PATH"
export KIT="$HOME/.codex/3dv-repo/kit" PY="$VIRTUAL_ENV/bin/python3" KIT_DEVICE=CPU TESSDATA_PREFIX="$VIRTUAL_ENV/tessdata"
export SEPTIC_FONT="$KIT/Inter.ttf"
if [[ ! -d "$TESSDATA_PREFIX" ]]; then unset TESSDATA_PREFIX; fi
