#!/bin/bash

echo "Setting up American Yawp Textbook Scraper..."

# Check if Python 3 is installed
if ! command -v python3 &> /dev/null; then
    echo "Error: Python 3 is not installed. Please install Python 3 first."
    exit 1
fi

# Create virtual environment
echo "Creating virtual environment..."
python3 -m venv scraper_env

# Activate virtual environment
echo "Activating virtual environment..."
source scraper_env/bin/activate

# Install requirements
echo "Installing requirements..."
pip install -r requirements.txt

# Create output directory
echo "Creating output directory..."
mkdir -p output

echo "Setup complete!"
echo ""
echo "To use the scraper:"
echo "1. Use the run script: ./run_scraper.sh"
echo "2. Or manually:"
echo "   - Activate environment: source scraper_env/bin/activate"
echo "   - Run scraper: python3 src/textbook_scraper.py"
echo "   - Deactivate when done: deactivate"
