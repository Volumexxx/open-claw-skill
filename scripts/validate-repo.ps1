$ErrorActionPreference = "Stop"

$repoRoot = Split-Path -Parent $PSScriptRoot
$skillCreatorRoot = "C:/Users/liwenhan.LONGHU/.codex/skills/.system/skill-creator"
$validator = Join-Path $skillCreatorRoot "scripts/quick_validate.py"

Write-Host "Running unit tests..."
python -m unittest discover -s (Join-Path $repoRoot "tests") -v

Write-Host ""
Write-Host "Validating skills..."
$skillDirs = Get-ChildItem -Path (Join-Path $repoRoot "skills") -Directory
foreach ($skillDir in $skillDirs) {
  Write-Host " - $($skillDir.Name)"
  python -X utf8 $validator $skillDir.FullName
}

Write-Host ""
Write-Host "Repository validation completed."
