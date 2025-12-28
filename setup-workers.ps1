# Setup and run Locust worker in a loop
# This script creates a folder, sets up a Python virtual environment,
# installs dependencies, and runs Locust worker with automatic restart

$ErrorActionPreference = "Stop"

# 1. Azure login
Write-Host "Logging into Azure..." -ForegroundColor Cyan
az login
Write-Host "Azure login completed" -ForegroundColor Green

# 2. Create folder on Q: disk
$folderPath = "Q:\hosted-agent-stress-test"
Write-Host "Creating folder: $folderPath" -ForegroundColor Cyan

if (-not (Test-Path $folderPath)) {
    New-Item -Path $folderPath -ItemType Directory -Force | Out-Null
    Write-Host "Folder created successfully" -ForegroundColor Green
} else {
    Write-Host "Folder already exists" -ForegroundColor Yellow
}

# 3. Change to the folder
Set-Location $folderPath
Write-Host "Changed to directory: $PWD" -ForegroundColor Cyan

# 4. Create Python virtual environment
$venvPath = Join-Path $folderPath "venv"
if (-not (Test-Path $venvPath)) {
    Write-Host "Creating Python virtual environment..." -ForegroundColor Cyan
    python -m venv venv
    Write-Host "Virtual environment created" -ForegroundColor Green
} else {
    Write-Host "Virtual environment already exists" -ForegroundColor Yellow
}

# 5. Activate venv and install packages
Write-Host "Activating virtual environment and installing packages..." -ForegroundColor Cyan
& "$venvPath\Scripts\Activate.ps1"

# Install required packages
pip install locust azure-identity
Write-Host "Packages installed successfully" -ForegroundColor Green

# 6. Run locust command in an infinite loop with auto-restart
Write-Host "`nStarting Locust worker with auto-restart..." -ForegroundColor Cyan
Write-Host "Press Ctrl+C to stop the script" -ForegroundColor Yellow
Write-Host "----------------------------------------`n" -ForegroundColor Gray

$runCount = 0
while ($true) {
    $runCount++
    $timestamp = Get-Date -Format "yyyy-MM-dd HH:mm:ss"
    Write-Host "[$timestamp] Starting Locust worker (Run #$runCount)..." -ForegroundColor Green
    
    try {
        # Run the locust command
        locust -f - --worker --master-host 10.0.1.249
        
        # If we get here, the process terminated normally
        $timestamp = Get-Date -Format "yyyy-MM-dd HH:mm:ss"
        Write-Host "[$timestamp] Locust worker terminated. Restarting in 5 seconds..." -ForegroundColor Yellow
        Start-Sleep -Seconds 5
    }
    catch {
        # Handle any errors
        $timestamp = Get-Date -Format "yyyy-MM-dd HH:mm:ss"
        Write-Host "[$timestamp] Error occurred: $_" -ForegroundColor Red
        Write-Host "[$timestamp] Restarting in 5 seconds..." -ForegroundColor Yellow
        Start-Sleep -Seconds 5
    }
}
