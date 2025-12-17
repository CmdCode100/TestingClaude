# IMDB Top TV Shows Scraper

A simple Python web scraping tool that fetches top-rated TV shows from IMDB for specified years and compiles them into organized reports.

## Features

- Scrapes top TV shows from IMDB for any year
- Fetches show details including:
  - Title and year
  - Rating and number of votes
  - Genre
  - Description
  - IMDB URL
- Compiles data for multiple years
- Exports results to JSON and text report formats
- Polite scraping with delays between requests

## Installation

1. Install Python dependencies:

```bash
pip install -r requirements.txt
```

## Usage

### Demo Mode

Try the demo with sample data to see how it works:

```bash
python demo_scraper.py
```

This will generate example output files with sample TV show data.

### Basic Usage

Run the scraper with default settings (scrapes 2025, 2024, 2023, 2022):

```bash
python imdb_scraper.py
```

**Note:** Requires internet access to scrape live data from IMDB.

### Custom Usage

You can modify the `main()` function in `imdb_scraper.py` to customize:

```python
# Change years to scrape
years_to_scrape = [2025, 2024, 2023]

# Change number of shows per year (default: 50)
all_data = scraper.scrape_multiple_years(years_to_scrape, limit=100)
```

### Using as a Module

```python
from imdb_scraper import IMDBScraper

scraper = IMDBScraper()

# Scrape a single year
shows_2024 = scraper.scrape_top_shows(2024, limit=50)

# Scrape multiple years
years = [2025, 2024, 2023]
all_shows = scraper.scrape_multiple_years(years, limit=50)

# Save to JSON
scraper.save_to_json(all_shows, 'my_shows.json')

# Generate text report
report = scraper.compile_report(all_shows)
print(report)
```

## Output

The scraper generates two files:

1. **imdb_top_shows.json** - JSON file with structured data
2. **imdb_top_shows_report.txt** - Human-readable text report

### Example JSON Output

```json
{
  "2024": [
    {
      "rank": 1,
      "title": "Show Name",
      "year": "2024",
      "rating": "8.9",
      "votes": "50,000",
      "genre": "Drama, Thriller",
      "description": "Show description...",
      "imdb_url": "https://www.imdb.com/title/tt1234567/"
    }
  ]
}
```

## Notes

- The scraper includes a 2-second delay between requests to be respectful to IMDB's servers
- Only shows with at least 5,000 votes are included for reliability
- Results are sorted by user rating (highest first)

## Requirements

- Python 3.6+
- requests
- beautifulsoup4
- lxml

## Legal Notice

This tool is for educational purposes. Please respect IMDB's Terms of Service and robots.txt when using this scraper. Consider using the official IMDB API for production applications.
