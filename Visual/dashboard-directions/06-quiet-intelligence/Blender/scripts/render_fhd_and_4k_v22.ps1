$ErrorActionPreference = "Stop"
$Root = Split-Path -Parent $PSScriptRoot
$Blender = "C:\Program Files\Blender Foundation\Blender 5.2\blender.exe"
$Master = Join-Path $Root "quiet_intelligence_pixel_particle_master_fhd_v22.blend"
$Output = Join-Path $Root "renders\resolution-gates-v22"
& $Blender --background $Master --python "$PSScriptRoot\render_fhd_and_4k_v22.py" -- $Output fhd
if ($LASTEXITCODE -ne 0) { exit $LASTEXITCODE }
& $Blender --background $Master --python "$PSScriptRoot\render_fhd_and_4k_v22.py" -- $Output 4k
exit $LASTEXITCODE
