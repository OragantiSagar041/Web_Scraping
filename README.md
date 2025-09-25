# BBC News RSS Feed Scraper

A Python script to extract the latest headlines from various BBC News RSS feeds and save them into a text file.

---

## Features

- Scrapes headlines from multiple BBC News sections, including:
  - Top Stories
  - World
  - Technology
  - Health
  - Science & Environment
- Ensures **unique headlines** are stored.
- Saves all headlines into a structured text file.
- Lightweight and fast using the `feedparser` library.

---

## Prerequisites

- Python 3.x installed on your system
- `feedparser` library

Install `feedparser` using pip if not already installed:

```bash
pip install feedparser
