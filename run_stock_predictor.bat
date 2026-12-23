@echo off
title Stock Price Predictor
cd /d "%~dp0"

echo ========================================
echo       STOCK PRICE PREDICTOR
echo ========================================
echo.

where py >nul 2>nul
if %errorlevel%==0 (
    set PY=py
) else (
    set PY=python
)

echo [1/2] Installing required libraries...
%PY% -m pip install -r requirements.txt
if errorlevel 1 (
    echo.
    echo Installation failed. Check your internet connection and Python installation.
    pause
    exit /b 1
)

echo.
echo [2/2] Running the Stock Price Predictor...
%PY% analysis.py

echo.
echo ========================================
echo Finished. Check holdout.csv, metrics.csv,
echo and holdout.png in this project folder.
echo ========================================
pause
