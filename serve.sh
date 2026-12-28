#!/bin/sh
# Serve this folder over HTTP for the browser (wasm) build - Linux / macOS.
# Run it from a terminal (./serve.sh) or double-click it in a file manager
# that allows running scripts. Options: --port 8080  --no-open
cd "$(dirname "$0")" || exit 1
if command -v python3 >/dev/null 2>&1; then
  exec python3 serve.py "$@"
elif command -v python >/dev/null 2>&1; then
  exec python serve.py "$@"
fi
echo "Python 3 is needed to serve this folder."
echo "Either install python3, or serve this folder with any static web server"
echo "(for example: npx serve .  /  php -S 127.0.0.1:8080) and open the address it prints."
exit 1
