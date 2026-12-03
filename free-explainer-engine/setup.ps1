param(
    [switch]$InstallManim
)

$ErrorActionPreference = "Stop"
$Root = Split-Path -Parent $MyInvocation.MyCommand.Path
Set-Location $Root

Write-Host "=== Free Local AI Explainer Video Engine Setup ===" -ForegroundColor Cyan

# 1. Check Python version
$pyVersion = python --version 2>&1
if ($LASTEXITCODE -ne 0) {
    throw "Python 3.10+ is required on PATH."
}
Write-Host "[OK] $pyVersion"

# 2. Check available disk space
try {
    $drive = (Get-Item $Root).PSDrive.Name
    $disk = Get-CimInstance Win32_LogicalDisk -Filter "DeviceID='${drive}:'" -ErrorAction SilentlyContinue
    if ($disk) {
        $freeGb = [math]::Round($disk.FreeSpace / 1GB, 2)
        Write-Host "[OK] Free disk space on ${drive}: ${freeGb} GB"
        if ($freeGb -lt 3) {
            Write-Warning "Low disk space (< 3 GB). Model caching may fail."
        }
    }
} catch {
    Write-Host "[INFO] Disk space check skipped in restricted shell."
}

# 3. Check FFmpeg
$ffmpegVer = ffmpeg -version 2>&1 | Select-Object -First 1
if ($LASTEXITCODE -ne 0) {
    throw "FFmpeg is required on PATH."
}
Write-Host "[OK] $ffmpegVer"

# 4. Create directories
$dirs = @(
    "engine/research",
    "engine/scripting",
    "engine/scene_planner",
    "engine/visuals",
    "engine/voice",
    "engine/music",
    "engine/subtitles",
    "engine/rendering",
    "engine/quality",
    "models/tts",
    "models/image",
    "models/configuration",
    "assets/fonts",
    "assets/soundfonts",
    "assets/transitions",
    "assets/templates",
    "projects",
    "output",
    "config",
    "scripts",
    "tests"
)
foreach ($d in $dirs) {
    New-Item -ItemType Directory -Force -Path $d | Out-Null
}
Write-Host "[OK] Project directories verified."

# 5. Create virtual environment
if (-not (Test-Path ".venv/Scripts/python.exe")) {
    Write-Host "Creating virtual environment in .venv..."
    python -m venv .venv
}
$VenvPy = Join-Path $Root ".venv\Scripts\python.exe"
$VenvPip = Join-Path $Root ".venv\Scripts\pip.exe"

# 6. Install CPU-compatible PyTorch first (optimized for GTX 1650 4GB / CPU fallback)
& $VenvPy -m pip install --upgrade pip
Write-Host "Installing CPU-compatible PyTorch..."
& $VenvPip install torch --index-url https://download.pytorch.org/whl/cpu

# 7. Install Kokoro & core requirements
Write-Host "Installing Kokoro-82M and engine dependencies..."
& $VenvPip install -r requirements.txt

# 8. Optional Manim Community Edition
if ($InstallManim) {
    Write-Host "Installing Manim Community Edition..."
    & $VenvPip install manim
}

# 9. Check eSpeak NG & Blender availability
$espeak = Get-Command espeak-ng -ErrorAction SilentlyContinue
if ($espeak) {
    Write-Host "[OK] eSpeak NG found at $($espeak.Source)"
} else {
    Write-Host "[INFO] eSpeak NG not on PATH (misaki[en] handles English G2P natively; install eSpeak NG only if needed for non-English)."
}

$blender = Get-Command blender -ErrorAction SilentlyContinue
if ($blender) {
    Write-Host "[OK] Blender found at $($blender.Source)"
} else {
    Write-Host "[INFO] Blender not installed (optional; procedural 2D/Manim/Pillow renderer active)."
}

# 10. Verify installation
& $VenvPy -c "import torch, kokoro, soundfile, numpy, PIL; print('[OK] Core imports verified (torch=' + torch.__version__ + ')')"
Write-Host "=== Setup complete! ===" -ForegroundColor Green
