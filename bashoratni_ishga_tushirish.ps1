$ErrorActionPreference = "Stop"

$ProjectPath = "D:\shokh_005\Data Analysis\sport_bashorat"
$LogDir = Join-Path $ProjectPath "logs"
$LogFile = Join-Path $LogDir "bashorat.log"

New-Item -ItemType Directory -Path $LogDir -Force | Out-Null
Set-Location $ProjectPath

"===== $(Get-Date -Format 'yyyy-MM-dd HH:mm:ss') =====" |
    Out-File -FilePath $LogFile -Append -Encoding utf8

try {
    if (!(Test-Path ".env.docker")) {
        throw ".env.docker fayli topilmadi!"
    }

    $output = & docker run --rm --network superset_default --env-file .env.docker sport-bashorat:latest 2>&1
    $exitCode = $LASTEXITCODE

    $output | Out-File -FilePath $LogFile -Append -Encoding utf8

    if ($exitCode -ne 0) {
        throw "Docker konteynerida xatolik yuz berdi. Exit code: $exitCode"
    }

    "MUVAFFAQIYATLI: Bashorat natijalari bazaga saqlandi." |
        Out-File -FilePath $LogFile -Append -Encoding utf8
}
catch {
    "XATOLIK: $($_.Exception.Message)" |
        Out-File -FilePath $LogFile -Append -Encoding utf8
    exit 1
}
