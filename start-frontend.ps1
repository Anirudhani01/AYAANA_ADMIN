Write-Host "Starting E-commerce Admin Frontend..." -ForegroundColor Green
Write-Host ""
Set-Location frontend
Write-Host "Installing dependencies..." -ForegroundColor Yellow
npm install
Write-Host ""
Write-Host "Starting development server..." -ForegroundColor Yellow
npm start
Read-Host "Press Enter to continue..."
