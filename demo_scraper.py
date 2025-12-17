#!/usr/bin/env python3
"""
IMDB Top TV Shows Scraper - Demo Mode
Demonstrates scraper functionality with sample data.
"""

from imdb_scraper import IMDBScraper


def generate_demo_data():
    """Generate sample data to demonstrate scraper functionality."""
    demo_data = {
        2025: [
            {
                'rank': 1,
                'title': 'The Bear',
                'year': '2025',
                'rating': '8.9',
                'votes': '125,000',
                'genre': 'Comedy, Drama',
                'description': 'A young chef returns to Chicago to run his family restaurant.',
                'imdb_url': 'https://www.imdb.com/title/tt14452776/'
            },
            {
                'rank': 2,
                'title': 'Shōgun',
                'year': '2025',
                'rating': '8.8',
                'votes': '98,000',
                'genre': 'Drama, History',
                'description': 'An English navigator becomes embroiled in the political conflicts of feudal Japan.',
                'imdb_url': 'https://www.imdb.com/title/tt2788316/'
            },
            {
                'rank': 3,
                'title': 'The Last of Us',
                'year': '2025',
                'rating': '8.7',
                'votes': '210,000',
                'genre': 'Action, Adventure, Drama',
                'description': 'After a global pandemic destroys civilization, a hardened survivor takes charge of a 14-year-old girl.',
                'imdb_url': 'https://www.imdb.com/title/tt3581920/'
            }
        ],
        2024: [
            {
                'rank': 1,
                'title': 'Baby Reindeer',
                'year': '2024',
                'rating': '8.6',
                'votes': '89,000',
                'genre': 'Biography, Drama',
                'description': 'A struggling comedian\'s life is turned upside down when he is stalked.',
                'imdb_url': 'https://www.imdb.com/title/tt18786730/'
            },
            {
                'rank': 2,
                'title': '3 Body Problem',
                'year': '2024',
                'rating': '8.5',
                'votes': '156,000',
                'genre': 'Drama, Mystery, Sci-Fi',
                'description': 'A fateful decision in 1960s China echoes across space and time.',
                'imdb_url': 'https://www.imdb.com/title/tt13016388/'
            },
            {
                'rank': 3,
                'title': 'Fallout',
                'year': '2024',
                'rating': '8.4',
                'votes': '178,000',
                'genre': 'Action, Adventure, Sci-Fi',
                'description': 'In a post-apocalyptic wasteland, a vault dweller seeks her father.',
                'imdb_url': 'https://www.imdb.com/title/tt12637874/'
            }
        ],
        2023: [
            {
                'rank': 1,
                'title': 'The Last of Us',
                'year': '2023',
                'rating': '8.9',
                'votes': '550,000',
                'genre': 'Action, Adventure, Drama',
                'description': 'Joel and Ellie journey across post-apocalyptic America.',
                'imdb_url': 'https://www.imdb.com/title/tt3581920/'
            },
            {
                'rank': 2,
                'title': 'Succession',
                'year': '2018-2023',
                'rating': '8.9',
                'votes': '195,000',
                'genre': 'Drama',
                'description': 'The Roy family is known for controlling the biggest media empire.',
                'imdb_url': 'https://www.imdb.com/title/tt7660850/'
            },
            {
                'rank': 3,
                'title': 'Beef',
                'year': '2023',
                'rating': '8.5',
                'votes': '98,000',
                'genre': 'Comedy, Drama, Thriller',
                'description': 'Two people let a road rage incident burrow into their minds.',
                'imdb_url': 'https://www.imdb.com/title/tt14403178/'
            }
        ],
        2022: [
            {
                'rank': 1,
                'title': 'The Bear',
                'year': '2022',
                'rating': '8.8',
                'votes': '245,000',
                'genre': 'Comedy, Drama',
                'description': 'A young chef returns to Chicago to run his family restaurant.',
                'imdb_url': 'https://www.imdb.com/title/tt14452776/'
            },
            {
                'rank': 2,
                'title': 'House of the Dragon',
                'year': '2022',
                'rating': '8.7',
                'votes': '432,000',
                'genre': 'Action, Adventure, Drama',
                'description': 'The story of the Targaryen civil war.',
                'imdb_url': 'https://www.imdb.com/title/tt11198330/'
            },
            {
                'rank': 3,
                'title': 'Andor',
                'year': '2022',
                'rating': '8.6',
                'votes': '156,000',
                'genre': 'Action, Adventure, Drama',
                'description': 'Prequel series to Star Wars: Rogue One.',
                'imdb_url': 'https://www.imdb.com/title/tt9253284/'
            }
        ]
    }
    return demo_data


def main():
    """Run demo with sample data."""
    print("Running IMDB Scraper Demo with Sample Data")
    print("=" * 80)
    print()

    scraper = IMDBScraper()

    # Generate demo data
    demo_data = generate_demo_data()

    # Save to JSON
    scraper.save_to_json(demo_data, 'imdb_top_shows_demo.json')

    # Generate and save report
    report = scraper.compile_report(demo_data)
    with open('imdb_top_shows_demo_report.txt', 'w', encoding='utf-8') as f:
        f.write(report)
    print("Demo report saved to imdb_top_shows_demo_report.txt")

    # Print summary
    print("\n" + "=" * 80)
    print("SUMMARY")
    print("=" * 80)
    for year, shows in sorted(demo_data.items(), reverse=True):
        print(f"{year}: {len(shows)} shows")
        if shows:
            print(f"  Top show: {shows[0]['title']} (Rating: {shows[0]['rating']})")

    print("\n" + "=" * 80)
    print("Demo completed! Check the generated files:")
    print("  - imdb_top_shows_demo.json")
    print("  - imdb_top_shows_demo_report.txt")
    print("=" * 80)


if __name__ == "__main__":
    main()
