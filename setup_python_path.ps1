# PowerShell script to add Python to PATH permanently
$pythonDir = "C:\Users\garga\AppData\Local\Programs\Python\Python312"
$scriptsDir = "$pythonDir\Scripts"

# Get current user PATH
$currentPath = [Environment]::GetEnvironmentVariable("Path", "User")

# Check if Python is already in PATH
if ($currentPath -notlike "*$pythonDir*") {
    # Add Python directories to PATH
    $newPath = "$pythonDir;$scriptsDir;$currentPath"
    [Environment]::SetEnvironmentVariable("Path", $newPath, "User")
    Write-Host "Python has been added to PATH permanently." -ForegroundColor Green
    Write-Host "Please restart your terminal for changes to take effect." -ForegroundColor Yellow
} else {
    Write-Host "Python is already in PATH." -ForegroundColor Green
}

# Test Python in current session
$env:PATH = "$pythonDir;$scriptsDir;" + $env:PATH
Write-Host "`nPython version:" -ForegroundColor Cyan
python --version

Write-Host "`nPip version:" -ForegroundColor Cyan
python -m pip --version

