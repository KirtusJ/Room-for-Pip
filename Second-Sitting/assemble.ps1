$ErrorActionPreference = "Stop"
Set-Location $PSScriptRoot
$out = Join-Path $PWD "Room-for-Pip-Second-Sitting.mp4"
$hash = "90eab7ea878a289c0c489ddf1e908ca99d2e8269dc7532e8e0dbe339bdf56312"
if (!(Test-Path $out)) {
    $temp = [System.IO.Path]::GetTempFileName()
    try {
        $file = [System.IO.File]::OpenWrite($temp)
        try {
            foreach ($part in @("00", "01", "02", "03")) {
                $stream = [System.IO.File]::OpenRead((Join-Path $PWD "print/film.$part"))
                try { $stream.CopyTo($file) } finally { $stream.Dispose() }
            }
        } finally { $file.Dispose() }
        if ((Get-FileHash $temp).Hash -ne $hash) { throw "Incorrect film checksum" }
        Move-Item $temp $out
    } finally { if (Test-Path $temp) { Remove-Item $temp } }
}
if ((Get-FileHash $out).Hash -ne $hash) { throw "This file is a different cut." }
Write-Output "Second Sitting verified."
