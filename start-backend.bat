@echo off
echo Starting E-commerce Admin Backend...
echo.
cd backend
echo Installing dependencies...
pip install -r requirements.txt
echo.
echo Starting server...
python start.py
pause
