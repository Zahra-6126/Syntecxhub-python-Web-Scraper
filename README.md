# News Headlines Scraper GUI

## Overview
This is a Python-based GUI application that scrapes live news headlines from multiple websites and displays them in a user-friendly interface.

## Features

- Scrape headlines from:
  - CNN
  - Dawn
  - Geo News
  - ARY News
  - Al Jazeera

- Keyword filtering
- Clickable headlines (open in browser)
- Save results to CSV file
- Logging system for tracking activity
- Clean and responsive GUI


## Technologies Used

- Python
- Tkinter (GUI)
- BeautifulSoup (HTML parsing)
- Requests (HTTP requests)
- CSV (data storage)
- Logging (debugging & tracking)


## Folder Structure

news_scraper_gui/
│
├── scraper_gui.py
├── data/
│   └── headlines.csv
├── logs/
│   └── scraper.log
├── README.md


## How to Run

1. Install required libraries:
   pip install requests beautifulsoup4

2. Run the program:
   python scraper_gui.py


## How It Works

1. User selects a news source
2. (Optional) enters a keyword
3. Clicks "Scrape Headlines"
4. Headlines are fetched and displayed
5. User can:
   - Double-click to open article
   - Save data to CSV
   - Refresh table


##  Logging System

- All actions are stored in:
  logs/scraper.log

- Tracks:
  - Scraping activity
  - Errors
  - File saving
  - User actions


## Limitations

- Some websites may block scraping
- HTML structure changes may break scraping


## Future Improvements

- Add News APIs (more reliable)
- Add images/thumbnails
- Dark/Light theme toggle
- Search history feature
- Export to Excel/PDF


##  Author

Zahra Bilal  
BCS Student | Python Developer | Syntecxhub Interns


## Conclusion

This project demonstrates practical use of:
- GUI development
- Web scraping
- File handling
- Logging systems

It is designed to simulate a real-world mini dashboard application.