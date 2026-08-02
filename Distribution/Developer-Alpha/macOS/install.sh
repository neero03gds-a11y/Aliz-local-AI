#!/bin/zsh
set -euo pipefail
script_dir="${0:A:h}"
source_app="${script_dir}/ALL-is-One.app"
target_root="${HOME}/Applications"
target_app="${target_root}/ALL-is-One.app"

"${script_dir}/verify.sh"
if [[ -e "${target_app}" && "${1:-}" != "--replace" ]]; then
  print -u2 "Már létezik telepítés: ${target_app}. Használd az explicit --replace kapcsolót."
  exit 2
fi
mkdir -p "${target_root}"
if [[ -e "${target_app}" ]]; then
  backup="${target_root}/ALL-is-One.previous.app"
  [[ -e "${backup}" ]] && mv "${backup}" "${HOME}/.Trash/ALL-is-One.previous.$(date +%Y%m%d-%H%M%S).app"
  mv "${target_app}" "${backup}"
fi
/usr/bin/ditto "${source_app}" "${target_app}"
print "Telepítve: ${target_app}"
