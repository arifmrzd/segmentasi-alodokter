# Mengambil screenshot satu halaman penuh untuk setiap halaman dengan Chrome headless.
# Aplikasi harus sudah berjalan di http://localhost:8501. Jalankan: powershell -File scripts\ambil_screenshot.ps1
param(
    [string]$Chrome = "C:\Program Files\Google\Chrome\Application\chrome.exe",
    [string]$Base = "http://localhost:8501",
    [string[]]$Only = @()
)
$out = Join-Path (Resolve-Path (Join-Path $PSScriptRoot "..")) "docs\screenshots"
New-Item -ItemType Directory -Force $out | Out-Null
$pages = [ordered]@{
    "1_ringkasan" = @("", 1600, 120000); "2_data" = @("data", 2300, 120000); "3_evaluasi" = @("evaluasi", 2000, 120000);
    "4_dendrogram" = @("dendrogram", 1400, 60000); "5_profil" = @("profil", 1800, 100000); "6_tam" = @("tam", 1600, 90000);
    "7_hasil" = @("hasil", 1300, 90000); "8_tentang" = @("tentang", 1600, 90000)
}
foreach ($name in $pages.Keys) {
    if ($Only.Count -and $Only -notcontains $name) { continue }
    $path, $height, $minBytes = $pages[$name]
    $file = Join-Path $out "$name.png"
    # Chrome headless kadang memotret sebelum Streamlit selesai menggambar, jadi gambar yang terlalu kecil diulang.
    for ($i = 1; $i -le 4; $i++) {
        Remove-Item $file -ErrorAction SilentlyContinue
        $userData = Join-Path $env:TEMP ('chrome-shot-' + (Get-Random))
        Start-Process -FilePath $Chrome -Wait -ArgumentList @("--headless=new", "--disable-gpu", "--hide-scrollbars",
            "--window-size=1440,$height", "--virtual-time-budget=90000", "--user-data-dir=$userData",
            "--screenshot=`"$file`"", "$Base/$path")
        # Profil Chrome sementara berukuran puluhan MB; hapus agar folder TEMP tidak penuh.
        Remove-Item $userData -Recurse -Force -ErrorAction SilentlyContinue
        if ((Test-Path $file) -and (Get-Item $file).Length -ge $minBytes) { break }
    }
    Write-Output "$name -> $((Get-Item $file).Length) byte, percobaan $i"
}
