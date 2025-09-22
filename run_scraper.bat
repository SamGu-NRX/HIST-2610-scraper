@echo off

echo Starting American Yawp Textbook Scraper...
echo.

REM Check if virtual environment exists
if not exist "scraper_env" (
    echo Virtual environment not found. Please run setup.bat first.
    pause
    exit /b 1
)

REM Activate virtual environment
call scraper_env\Scripts\activate.bat

REM Run the scraper
python src\textbook_scraper.py %*

echo.
echo Scraping completed! Check the output directory for results.
pause
