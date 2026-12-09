# ─────────────────────────────────────────────────────────────────────────────
# India Transition Lab — Full Stack Launcher
# Starts all 5 sector backends + unified frontend
#
#   Steel      port 8000   D:\niti\steel-transition-model\webapp\main.py
#   Cement     port 8001   D:\niti\sector-backends\cement_backend_v3.py
#   Aluminium  port 8002   D:\niti\sector-backends\aluminium_backend_v3.py
#   Textile    port 8003   D:\niti\sector-backends\textile_backend_v3.py
#   Fertiliser port 8004   D:\niti\sector-backends\fertiliser_backend_v3.py
#   Frontend   port 3010   D:\niti\unified-frontend  (Next.js)
#
# Usage:  .\start.ps1
# Stop:   Close the terminal or Ctrl+C in each window
# ─────────────────────────────────────────────────────────────────────────────

$ErrorActionPreference = "Stop"

function Kill-Port($port) {
    $conn = Get-NetTCPConnection -LocalPort $port -ErrorAction SilentlyContinue | Select-Object -First 1
    if ($conn) {
        Write-Host "  Killing stale process on port $port (PID $($conn.OwningProcess))..."
        Stop-Process -Id $conn.OwningProcess -Force -ErrorAction SilentlyContinue
        Start-Sleep -Milliseconds 800
    }
}

function Start-Backend($label, $port, $workDir, $script) {
    Write-Host "[$label] Starting on port $port..." -ForegroundColor Cyan
    Kill-Port $port
    Start-Process powershell -ArgumentList "-NoExit", "-Command", "Set-Location '$workDir'; python '$script'" `
        -WindowStyle Normal
    Start-Sleep -Seconds 2
}

Write-Host ""
Write-Host "  India Transition Lab — Starting all services" -ForegroundColor Yellow
Write-Host "  ─────────────────────────────────────────────" -ForegroundColor DarkGray
Write-Host ""

# ── Backends ──────────────────────────────────────────────────────────────────
Start-Backend "Steel      8000" 8000 `
    "D:\niti\steel-transition-model\webapp" `
    "D:\niti\steel-transition-model\webapp\main.py"

Start-Backend "Cement     8001" 8001 `
    "D:\niti\sector-backends" `
    "D:\niti\sector-backends\cement_backend_v3.py"

Start-Backend "Aluminium  8002" 8002 `
    "D:\niti\sector-backends" `
    "D:\niti\sector-backends\aluminium_backend_v3.py"

Start-Backend "Textile    8003" 8003 `
    "D:\niti\sector-backends" `
    "D:\niti\sector-backends\textile_backend_v3.py"

Start-Backend "Fertiliser 8004" 8004 `
    "D:\niti\sector-backends" `
    "D:\niti\sector-backends\fertiliser_backend_v3.py"

# ── Frontend ──────────────────────────────────────────────────────────────────
Write-Host "[Frontend  3010] Starting Next.js dev server..." -ForegroundColor Cyan
Kill-Port 3010
Start-Process powershell -ArgumentList "-NoExit", "-Command", "Set-Location 'D:\niti\unified-frontend'; npm run dev" `
    -WindowStyle Normal

Start-Sleep -Seconds 5

# ── Health check ──────────────────────────────────────────────────────────────
Write-Host ""
Write-Host "  Health check..." -ForegroundColor Yellow
$checks = @(
    @{label="Steel      8000"; url="http://localhost:8000/health"},
    @{label="Cement     8001"; url="http://localhost:8001/health"},
    @{label="Aluminium  8002"; url="http://localhost:8002/health"},
    @{label="Textile    8003"; url="http://localhost:8003/health"},
    @{label="Fertiliser 8004"; url="http://localhost:8004/health"},
    @{label="Frontend   3010"; url="http://localhost:3010"}
)

foreach ($c in $checks) {
    try {
        $r = Invoke-WebRequest -Uri $c.url -TimeoutSec 5 -UseBasicParsing -ErrorAction Stop
        Write-Host "  ✓ $($c.label)" -ForegroundColor Green
    } catch {
        Write-Host "  ✗ $($c.label)  (still starting up — check the window)" -ForegroundColor Red
    }
}

Write-Host ""
Write-Host "  App: http://localhost:3010" -ForegroundColor Yellow
Write-Host ""
