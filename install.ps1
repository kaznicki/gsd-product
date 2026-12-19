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
$py2 = Get-Command python -ErrorAction SilentlyContinue
if (-not $py -and -not $py2) { Write-Warning "Python 3.9+ not found on PATH; install it." }
elseif (-not $py) { Write-Host "Note: only 'python' found; the skills fall back to it automatically." }
Write-Host "Done. Restart Claude Code, then run /gsd-product in a project folder."
