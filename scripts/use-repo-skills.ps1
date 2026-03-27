$ErrorActionPreference = "Stop"

$repoRoot = Split-Path -Parent $PSScriptRoot
$skillsDir = (Join-Path $repoRoot "skills").Replace("\", "/")
$openClawDir = Join-Path $HOME ".openclaw"
$configPath = Join-Path $openClawDir "openclaw.json"

if (-not (Test-Path $openClawDir)) {
  New-Item -ItemType Directory -Path $openClawDir | Out-Null
}

$config = @{
  skills = @{
    load = @{
      watch = $true
      watchDebounceMs = 250
      extraDirs = @($skillsDir)
    }
  }
}

$config | ConvertTo-Json -Depth 10 | Set-Content -Path $configPath -Encoding UTF8

Write-Host "Wrote OpenClaw config to $configPath"
Write-Host "Configured skills.load.extraDirs:"
Write-Host " - $skillsDir"
