$python = "D:\shokh_005\Data Analysis\sport_bashorat\venv\Scripts\python.exe"
$folder = "D:\shokh_005\Data Analysis\sport_bashorat"

$existing = Get-NetTCPConnection -LocalPort 8091 -State Listen -ErrorAction SilentlyContinue

if (-not $existing) {
    Start-Process -FilePath $python `
        -ArgumentList "-m http.server 8091 --bind 127.0.0.1 --directory `"$folder`"" `
        -WindowStyle Hidden
}
