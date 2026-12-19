# Installs gsdProduct skills into ~/.claude/skills (Windows PowerShell)
$src  = Join-Path $PSScriptRoot "skills"
$dest = Join-Path $HOME ".claude\skills"
New-Item -ItemType Directory -Force $dest | Out-Null
foreach ($d in Get-ChildItem $src -Directory) {
  $t = Join-Path $dest $d.Name
  if (Test-Path $t) { Remove-Item $t -Recurse -Force }
  Copy-Item $d.FullName $t -Recurse
  Write-Host "installed $($d.Name)"
}
$py = Get-Command python3 -ErrorAction SilentlyContinue
if (-not $py) { Write-Warning "python3 not found on PATH. The skills call 'python3'; install Python 3.9+ or alias it." }
Write-Host "Done. Restart Claude Code, then run /gsd-product in a project folder."
