# AGENTS.md

## Project Overview
This repository contains a Douban Movie Spider implementation using PySpider framework, sourced from SpiderBook Chapter 18.

## Recent Changes and Updates

### Initial Release (2018-03-03)
**Commit:** `9bda609` - Add files via upload  
**Author:** wsd0605

#### Features Added
- **Douban Movie Crawler (`main.py`)**: Complete PySpider-based web scraper for Douban movie data
  - Implements custom `Handler` class extending `BaseHandler`
  - Automated crawling schedule (every 24 hours)
  - Multi-level crawling: index → list → detail pages
  - MongoDB integration via `MongoStore` class
  - Extracts comprehensive movie information:
    - Title, release year, director
    - Cast members (actors)
    - Genres
    - User ratings

- **Configuration Management**:
  - Custom User-Agent headers for web requests
  - Certificate validation disabled for Douban access
  - Age-based cache configuration (10 days for index pages)
  - Priority-based crawling (detail pages prioritized)

- **Data Storage**:
  - MongoDB integration for persistent storage
  - Automatic insertion of crawled movie data
  - Database: `douban`, Collection: `movies`

- **Supporting Files**:
  - `.gitignore`: Standard Python gitignore configuration
  - `__init__.py`: Package initialization
  - `t.py`: Python test/example file with function demonstration

#### Technical Stack
- **Framework**: PySpider
- **Database**: MongoDB (via PyMongo)
- **Web Scraping**: PyQuery for HTML parsing
- **Target Site**: Douban Movie (movie.doubanMovie.com)

#### Architecture
- Event-driven crawler with callback-based navigation
- Three-tier crawling strategy:
  1. `index_page`: Extracts category tags
  2. `list_page`: Navigates movie lists with pagination support
  3. `detail_page`: Extracts detailed movie information

---

## Project Status
Active development repository for educational purposes, demonstrating web scraping patterns and MongoDB integration with PySpider framework.

## Notes
- Repository established in 2018 as educational material
- Based on SpiderBook Chapter 18 content
- Implements best practices for web scraping with rate limiting and user-agent spoofing
