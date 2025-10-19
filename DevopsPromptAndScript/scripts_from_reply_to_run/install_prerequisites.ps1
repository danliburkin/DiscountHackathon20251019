# install_prerequisites.ps1
# Complete setup script for Recon-AI prerequisites on fresh Windows 11
# Run as Administrator for system-wide installation

#Requires -RunAsAdministrator

Write-Host "========================================" -ForegroundColor Cyan
Write-Host "  Recon-AI Prerequisites Installer" -ForegroundColor Cyan
Write-Host "  Windows 11 - PowerShell" -ForegroundColor Cyan
Write-Host "========================================`n" -ForegroundColor Cyan

$ErrorActionPreference = "Stop"

# Create temp directory for downloads
$tempDir = "$env:TEMP\recon-ai-setup"
New-Item -ItemType Directory -Force -Path $tempDir | Out-Null

# ---------------------------------------------
# 1. Install Python 3.11.9
# ---------------------------------------------
Write-Host "[1/4] Checking Python..." -ForegroundColor Yellow

$pythonInstalled = $false
try {
    $pythonVersion = & python --version 2>&1
    if ($pythonVersion -match "Python 3\.1[1-9]") {
        Write-Host "✓ Python already installed: $pythonVersion" -ForegroundColor Green
        $pythonInstalled = $true
    }
} catch {
    Write-Host "Python not found or version too old" -ForegroundColor Gray
}

if (-not $pythonInstalled) {
    Write-Host "Downloading Python 3.11.9..." -ForegroundColor Cyan
    $pythonUrl = "https://www.python.org/ftp/python/3.11.9/python-3.11.9-amd64.exe"
    $pythonInstaller = "$tempDir\python-installer.exe"
    
    Invoke-WebRequest -Uri $pythonUrl -OutFile $pythonInstaller -UseBasicParsing
    
    Write-Host "Installing Python 3.11.9..." -ForegroundColor Cyan
    Start-Process -FilePath $pythonInstaller -ArgumentList "/quiet", "InstallAllUsers=1", "PrependPath=1", "Include_pip=1" -Wait
    
    # Refresh environment
    $env:Path = [System.Environment]::GetEnvironmentVariable("Path","Machine") + ";" + [System.Environment]::GetEnvironmentVariable("Path","User")
    
    Write-Host "✓ Python 3.11.9 installed" -ForegroundColor Green
}

# ---------------------------------------------
# 2. Install Node.js 20.x LTS
# ---------------------------------------------
Write-Host "`n[2/4] Checking Node.js..." -ForegroundColor Yellow

$nodeInstalled = $false
try {
    $nodeVersion = & node --version 2>&1
    if ($nodeVersion -match "v[2-9][0-9]") {
        Write-Host "✓ Node.js already installed: $nodeVersion" -ForegroundColor Green
        $nodeInstalled = $true
    }
} catch {
    Write-Host "Node.js not found" -ForegroundColor Gray
}

if (-not $nodeInstalled) {
    Write-Host "Downloading Node.js 20.18.0 LTS..." -ForegroundColor Cyan
    $nodeUrl = "https://nodejs.org/dist/v20.18.0/node-v20.18.0-x64.msi"
    $nodeInstaller = "$tempDir\node-installer.msi"
    
    Invoke-WebRequest -Uri $nodeUrl -OutFile $nodeInstaller -UseBasicParsing
    
    Write-Host "Installing Node.js 20.18.0..." -ForegroundColor Cyan
    Start-Process msiexec.exe -ArgumentList "/i", $nodeInstaller, "/quiet", "/norestart" -Wait
    
    # Refresh environment
    $env:Path = [System.Environment]::GetEnvironmentVariable("Path","Machine") + ";" + [System.Environment]::GetEnvironmentVariable("Path","User")
    
    Write-Host "✓ Node.js 20.18.0 installed" -ForegroundColor Green
}

# ---------------------------------------------
# 3. Install SQLite
# ---------------------------------------------
Write-Host "`n[3/4] Checking SQLite..." -ForegroundColor Yellow

$sqliteInstalled = $false
$sqliteDir = "C:\sqlite"

try {
    $sqliteVersion = & sqlite3 --version 2>&1
    Write-Host "✓ SQLite already installed: $sqliteVersion" -ForegroundColor Green
    $sqliteInstalled = $true
} catch {
    Write-Host "SQLite not found" -ForegroundColor Gray
}

if (-not $sqliteInstalled) {
    Write-Host "Downloading SQLite tools..." -ForegroundColor Cyan
    
    # Create SQLite directory
    New-Item -ItemType Directory -Force -Path $sqliteDir | Out-Null
    
    # Download precompiled binaries
    $sqliteUrl = "https://www.sqlite.org/2024/sqlite-tools-win-x64-3450000.zip"
    $sqliteZip = "$tempDir\sqlite-tools.zip"
    
    Invoke-WebRequest -Uri $sqliteUrl -OutFile $sqliteZip -UseBasicParsing
    
    Write-Host "Installing SQLite..." -ForegroundColor Cyan
    Expand-Archive -Path $sqliteZip -DestinationPath "$tempDir\sqlite-extract" -Force
    
    # Copy executables
    Get-ChildItem "$tempDir\sqlite-extract\sqlite-tools-*\*.exe" | Copy-Item -Destination $sqliteDir -Force
    
    # Add to system PATH
    $currentPath = [Environment]::GetEnvironmentVariable("Path", "Machine")
    if ($currentPath -notlike "*$sqliteDir*") {
        [Environment]::SetEnvironmentVariable("Path", "$currentPath;$sqliteDir", "Machine")
    }
    
    # Refresh environment
    $env:Path = [System.Environment]::GetEnvironmentVariable("Path","Machine") + ";" + [System.Environment]::GetEnvironmentVariable("Path","User")
    
    Write-Host "✓ SQLite installed to $sqliteDir" -ForegroundColor Green
}

# ---------------------------------------------
# 4. Verify All Installations
# ---------------------------------------------
Write-Host "`n[4/4] Verifying installations..." -ForegroundColor Yellow

Write-Host "`nRunning verification checks..." -ForegroundColor Cyan

# Refresh PATH one more time
$env:Path = [System.Environment]::GetEnvironmentVariable("Path","Machine") + ";" + [System.Environment]::GetEnvironmentVariable("Path","User")

$allGood = $true

# Check Python
try {
    $pyVer = & python --version 2>&1
    Write-Host "✓ Python: $pyVer" -ForegroundColor Green
} catch {
    Write-Host "✗ Python: NOT FOUND" -ForegroundColor Red
    $allGood = $false
}

# Check pip
try {
    $pipVer = & pip --version 2>&1
    Write-Host "✓ pip: installed" -ForegroundColor Green
} catch {
    Write-Host "✗ pip: NOT FOUND" -ForegroundColor Red
    $allGood = $false
}

# Check Node
try {
    $nodeVer = & node --version 2>&1
    Write-Host "✓ Node.js: $nodeVer" -ForegroundColor Green
} catch {
    Write-Host "✗ Node.js: NOT FOUND" -ForegroundColor Red
    $allGood = $false
}

# Check npm
try {
    $npmVer = & npm --version 2>&1
    Write-Host "✓ npm: $npmVer" -ForegroundColor Green
} catch {
    Write-Host "✗ npm: NOT FOUND" -ForegroundColor Red
    $allGood = $false
}

# Check SQLite
try {
    $sqliteVer = & sqlite3 --version 2>&1
    Write-Host "✓ SQLite: $sqliteVer" -ForegroundColor Green
} catch {
    Write-Host "⚠ SQLite CLI: NOT FOUND (Python has built-in sqlite3)" -ForegroundColor Yellow
}

# ---------------------------------------------
# Cleanup and Summary
# ---------------------------------------------
Write-Host "`nCleaning up temporary files..." -ForegroundColor Gray
Remove-Item -Path $tempDir -Recurse -Force -ErrorAction SilentlyContinue

Write-Host "`n========================================" -ForegroundColor Cyan
if ($allGood) {
    Write-Host "✓ ALL PREREQUISITES INSTALLED" -ForegroundColor Green
    Write-Host "========================================`n" -ForegroundColor Cyan
    Write-Host "Next steps:" -ForegroundColor Yellow
    Write-Host "1. CLOSE this PowerShell window" -ForegroundColor White
    Write-Host "2. OPEN a NEW PowerShell window (to refresh PATH)" -ForegroundColor White
    Write-Host "3. Run: python check_env.py" -ForegroundColor White
    Write-Host "4. Proceed with Recon-AI setup`n" -ForegroundColor White
} else {
    Write-Host "⚠ SOME INSTALLATIONS FAILED" -ForegroundColor Yellow
    Write-Host "========================================`n" -ForegroundColor Cyan
    Write-Host "Please close PowerShell and open a NEW window," -ForegroundColor White
    Write-Host "then re-run this script.`n" -ForegroundColor White
}

Write-Host "Installation log completed at: $(Get-Date)" -ForegroundColor Gray