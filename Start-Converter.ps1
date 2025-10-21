# Start-Converter.ps1
# PowerShell helper to start the Django development server for the money_converter project.
# Usage: open PowerShell in the repo root and run: .\Start-Converter.ps1

$projectPath = Join-Path $PSScriptRoot 'money_converter'
if (-Not (Test-Path $projectPath)) {
    Write-Error "Project folder not found: $projectPath"
    exit 1
}

Set-Location -Path $projectPath
Write-Host "Starting Django dev server from: $(Get-Location)"
python manage.py runserver
