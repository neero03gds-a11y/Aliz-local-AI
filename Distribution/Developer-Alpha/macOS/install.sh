#!/bin/zsh
set -euo pipefail
script_dir="${0:A:h}"
exec /usr/bin/python3 "${script_dir}/install.py" install --package "${script_dir}" "$@"
