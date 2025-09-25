import feedparser

# ====== BBC RSS Feeds ======
RSS_FEEDS = {
    "Top Stories": "http://feeds.bbci.co.uk/news/rss.xml",
    "World": "http://feeds.bbci.co.uk/news/world/rss.xml",
    "Technology": "http://feeds.bbci.co.uk/news/technology/rss.xml",
    "Health": "http://feeds.bbci.co.uk/news/health/rss.xml",
    "Science": "http://feeds.bbci.co.uk/news/science_and_environment/rss.xml"
}

# Set to store unique headlines
unique_headlines = set()

# Output file
output_file = "headlines.txt"

with open(output_file, "w", encoding="utf-8") as file:
    for section, url in RSS_FEEDS.items():
        feed = feedparser.parse(url)
        file.write(f"=== {section} ===\n")
        for i, entry in enumerate(feed.entries, start=1):
            title = entry.title.strip()
            if title and title not in unique_headlines:
                unique_headlines.add(title)
                file.write(f"{i}. {title}\n")
        file.write("\n")

print(f"Scraped {len(unique_headlines)} unique headlines from BBC RSS feeds.")
print(f"Saved all headlines to {output_file}")
