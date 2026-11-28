# Stage checker (CodeCrafters style) for course projects.
# Usage:  .\check.bat          -> test every stage up to your current stage
#         .\check.bat 3        -> test stages 1..3 only
# On success at your current stage, it unlocks the next stage.
param([string]$Stage = "", [switch]$NoPause)

$ErrorActionPreference = "Stop"
$proj = $PSScriptRoot
$godot = [System.IO.Path]::GetFullPath((Join-Path $proj "..\..\Engine\Godot_v4.7.2-stable_win64_console.exe"))
if (-not (Test-Path $godot)) {
    Write-Host "[ERROR] Godot not found at $godot" -ForegroundColor Red
    Write-Host "        Expected the course engine in E:\GODOT_Crash_Course\Engine\ (see Engine\README.md)."
    exit 2
}

$stageFile = Join-Path $proj ".course\stage.txt"
$current = [int]((Get-Content $stageFile -Raw).Trim())
$released = @(Get-ChildItem (Join-Path $proj "stages") -Filter "stage_*.md").Count

$target = $current
if ($Stage -match '^\d+$') { $target = [Math]::Min([int]$Stage, $current) }

$tests = @()
for ($i = 1; $i -le $target; $i++) {
    $pattern = "test_stage_{0:D2}_*.gd" -f $i
    Get-ChildItem (Join-Path $proj "tests") -Filter $pattern | ForEach-Object { $tests += "res://tests/" + $_.Name }
}
if ($tests.Count -eq 0) { Write-Host "[ERROR] No tests found for stages 1..$target." -ForegroundColor Red; exit 2 }

Write-Host ""
Write-Host "=== Checking stages 1..$target  (current stage: $current of $released released) ===" -ForegroundColor Cyan
Write-Host "Importing project (registers new scripts/scenes)..."
# Start-Process keeps Godot's error output (e.g. script parse errors) visible
# without PowerShell treating it as a fatal error.
$log = Join-Path $env:TEMP "godot_course_import.log"
Start-Process -FilePath $godot -ArgumentList @("--headless", "--path", "`"$proj`"", "--import") `
    -NoNewWindow -Wait -RedirectStandardOutput $log -RedirectStandardError "$log.err" | Out-Null

$gutArgs = @("--headless", "--path", "`"$proj`"", "-s", "addons/gut/gut_cmdln.gd",
             ("-gtest=" + ($tests -join ",")), "-gexit", "-glog=1")
$proc = Start-Process -FilePath $godot -ArgumentList $gutArgs -NoNewWindow -Wait -PassThru
$code = $proc.ExitCode

Write-Host ""
if ($code -eq 0) {
    if ($target -eq $current) {
        Write-Host ("[PASS] Stage {0} passed!" -f $current) -ForegroundColor Green
        if ($current -lt $released) {
            $next = $current + 1
            Set-Content -Path $stageFile -Value $next -Encoding ascii
            Write-Host ("       Stage {0} unlocked -> read stages\stage_{0:D2}.md" -f $next) -ForegroundColor Green
        } else {
            Write-Host "       You've passed every released stage. Tell Claude; the next stages unlock with the next week's materials." -ForegroundColor Green
        }
    } else {
        Write-Host ("[PASS] Stages 1..{0} pass." -f $target) -ForegroundColor Green
    }
} else {
    Write-Host ("[NOT YET] Some checks failed. Read the messages above: each [Failed] line tells you what to fix.") -ForegroundColor Yellow
    Write-Host ("          A 'SCRIPT ERROR' / 'Parse Error' means a script has a typo: open it in Godot and fix the red line first.") -ForegroundColor Yellow
    Write-Host ("          Stuck for 20+ minutes? Open the Hints in stages\stage_{0:D2}.md, then ask Claude." -f $current) -ForegroundColor Yellow
}
if (-not $NoPause) { Read-Host "Press Enter to close" | Out-Null }
exit $code
