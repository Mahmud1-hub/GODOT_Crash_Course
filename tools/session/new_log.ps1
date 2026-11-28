# Creates (or reopens) today's session log from Sessions/_TEMPLATE.md and opens it.
# Double-click Sessions\new_log.bat. If today's file exists, it adds a "## Session N" block instead.
$ErrorActionPreference = "Stop"
$root = [System.IO.Path]::GetFullPath((Join-Path $PSScriptRoot "..\.."))
$now = Get-Date
$dir = Join-Path $root ("Sessions\{0:yyyy}\{0:MM}" -f $now)
New-Item -ItemType Directory -Force -Path $dir | Out-Null
$file = Join-Path $dir ("{0:yyyy-MM-dd}.md" -f $now)
$utf8 = New-Object System.Text.UTF8Encoding($false)

if (-not (Test-Path $file)) {
    $t = [System.IO.File]::ReadAllText((Join-Path $root "Sessions\_TEMPLATE.md"), $utf8)
    $t = $t.Replace("# Session: YYYY-MM-DD", ("# Session: {0:yyyy-MM-dd} ({0:dddd})" -f $now))
    $t = $t.Replace("**Start:** ", ("**Start:** {0:HH:mm}" -f $now))
    [System.IO.File]::WriteAllText($file, $t, $utf8)
} else {
    $n = ([regex]::Matches([System.IO.File]::ReadAllText($file, $utf8), "(?m)^## Session \d+")).Count + 2
    $block = "`r`n`r`n## Session $n`r`n**Start:** {0:HH:mm}`r`n**End:** `r`n`r`n- `r`n" -f $now
    [System.IO.File]::AppendAllText($file, $block, $utf8)
}
Write-Host "Log: $file  (write freely; when done say 'session done' to Claude)"
Start-Process notepad.exe $file
