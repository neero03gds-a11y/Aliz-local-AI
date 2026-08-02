#!/bin/zsh
set -euo pipefail
target_app="${HOME}/Applications/ALL-is-One.app"
if [[ ! -e "${target_app}" ]]; then
  print "Az ALL-is-One Developer Alpha nincs telepítve."
  exit 0
fi
trash_target="${HOME}/.Trash/ALL-is-One.$(date +%Y%m%d-%H%M%S).app"
mv "${target_app}" "${trash_target}"
print "Az alkalmazás a Kukába került: ${trash_target}"
