# American Yawp Textbook Scraper

A comprehensive Python script that scrapes content from The American Yawp history textbook, extracting text from the Introduction to Conclusion sections of each chapter and converting it to well-formatted Markdown.

## Features

- Scrapes multiple chapters from The American Yawp textbook
- Extracts content from Introduction to Conclusion sections only
- Converts HTML to clean Markdown format
- Creates timestamped output directories for each run
- Uses actual chapter names for file naming
- Generates both individual chapter files and a combined file
- Creates an index file with chapter information
- Respectful scraping with configurable delays
- Cross-platform setup scripts

## Setup

### Quick Setup

**On macOS/Linux:**

```bash
chmod +x setup.sh
./setup.sh
```

**On Windows:**

```cmd
setup.bat
```

### Manual Setup

1. Create a virtual environment:

```bash
python3 -m venv scraper_env
```

2. Activate the virtual environment:

```bash
# macOS/Linux
source scraper_env/bin/activate

# Windows
scraper_env\Scripts\activate
```

3. Install dependencies:

```bash
pip install -r requirements.txt
```

## Usage

### Basic Usage

**Easy way (recommended):**

```bash
# macOS/Linux
./run_scraper.sh

# Windows
run_scraper.bat
```

**Manual way:**

```bash
# Activate the virtual environment first
source scraper_env/bin/activate  # macOS/Linux
# or
scraper_env\Scripts\activate     # Windows

# Run the scraper
python3 src/textbook_scraper.py
```

### Advanced Usage

```bash
# Using run script with options
./run_scraper.sh --output my_custom_output --delay 3

# Or manually with virtual environment activated
python3 src/textbook_scraper.py --output my_custom_output
python3 src/textbook_scraper.py --urls my_sites.txt
python3 src/textbook_scraper.py --delay 3
python3 src/textbook_scraper.py --output results --delay 1 --urls sites.txt
```

## Output Structure

Each run creates a timestamped directory in the output folder:

```
output/
└── scrape_20241221_143022/
    ├── 1_Indigenous_America.md
    ├── 2_Colliding_Cultures.md
    ├── 3_British_North_America.md
    ├── 4_Colonial_Society.md
    ├── 5_The_American_Revolution.md
    ├── all_chapters_combined.md
    └── chapter_index.md
```

## Project Structure

```
├── src/
│   └── textbook_scraper.py    # Main scraper script
├── sites.txt                  # URLs of chapters to scrape
├── requirements.txt           # Python dependencies
├── setup.sh / setup.bat       # Setup scripts
├── run_scraper.sh / run_scraper.bat  # Easy run scripts
├── .gitignore                 # Git ignore file
└── README.md                  # This file
```

## Configuration

### URLs File Format

The `sites.txt` file should contain one URL per line:

```
https://www.americanyawp.com/text/01-the-new-world/#I_Introduction
https://www.americanyawp.com/text/02-colliding-cultures/#I_Introduction
https://www.americanyawp.com/text/03-british-north-america/#I_Introduction
https://www.americanyawp.com/text/04-colonial-society/#I_Introduction
https://www.americanyawp.com/text/05-the-american-revolution/#I_Introduction
```

### Customizing the Scraper

You can modify the `AmericanYawpScraper` class to:

- Change the delay between requests
- Modify the output directory structure
- Adjust the Markdown formatting
- Add additional content filtering

## Notes

- The scraper is designed to be respectful with a default 2-second delay between requests
- Only content from Introduction to Conclusion sections is extracted
- Primary Sources and Reference Material sections are excluded
- The scraper handles various HTML elements and converts them to appropriate Markdown
- Each run is isolated in its own timestamped directory

## Troubleshooting

### Common Issues

1. **ModuleNotFoundError**: Make sure you've activated the virtual environment and installed requirements
2. **Permission denied**: On macOS/Linux, make sure setup.sh is executable (`chmod +x setup.sh`)
3. **Network errors**: Check your internet connection and try increasing the delay

### Getting Help

If you encounter issues:

1. Check that all dependencies are installed correctly
2. Verify the URLs in sites.txt are accessible
3. Try running with increased delay (`--delay 5`)
4. Check the console output for specific error messages

## License

This project is for educational purposes. Please respect The American Yawp's terms of service and use responsibly.
