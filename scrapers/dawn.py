from datetime import datetime, timedelta, timezone
from urllib.parse import urljoin

import re
import time
import requests
from bs4 import BeautifulSoup

from utils.logger import setup_logger
from config import NEWS_URL_DAWN_NEWS
from config import HEADERS
from config import MAX_RETRIES
from config import RETRY_DELAY_SECONDS

logger = setup_logger()

# Dawn's pages use Pakistan time (UTC+05:00). Timestamps read from the
# visible "03 Dec, 2026 11:29am" text carry no offset, so they are read
# as Pakistan time.
PKT = timezone(timedelta(hours=5))

# Visible timestamp text, e.g. "03 Dec, 2026 11:29am".
VISIBLE_TIME_FORMAT = "%d %b, %Y %I:%M%p"


def scrape_dawn() -> list[list[str]]:
    """Scrapes the Dawn news website and returns a list of article rows.

    Each row is `[heading, published_time, link, scraped_at]`, with
    published_time as an ISO timestamp. Rows are newest first.

    Selectors follow Dawn's live markup as of Dec 2026: each story is an
    `<article>` with a plain `<h2>` link and a `<time>` element. The old
    classes (`.story.relative.overflow-hidden.box`, `h2.story__title`,
    `span.timestamp--time`) no longer exist on the site.
    """
    last_error = None
    for attempt in range(1, MAX_RETRIES + 1):
        try:
            response = requests.get(NEWS_URL_DAWN_NEWS, headers=HEADERS, timeout=15)
            response.raise_for_status()
            soup = BeautifulSoup(response.content, "html.parser")
            return extract_news(soup)
        except requests.RequestException as e:
            last_error = e
            logger.warning("Attempt %d/%d failed: %s", attempt, MAX_RETRIES, e)
            if attempt < MAX_RETRIES:
                time.sleep(RETRY_DELAY_SECONDS)
            else:
                raise RuntimeError(f"Failed to fetch {NEWS_URL_DAWN_NEWS} after {MAX_RETRIES} attempts") from last_error


def parse_published_time(time_tag) -> datetime | None:
    """Reads the published time from a `<time>` element, or None.

    Tries, in order: the `datetime` attribute as ISO, the `datetime`
    attribute as visible text ("03 Dec, 2026 11:29am"), then the
    element's own text in both formats. Returns a timezone-aware
    datetime, or None when nothing parses.
    """
    candidates = []
    datetime_attr = (time_tag.get("datetime") or "").strip()
    if datetime_attr:
        candidates.append(datetime_attr)
    text = time_tag.get_text(strip=True)
    if text and text != datetime_attr:
        candidates.append(text)

    for value in candidates:
        parsed = _try_parse_time(value)
        if parsed is not None:
            return parsed
    return None


def _try_parse_time(value: str) -> datetime | None:
    """Parses one timestamp string in either format Dawn uses."""
    # ISO format, e.g. "2026-12-03T11:29:23+05:00" (or with a Z suffix).
    try:
        parsed = datetime.fromisoformat(value.replace("Z", "+00:00"))
        if parsed.tzinfo is None:
            parsed = parsed.replace(tzinfo=PKT)
        return parsed
    except ValueError:
        pass

    # Visible format, e.g. "03 Dec, 2026 11:29am" — Pakistan time.
    try:
        normalised = re.sub(r"\s*([AaPp][Mm])\s*$", lambda m: m.group(1).upper(), value.strip())
        parsed = datetime.strptime(normalised, VISIBLE_TIME_FORMAT)
        return parsed.replace(tzinfo=PKT)
    except ValueError:
        return None


def extract_news(soup: BeautifulSoup) -> list[list[str]]:
    """Extracts news articles from the BeautifulSoup object and returns a list of rows."""
    dated_rows = []
    for article in soup.select("article"):
        heading_link = article.select_one("h2 a")
        if not heading_link:
            continue

        heading = heading_link.get_text(strip=True)
        if not heading:
            continue

        time_tag = article.select_one("time")
        if not time_tag:
            # Branded slots and sidebar items carry no timestamp; skip them.
            continue

        published = parse_published_time(time_tag)
        if published is None:
            continue

        link = heading_link.get("href", "")
        if not link:
            continue
        link = urljoin(NEWS_URL_DAWN_NEWS, link)

        scraped_at = datetime.now().strftime("%Y-%m-%d %H:%M:%S")

        dated_rows.append((published, [heading, published.isoformat(), link, scraped_at]))

    # Newest first: the homepage is not chronological, so sort by time.
    dated_rows.sort(key=lambda item: item[0], reverse=True)
    return [row for _, row in dated_rows]
