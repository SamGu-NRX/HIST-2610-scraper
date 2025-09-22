#!/bin/bash

echo "Starting American Yawp Textbook Scraper..."
echo ""

# Check if virtual environment exists
if [ ! -d "scraper_env" ]; then
    echo "Virtual environment not found. Please run setup.sh first."
    exit 1
fi

# Activate virtual environment
source scraper_env/bin/activate

# Run the scraper
python3 src/textbook_scraper.py "$@"

echo ""
echo "Scraping completed! Check the output directory for results."
