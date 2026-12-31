$ErrorActionPreference = "Stop"
Set-Location $PSScriptRoot
$out = Join-Path $PWD "Room-for-Pip.mp4"
$hash = "18136e91e0743a4018d47ecbfd7609d51ae86669703fcbf9eed89cf0bce71853"
if (!(Test-Path $out)) {
    $temp = [System.IO.Path]::GetTempFileName()
    try {
        $file = [System.IO.File]::OpenWrite($temp)
        try {
            foreach ($part in @("00", "01", "02")) {
                $stream = [System.IO.File]::OpenRead((Join-Path $PWD "print/film.$part"))
                try { $stream.CopyTo($file) } finally { $stream.Dispose() }
            }
        } finally { $file.Dispose() }
        if ((Get-FileHash $temp).Hash -ne $hash) { throw "Incorrect film checksum" }
        Move-Item $temp $out
    } finally { if (Test-Path $temp) { Remove-Item $temp } }
}
if ((Get-FileHash $out).Hash -ne $hash) { throw "This file is a different cut." }
Write-Output "Original film verified."
