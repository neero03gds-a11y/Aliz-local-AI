$ErrorActionPreference = "Stop"
$Root = Split-Path -Parent $PSScriptRoot
$Theme = Split-Path -Parent $Root
$Blender = "C:\Program Files\Blender Foundation\Blender 5.2\blender.exe"
$Assets = Join-Path $Root "assets\concept-markers-v26"
& $Blender --background --python "$PSScriptRoot\extract_concept_markers_v26.py" -- "$Theme\quiet-intelligence-dashboard-static-v2.png" $Assets
if ($LASTEXITCODE -ne 0) { exit $LASTEXITCODE }
& $Blender --background --python "$PSScriptRoot\build_concept_marker_master_v26.py"
if ($LASTEXITCODE -ne 0) { exit $LASTEXITCODE }
$Output = Join-Path $Root "renders\concept-markers-v26"
& $Blender --background "$Root\quiet_intelligence_concept_markers_fhd_v26.blend" --python "$PSScriptRoot\render_concept_marker_states_v26.py" -- $Output
exit $LASTEXITCODE
