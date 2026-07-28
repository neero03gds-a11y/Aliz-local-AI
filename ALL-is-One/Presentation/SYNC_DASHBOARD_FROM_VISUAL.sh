#!/bin/zsh
set -euo pipefail

source_dir="/Users/szabogabor/Documents/ALL-is-One_Project/Dashboard/"
target_dir="/Users/szabogabor/ALL-is-One_Project/ALL-is-One/Presentation/Dashboard/"

if [[ ! -f "${source_dir}app/page.tsx" || ! -f "${source_dir}app/dashboard-contract.ts" ]]; then
  print -u2 "A vizuális Dashboard forrása nem található: ${source_dir}"
  exit 1
fi

mkdir -p "${target_dir}"
rsync -a --delete \
  --exclude '.git/' \
  --exclude 'node_modules/' \
  --exclude '.vinext/' \
  --exclude '.next/' \
  --exclude 'dist/' \
  --exclude '.wrangler/' \
  --exclude 'tsconfig.tsbuildinfo' \
  --exclude 'INTEGRATION.md' \
  "${source_dir}" "${target_dir}"

print "A Presentation/Dashboard frissítése elkészült."
