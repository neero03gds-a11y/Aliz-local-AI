$ErrorActionPreference = "Stop"
$Root = Split-Path -Parent $PSScriptRoot
$Theme = Split-Path -Parent $Root
$Blender = "C:\Program Files\Blender Foundation\Blender 5.2\blender.exe"
$AssetRoot = Join-Path $Root "assets\pixel-field-v18"
& $Blender --background --python "$PSScriptRoot\extract_quiet_field_fhd_v22.py" -- "$Theme\concept.png" "$AssetRoot\quiet_field_fhd_v22.bin" "$AssetRoot\quiet_slit_fhd_v22.csv"
if ($LASTEXITCODE -ne 0) { exit $LASTEXITCODE }
& $Blender --background --python "$PSScriptRoot\build_quiet_pixel_master_fhd_v22.py"
if ($LASTEXITCODE -ne 0) { exit $LASTEXITCODE }
Write-Output "QI_FHD_MASTER_V22_READY=$Root\quiet_intelligence_pixel_particle_master_fhd_v22.blend"
