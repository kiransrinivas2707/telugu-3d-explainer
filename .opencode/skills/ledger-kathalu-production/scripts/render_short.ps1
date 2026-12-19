param(
  [string]$Slug = "",
  [string]$Quality = "looks"
)

$repo = "C:\Users\likhil\Documents\business-lekka"
if (-not $Slug) {
  $dirs = Get-ChildItem "$repo\episodes" -Directory | Sort-Object Name
  Write-Host "Available episodes:" -ForegroundColor Cyan
  $dirs | ForEach-Object { Write-Host "  $($_.Name)" }
  throw "Pass -Slug, e.g. -Slug 001-nirma-trailer"
}

$episode = Join-Path "$repo\episodes" $Slug
if (-not (Test-Path $episode)) { throw "Episode not found: $episode" }

$env:Path = "$env:LOCALAPPDATA\Programs\PortableGit\cmd;$env:LOCALAPPDATA\Programs\nodejs-portable;$env:LOCALAPPDATA\Programs\ffmpeg-portable\bin;$env:Path"
$npx = "$env:LOCALAPPDATA\Programs\nodejs-portable\npx.cmd"
$out = Join-Path $episode "renders\$Slug-final.mp4"

Set-Location $episode
Write-Host "Rendering $out ..." -ForegroundColor Cyan
& $npx hyperframes render --quality $Quality --low-memory-mode --workers 1 -o $out
if ($LASTEXITCODE -ne 0) { exit $LASTEXITCODE }

$download = Join-Path $env:USERPROFILE "Downloads\$Slug-final.mp4"
Copy-Item $out $download -Force
Write-Host "Copied to $download" -ForegroundColor Green

& "$env:LOCALAPPDATA\Programs\ffmpeg-portable\bin\ffprobe.exe" -v error `
  -show_entries format=duration,size `
  -show_entries stream=codec_name,width,height,r_frame_rate,channels `
  -of default=noprint_wrappers=1 $out
