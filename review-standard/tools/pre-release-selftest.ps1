# pre-release-selftest.ps1 - assertion harness for the v2 machine gates.
#
# Three assertions:
#   A1 历史件不受 v2 追溯影响（一个已知 PASS 包仍 PASS）
#   A2 新件（授权时间=现在）必须被 v2 咬住（至少一门 FAIL）
#   A3 --strict 对历史件亦按 v2 判（同一包出现 FAIL）
#
# ASCII-only on purpose (Windows PowerShell 5.1 reads BOM-less .ps1 as ANSI).
#
# Usage: powershell -NoProfile -ExecutionPolicy Bypass -File tools\pre-release-selftest.ps1

$ErrorActionPreference = 'Continue'
$Root = 'D:\deepseek-harness\default-workspace'
Set-Location $Root

$NODE = 'C:\Users\Administrator\.dsh\dsh-runtimes\dsh-primary-runtime\dependencies\node\bin\node.exe'
$CHECK = 'tools\pre-release-check.mjs'
$LEGACY = 'work\lgd-protocol-v0.1-20261109'

function Run-Check([string]$dir, [string[]]$extra = @()) {
  $args = @($CHECK, '--dir', $dir) + $extra
  $out = & $NODE @args 2>&1 | Out-String
  $verdict = 'BLOCKED'
  if ($out -match 'VERDICT: PASS') { $verdict = 'PASS' }
  $fails = @()
  foreach ($m in [regex]::Matches($out, '\[FAIL\]\s+(\S+)')) { $fails += $m.Groups[1].Value }
  return @{ verdict = $verdict; fails = $fails; raw = $out }
}

$ok = 0
$bad = 0
function Assert([string]$name, [bool]$cond, [string]$detail) {
  if ($cond) { Write-Output "[PASS] $name - $detail"; $script:ok++ }
  else { Write-Output "[FAIL] $name - $detail"; $script:bad++ }
}

# ---- A1: legacy package unaffected ----
if (-not (Test-Path $LEGACY)) {
  Write-Output "[SKIP] A1 - $LEGACY not found"
} else {
  $r = Run-Check $LEGACY
  Assert 'A1 legacy unaffected' ($r.verdict -eq 'PASS') "verdict=$($r.verdict) fails=[$($r.fails -join ',')]"
}

# ---- A2: new package must trip v2 ----
$tmp = '.tmp-selftest-new'
if (Test-Path $tmp) { Remove-Item $tmp -Recurse -Force }
if (Test-Path $LEGACY) {
  Copy-Item $LEGACY $tmp -Recurse
  try { (Get-Item "$tmp\authorization.md").LastWriteTime = Get-Date } catch {}
  $r2 = Run-Check $tmp
  $v2hit = @($r2.fails | Where-Object { $_ -in @('P2', 'P3', 'P4', 'P7', 'P8', 'P13') })
  Assert 'A2 new package blocked by v2' ($r2.verdict -eq 'BLOCKED' -and $v2hit.Count -gt 0) "verdict=$($r2.verdict) v2fails=[$($v2hit -join ',')]"
  Remove-Item $tmp -Recurse -Force -ErrorAction SilentlyContinue
} else {
  Write-Output '[SKIP] A2 - fixture missing'
}

# ---- A3: --strict forces v2 on legacy ----
if (Test-Path $LEGACY) {
  $r3 = Run-Check $LEGACY @('--strict')
  $v2hit3 = @($r3.fails | Where-Object { $_ -in @('P2', 'P3', 'P4', 'P7', 'P8', 'P13') })
  Assert 'A3 strict applies v2 to legacy' ($r3.verdict -eq 'BLOCKED' -and $v2hit3.Count -gt 0) "verdict=$($r3.verdict) v2fails=[$($v2hit3 -join ',')]"
}

Write-Output ''
Write-Output ("SELFTEST " + $(if ($bad -eq 0) { 'PASS' } else { 'FAIL' }) + " ($ok passed, $bad failed)")
exit $(if ($bad -eq 0) { 0 } else { 1 })
