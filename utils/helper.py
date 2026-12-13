import csv
import re
from pathlib import Path

def remove_duplicates(news):
    """Removes duplicate news articles based on their headings."""
    seen_headings = set()
    unique_news = []
    for article in news:
        heading = article[0]
        if heading not in seen_headings:
            seen_headings.add(heading)
            unique_news.append(article)
    return unique_news


def save_csv(unique_news: list[list[str]], filename: str) -> None:
    """Saves the unique news articles to a CSV file."""
    with open(Path(filename), "w", newline="", encoding="utf-8-sig") as file:
        writer = csv.writer(file)
        writer.writerow(["Heading", "Published Time", "Link", "Scraped At"])
        writer.writerows(unique_news)


def match_keywords(articles, keywords):
    """Finds articles whose headline matches one of the keywords.

    Matching is case-insensitive and whole-word only, so "karachi"
    matches "Karachi" but "AI" does not match "said".
    Returns a list of (article, [matched keywords]) pairs, in the same
    order as the input articles. Articles are matched on the headline
    only (row[0]) because the rows carry no summary field.
    """
    patterns = []
    for keyword in keywords or []:
        keyword = (keyword or "").strip()
        if keyword:
            patterns.append(
                (keyword, re.compile(r"\b" + re.escape(keyword) + r"\b", re.IGNORECASE))
            )
    if not patterns:
        return []

    matched = []
    for article in articles:
        heading = article[0] if article else ""
        hits = [keyword for keyword, pattern in patterns if pattern.search(heading or "")]
        if hits:
            matched.append((article, hits))
    return matched
