#!/bin/zsh
set -euo pipefail

script_dir="${0:A:h}"
application_root="${script_dir:h}"
project_root="${application_root:h}"
source_dir="${project_root}/Visual/Dashboard-Shell/Prototype/"
target_dir="${script_dir}/Dashboard/"
mode="${1:---check}"

if [[ ! -f "${source_dir}app/page.tsx" || ! -f "${source_dir}app/dashboard-contract.ts" || ! -f "${source_dir}MAC_CODI_DASHBOARD_HANDOFF.md" ]]; then
  print -u2 "A vizuális Dashboard forrása nem található: ${source_dir}"
  exit 1
fi

mkdir -p "${target_dir}"
rsync_options=(
  -a
  --delete
  --exclude '.git/' \
  --exclude 'node_modules/' \
  --exclude '.vinext/' \
  --exclude '.next/' \
  --exclude 'dist/' \
  --exclude '.wrangler/' \
  --exclude 'tsconfig.tsbuildinfo' \
  --exclude 'package.json' \
  --exclude 'package-lock.json' \
  --exclude 'pnpm-lock.yaml' \
  --exclude 'INTEGRATION.md' \
  --exclude 'README.md' \
  --exclude 'MAC_CODI_DASHBOARD_HANDOFF.md' \
  --exclude 'DASHBOARD_CODI_STATUS_AND_NEXT_STEPS.md' \
  --exclude '/DashboardShell.tsx' \
  --exclude '/DashboardWidget.tsx' \
  --exclude '/rendered-html.test.mjs' \
  --exclude '/shell.css' \
  --exclude '/widget.css' \
  --exclude 'app/dashboard-contract.ts' \
  --exclude 'app/control-application.ts' \
  --exclude 'app/personalization.tsx' \
  --exclude 'app/provider-preference.ts' \
  --exclude 'app/shell/DashboardShell.tsx' \
  --exclude 'app/shell/shell.css' \
  --exclude 'app/widget/DashboardWidget.tsx' \
  --exclude 'app/widget/widget.css' \
  --exclude 'app/windows/PreviewWindowContent.tsx' \
  --exclude 'app/windows/preview-windows.css' \
  --exclude 'worker/index.ts' \
  --exclude 'tests/rendered-html.test.mjs'
)

case "${mode}" in
  --check)
    rsync "${rsync_options[@]}" -ni "${source_dir}" "${target_dir}"
    print "Csak ellenőrzés történt; a Presentation/Dashboard nem változott."
    ;;
  --apply)
    rsync "${rsync_options[@]}" "${source_dir}" "${target_dir}"
    print "A Presentation/Dashboard jóváhagyott frissítése elkészült."
    ;;
  *)
    print -u2 "Használat: ${0:t} [--check|--apply]"
    exit 2
    ;;
esac
