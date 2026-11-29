# IMDb Movie Data Collector & CSV Query Engine

**Python · Requests · Beautiful Soup · CSV**

A Python project combining movie-data collection with a lightweight, file-backed query engine. It explores extracting IMDb Top 250 movie information and organizing records for simple SQL-style queries.

## Highlights
- Web scraping with Requests and Beautiful Soup.
- Movie metadata processing, including titles, release years, ratings, genres, and people.
- Custom CSV storage utilities supporting SQL-inspired `CREATE`, `INSERT`, and `SELECT` operations.
- Multiple scraper implementations retained for comparison.

## Project structure
| Path | Purpose |
| --- | --- |
| `src/imdb_scraper.py` | Main scraping workflow |
| `src/alternate_scraper.py` | Alternative scraping implementation |
| `src/azmayesh.py` | Supporting scraper module |
| `src/csv_database.py` | CSV-backed database functions |
| `src/csv_database_extended.py` | Extended query implementation |

## Getting started
1. Install the Python packages with `python -m pip install -r requirements.txt`.
2. Explore the scraper modules under `src/` and the CSV query implementations.
3. Before fetching live IMDb pages, review the current site layout and access policies, and configure the relevant input/output paths.

## Project context
Developed as a university programming project focused on data collection, parsing, and file-based data management.
