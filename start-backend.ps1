Write-Host "Starting E-commerce Admin Backend..." -ForegroundColor Green
Write-Host ""
Set-Location backend
Write-Host "Installing dependencies..." -ForegroundColor Yellow
pip install -r requirements.txt
Write-Host ""
Write-Host "Starting server..." -ForegroundColor Yellow
python start.py
Read-Host "Press Enter to continue..."
