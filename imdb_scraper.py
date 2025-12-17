#!/usr/bin/env python3
"""
IMDB Top TV Shows Scraper
Scrapes top-rated TV shows from IMDB for specified years.
"""

import requests
from bs4 import BeautifulSoup
import json
import time
from typing import List, Dict
from datetime import datetime


class IMDBScraper:
    def __init__(self):
        self.headers = {
            'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/91.0.4472.124 Safari/537.36'
        }
        self.base_url = "https://www.imdb.com/search/title/"

    def scrape_top_shows(self, year: int, limit: int = 50) -> List[Dict]:
        """
        Scrape top TV shows for a given year.

        Args:
            year: The year to scrape shows for
            limit: Maximum number of shows to retrieve (default: 50)

        Returns:
            List of dictionaries containing show information
        """
        print(f"Scraping top TV shows for {year}...")

        params = {
            'title_type': 'tv_series',
            'release_date': f'{year}-01-01,{year}-12-31',
            'sort': 'user_rating,desc',
            'num_votes': '5000,',  # At least 5000 votes for reliability
            'count': limit
        }

        try:
            response = requests.get(self.base_url, params=params, headers=self.headers)
            response.raise_for_status()

            soup = BeautifulSoup(response.content, 'lxml')
            shows = []

            # Find all show containers
            show_items = soup.find_all('div', class_='lister-item')

            for idx, item in enumerate(show_items, 1):
                try:
                    # Extract title
                    title_elem = item.find('h3', class_='lister-item-header')
                    title = title_elem.find('a').text.strip() if title_elem else 'N/A'

                    # Extract year
                    year_elem = title_elem.find('span', class_='lister-item-year') if title_elem else None
                    show_year = year_elem.text.strip('()') if year_elem else 'N/A'

                    # Extract rating
                    rating_elem = item.find('div', class_='inline-block ratings-imdb-rating')
                    rating = rating_elem.find('strong').text if rating_elem else 'N/A'

                    # Extract number of votes
                    votes_elem = item.find('span', attrs={'name': 'nv'})
                    votes = votes_elem.text if votes_elem else 'N/A'

                    # Extract genre
                    genre_elem = item.find('span', class_='genre')
                    genre = genre_elem.text.strip() if genre_elem else 'N/A'

                    # Extract description
                    desc_elem = item.find('p', class_='text-muted')
                    if desc_elem:
                        desc_siblings = desc_elem.find_next_siblings('p')
                        description = desc_siblings[0].text.strip() if desc_siblings else 'N/A'
                    else:
                        description = 'N/A'

                    # Extract IMDB URL
                    imdb_link = title_elem.find('a')['href'] if title_elem and title_elem.find('a') else ''
                    imdb_url = f"https://www.imdb.com{imdb_link}" if imdb_link else 'N/A'

                    show_data = {
                        'rank': idx,
                        'title': title,
                        'year': show_year,
                        'rating': rating,
                        'votes': votes,
                        'genre': genre,
                        'description': description,
                        'imdb_url': imdb_url
                    }

                    shows.append(show_data)

                except Exception as e:
                    print(f"Error parsing show {idx}: {e}")
                    continue

            print(f"Successfully scraped {len(shows)} shows for {year}")
            return shows

        except requests.RequestException as e:
            print(f"Error fetching data for {year}: {e}")
            return []

    def scrape_multiple_years(self, years: List[int], limit: int = 50) -> Dict[int, List[Dict]]:
        """
        Scrape top TV shows for multiple years.

        Args:
            years: List of years to scrape
            limit: Maximum number of shows per year

        Returns:
            Dictionary mapping years to their show lists
        """
        all_shows = {}

        for year in years:
            shows = self.scrape_top_shows(year, limit)
            all_shows[year] = shows

            # Be polite - add delay between requests
            if year != years[-1]:
                time.sleep(2)

        return all_shows

    def save_to_json(self, data: Dict, filename: str):
        """Save scraped data to JSON file."""
        with open(filename, 'w', encoding='utf-8') as f:
            json.dump(data, f, indent=2, ensure_ascii=False)
        print(f"Data saved to {filename}")

    def compile_report(self, data: Dict[int, List[Dict]]) -> str:
        """
        Generate a text report from scraped data.

        Args:
            data: Dictionary of year -> shows

        Returns:
            Formatted text report
        """
        report = []
        report.append("=" * 80)
        report.append("IMDB TOP TV SHOWS REPORT")
        report.append(f"Generated: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
        report.append("=" * 80)
        report.append("")

        for year in sorted(data.keys(), reverse=True):
            shows = data[year]
            report.append(f"\n{'=' * 80}")
            report.append(f"TOP TV SHOWS FOR {year} ({len(shows)} shows)")
            report.append(f"{'=' * 80}\n")

            for show in shows:
                report.append(f"{show['rank']}. {show['title']} ({show['year']})")
                report.append(f"   Rating: {show['rating']} | Votes: {show['votes']}")
                report.append(f"   Genre: {show['genre']}")
                report.append(f"   URL: {show['imdb_url']}")
                if show['description'] != 'N/A':
                    report.append(f"   Description: {show['description']}")
                report.append("")

        return "\n".join(report)


def main():
    """Main function to run the scraper."""
    scraper = IMDBScraper()

    # Define years to scrape
    years_to_scrape = [2025, 2024, 2023, 2022]

    print(f"Starting IMDB TV Shows scraper for years: {years_to_scrape}")
    print("This may take a few moments...\n")

    # Scrape data
    all_data = scraper.scrape_multiple_years(years_to_scrape, limit=50)

    # Save to JSON
    scraper.save_to_json(all_data, 'imdb_top_shows.json')

    # Generate and save report
    report = scraper.compile_report(all_data)
    with open('imdb_top_shows_report.txt', 'w', encoding='utf-8') as f:
        f.write(report)
    print("Report saved to imdb_top_shows_report.txt")

    # Print summary
    print("\n" + "=" * 80)
    print("SUMMARY")
    print("=" * 80)
    for year, shows in sorted(all_data.items(), reverse=True):
        print(f"{year}: {len(shows)} shows scraped")
        if shows:
            print(f"  Top show: {shows[0]['title']} (Rating: {shows[0]['rating']})")


if __name__ == "__main__":
    main()
