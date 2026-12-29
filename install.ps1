# Install the thinkrook-ppt skill for the agents on this machine.
# Usage:
#   .\install.ps1
#   .\install.ps1 -Project
param(
    [switch]$Project
)

$ErrorActionPreference = "Stop"
$Root = Split-Path -Parent $MyInvocation.MyCommand.Path
$Src = Join-Path $Root "skills\thinkrook-ppt"

if (-not (Test-Path (Join-Path $Src "SKILL.md"))) {
    throw "Skill folder is missing: $Src\SKILL.md"
}

$Python = $null
foreach ($Candidate in @("python", "py", "python3")) {
    if (Get-Command $Candidate -ErrorAction SilentlyContinue) {
        $Python = $Candidate
        break
    }
}
if (-not $Python) {
    throw "Python 3.10+ is required."
}

& $Python -m pip install -r (Join-Path $Root "requirements.txt")

function Install-Skill([string]$Dest) {
    $Parent = Split-Path -Parent $Dest
    New-Item -ItemType Directory -Force -Path $Parent | Out-Null
    if (Test-Path $Dest) {
        Remove-Item -Recurse -Force $Dest
    }
    Copy-Item -Recurse -Force $Src $Dest
    Write-Host "Installed $Dest"
}

if ($Project) {
    Install-Skill (Join-Path (Get-Location) ".agents\skills\thinkrook-ppt")
    Install-Skill (Join-Path (Get-Location) ".claude\skills\thinkrook-ppt")
    Install-Skill (Join-Path (Get-Location) ".grok\skills\thinkrook-ppt")
    Install-Skill (Join-Path (Get-Location) ".cursor\skills\thinkrook-ppt")
} else {
    $HomeDir = $env:USERPROFILE
    Install-Skill (Join-Path $HomeDir ".agents\skills\thinkrook-ppt")
    Install-Skill (Join-Path $HomeDir ".claude\skills\thinkrook-ppt")
    Install-Skill (Join-Path $HomeDir ".grok\skills\thinkrook-ppt")
    Install-Skill (Join-Path $HomeDir ".gemini\config\skills\thinkrook-ppt")
    Install-Skill (Join-Path $HomeDir ".cursor\skills\thinkrook-ppt")
}

Write-Host ""
Write-Host "Done. Restart the agent, then ask it to build a lecture with the thinkrook-ppt skill."
Write-Host "Put course scripts in the folder where you want outputs\ written."
