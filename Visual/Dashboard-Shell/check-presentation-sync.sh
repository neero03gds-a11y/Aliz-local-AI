#!/bin/zsh
set -euo pipefail

script_dir="${0:A:h}"
project_root="${script_dir:h:h}"
source_dir="${script_dir}/Prototype/"
target_dir="${project_root}/ALL-is-One/Presentation/Dashboard/"

if [[ ! -d "${source_dir}" ]]; then
  print -u2 "Hiányzó Visual Dashboard-forrás: ${source_dir}"
  exit 1
fi

if [[ ! -d "${target_dir}" ]]; then
  print -u2 "Hiányzó Presentation Dashboard-példány: ${target_dir}"
  exit 1
fi

# Ezekben a fájlokban a Presentation Alpha saját Core-, provider- és
# életciklus-integrációt tart fenn. Visual-oldali eltérésüket kézzel kell
# összeolvasztani; automatikus forrásfelülírásuk nem engedélyezett.
protected_paths=(
  app/dashboard-contract.ts
  app/control-application.ts
  app/personalization.tsx
  app/provider-preference.ts
  app/shell/DashboardShell.tsx
  app/shell/shell.css
  app/widget/DashboardWidget.tsx
  app/widget/widget.css
  app/windows/PreviewWindowContent.tsx
  app/windows/preview-windows.css
  worker/index.ts
  tests/rendered-html.test.mjs
)

print "Dashboard átadási ellenőrzés (csak olvasás)"
print "Visual:       ${source_dir}"
print "Presentation: ${target_dir}"
print

protected_differences=()
for relative_path in "${protected_paths[@]}"; do
  source_path="${source_dir}${relative_path}"
  target_path="${target_dir}${relative_path}"

  if [[ ! -e "${source_path}" || ! -e "${target_path}" ]] || ! cmp -s "${source_path}" "${target_path}"; then
    protected_differences+=("${relative_path}")
  fi
done

print "A Visual-forrás teljes, szimulált átadási eltérése:"
rsync -ani --delete \
  --exclude '.git/' \
  --exclude 'node_modules/' \
  --exclude '.vinext/' \
  --exclude '.next/' \
  --exclude 'dist/' \
  --exclude '.wrangler/' \
  --exclude 'tsconfig.tsbuildinfo' \
  "${source_dir}" "${target_dir}"

print
if (( ${#protected_differences[@]} > 0 )); then
  print -u2 "BLOKKOLVA: az automatikus átadás Presentation-integrációt érintene:"
  for relative_path in "${protected_differences[@]}"; do
    print -u2 -- "- ${relative_path}"
  done
  print -u2 "Ezeket kézzel, funkciónként kell összeolvasztani és tesztelni."
  exit 2
fi

print "RENDBEN: a védett Presentation-integrációs fájlok azonosak."
print "Ez az eszköz nem másol és nem módosít fájlokat."
