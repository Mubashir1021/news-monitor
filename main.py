from importlib.util import module_from_spec, spec_from_file_location
from pathlib import Path

from scrapers.dawn import scrape_dawn


from utils.email_sender import send_email
from utils.logger import setup_logger
logger = setup_logger()
from utils.parse import filter_last_hour
from utils.helper import remove_duplicates
from utils.helper import save_csv
from utils.helper import match_keywords
from config import OUTPUT_CSV
from config import SENT_OUTPUT_CSV
from config import KEYWORDS


def render_email_html(articles: list[list[str]], keyword_matches=None) -> str:
    template_path = Path(__file__).resolve().parent / "Template" / "E-Temp.py"
    spec = spec_from_file_location("email_template", template_path)
    if spec is None or spec.loader is None:
        raise RuntimeError(f"Unable to load email template from {template_path}")

    module = module_from_spec(spec)
    spec.loader.exec_module(module)
    return module.build_email_html(articles, keyword_matches=keyword_matches)


def main():
    logger.info("Starting scraper")

    # 1. Scrape news
    dawn_news = scrape_dawn()

    # 2. Combine all news
    # all_news = dawn_news

    # 3. Keep only last hour
    recent_news = filter_last_hour(dawn_news)


    # 4. Remove duplicates
    unique_news = remove_duplicates(recent_news)

    # 4b. Keyword alerts: find stories matching the keywords in config.py
    keyword_matches = match_keywords(unique_news, KEYWORDS)
    if keyword_matches:
        found = sorted({word for _, hits in keyword_matches for word in hits})
        logger.info(
            "Keyword alerts: %d stories matched keywords: %s",
            len(keyword_matches),
            ", ".join(found),
        )


    # 5. If no news, stop
    if not unique_news:
        logger.info("No new articles found.")
        logger.info("Finished")
        return

    # 5. Save to CSV
    
    save_csv(unique_news, OUTPUT_CSV)

    # 6. Create email body (the template renders the highlighted
    # keyword section itself from the matches passed in)
    body = render_email_html(unique_news, keyword_matches)
    subject = "Latest News"
    if keyword_matches:
        matched_words = sorted({word for _, hits in keyword_matches for word in hits})
        subject = "Latest News - keyword alert: " + ", ".join(matched_words)

    # 7. Send email
    try:
        send_email(subject=subject, body=body, subtype="html")
        save_csv(unique_news, SENT_OUTPUT_CSV)
    except Exception as e:
        logger.exception("Failed to send email: %s", e)

    logger.info("Finished")


if __name__ == "__main__":
    main()
