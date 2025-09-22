@echo off

echo Setting up American Yawp Textbook Scraper...

REM Check if Python is installed
python --version >nul 2>&1
if %errorlevel% neq 0 (
    echo Error: Python is not installed. Please install Python first.
    pause
    exit /b 1
)

REM Create virtual environment
echo Creating virtual environment...
python -m venv scraper_env

REM Activate virtual environment
echo Activating virtual environment...
call scraper_env\Scripts\activate.bat

REM Install requirements
echo Installing requirements...
pip install -r requirements.txt

REM Create output directory
echo Creating output directory...
if not exist "output" mkdir output

echo Setup complete!
echo.
echo To use the scraper:
echo 1. Use the run script: run_scraper.bat
echo 2. Or manually:
echo    - Activate environment: scraper_env\Scripts\activate.bat
echo    - Run scraper: python src\textbook_scraper.py
echo    - Deactivate when done: deactivate

pause
