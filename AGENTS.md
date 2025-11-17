# AGENTS.md

## Project Overview
This is a Python web scraping project from SpiderBook Chapter 18, focused on crawling Douban Movie data using PySpider framework.

## Recent Updates

### Initial Release (March 3, 2018)
- **Commit:** `9bda609` - Add files via upload

#### Features Added
- **PySpider-based Movie Crawler**: Implemented a comprehensive web crawler for Douban Movie website
  - Automated crawling with 24-hour intervals using PySpider's scheduling system
  - Multi-stage crawling: index page → list page → detail page
  - Priority-based task handling for detail pages

- **Data Extraction**: Scrapes movie information including:
  - Title and release year
  - Director and cast
  - Genre tags
  - User ratings

- **MongoDB Integration**: 
  - Automated data storage via MongoStore class
  - Connection to local MongoDB instance
  - Direct insertion of scraped results into 'douban.movies' collection

- **HTTP Headers Configuration**: 
  - User-Agent spoofing to mimic Firefox browser
  - Proper Accept and Referer headers for request validation
  - SSL certificate validation disabled for compatibility

#### Project Structure
- `main.py` - Main crawler handler with PySpider BaseHandler implementation
- `t.py` - Test/example file with function definition
- `__init__.py` - Package initialization (author: Xaxdus)
- `.gitignore` - Standard Python gitignore configuration

## Technical Stack
- **Framework**: PySpider
- **Database**: MongoDB (pymongo)
- **HTML Parsing**: PyQuery (response.doc)
- **Python Version**: Python 2.x compatible (based on coding style)

## Known Issues
- URL contains typo: `doubanMovie.com` instead of `douban.com`
- `t.py` contains syntax errors (function body wrapped in braces instead of proper indentation)

---

*This document tracks significant changes and improvements to the project. Generated with [Continue](https://continue.dev).*
