"""HTML email template for the news digest."""

from html import escape
from typing import Iterable, Sequence


def _build_keyword_section(keyword_matches) -> str:
    """Render the highlighted keyword-alerts block, in this template's style.

    keyword_matches is a list of (article, [matched keywords]) pairs, as
    returned by utils.helper.match_keywords. Each article row is
    [heading, published_time, link, scraped_at].
    Returns "" when there is nothing to show.
    """
    matches = list(keyword_matches or [])
    if not matches:
        return ""

    matched_words = sorted({word for _, hits in matches for word in hits})
    words_line = ", ".join(escape(word) for word in matched_words)

    items = []
    for index, (article, hits) in enumerate(matches):
        heading = (
            escape(str(article[0]))
            if len(article) > 0
            else "Untitled headline"
        )

        published_time = (
            escape(str(article[1]))
            if len(article) > 1
            else "N/A"
        )

        link = (
            escape(str(article[2]))
            if len(article) > 2
            else "#"
        )

        words = ", ".join(escape(word) for word in hits)
        # A divider line above every story except the first one.
        divider = "border-top: 1px solid #f6d9a4;" if index > 0 else ""
        items.append(
            f"""
            <div style="padding: 12px 0; {divider}">
                <a href="{link}" style="
                    font-size: 15px;
                    line-height: 1.5;
                    font-weight: 700;
                    color: #292524;
                    text-decoration: none;
                ">{heading}</a>
                <div style="
                    font-size: 12px;
                    color: #78716c;
                    margin-top: 4px;
                ">
                    Matched:
                    <strong style="color: #b45309;">
                        {words}
                    </strong>
                    &nbsp;&nbsp;•&nbsp;&nbsp;
                    {published_time}
                </div>
            </div>
            """
        )

    items_html = "\n".join(items)

    return f"""
                    <!-- ================= KEYWORD ALERTS ================= -->

                    <tr>
                        <td style="padding: 28px 24px 0 24px;">

                            <table
                                role="presentation"
                                width="100%"
                                cellpadding="0"
                                cellspacing="0"
                                border="0"
                                style="
                                    background-color: #fff1d6;
                                    border: 1px solid #f6d9a4;
                                    border-radius: 14px;
                                "
                            >
                                <tr>
                                    <td style="padding: 22px 24px;">

                                        <!-- Small Label -->
                                        <div style="
                                            font-size: 11px;
                                            font-weight: 700;
                                            letter-spacing: 0.12em;
                                            text-transform: uppercase;
                                            color: #b45309;
                                            margin-bottom: 8px;
                                        ">
                                            Keyword alerts
                                        </div>

                                        <!-- Matched keywords -->
                                        <div style="
                                            font-size: 17px;
                                            line-height: 1.5;
                                            font-weight: 700;
                                            color: #292524;
                                            margin-bottom: 6px;
                                        ">
                                            Stories matching: {words_line}
                                        </div>

                                        <div style="
                                            font-size: 13px;
                                            line-height: 1.6;
                                            color: #78716c;
                                            margin-bottom: 6px;
                                        ">
                                            These stories matched your keywords.
                                        </div>

                                        {items_html}

                                    </td>
                                </tr>
                            </table>

                        </td>
                    </tr>
    """


def build_email_html(
    articles: Iterable[Sequence[str]],
    title: str = "Latest News Digest",
    subtitle: str = "Fresh headlines, collected and delivered automatically.",
    keyword_matches=None,
) -> str:
    """Return a clean cream and light-orange HTML email.

    keyword_matches is an optional list of (article, [matched keywords])
    pairs; when given, a highlighted "Keyword alerts" section is rendered
    above the article cards.
    """

    rows = list(articles)
    total_articles = len(rows)

    cards = []

    for index, article in enumerate(rows, start=1):
        heading = (
            escape(str(article[0]))
            if len(article) > 0
            else "Untitled headline"
        )

        published_time = (
            escape(str(article[1]))
            if len(article) > 1
            else "N/A"
        )

        link = (
            escape(str(article[2]))
            if len(article) > 2
            else "#"
        )

        scraped_at = (
            escape(str(article[3]))
            if len(article) > 3
            else "N/A"
        )

        cards.append(
            f"""
            <tr>
                <td style="padding: 0 0 18px 0;">

                    <table
                        role="presentation"
                        width="100%"
                        cellpadding="0"
                        cellspacing="0"
                        border="0"
                        style="
                            background-color: #fffdf8;
                            border: 1px solid #eee5d8;
                            border-radius: 14px;
                        "
                    >
                        <tr>
                            <td style="padding: 22px 24px;">

                                <!-- Article number -->
                                <div style="
                                    font-size: 11px;
                                    font-weight: 700;
                                    letter-spacing: 0.12em;
                                    text-transform: uppercase;
                                    color: #d97706;
                                    margin-bottom: 10px;
                                ">
                                    NEWS {index:02d}
                                </div>

                                <!-- Headline -->
                                <div style="
                                    font-size: 20px;
                                    line-height: 1.4;
                                    font-weight: 700;
                                    color: #292524;
                                    margin-bottom: 14px;
                                ">
                                    {heading}
                                </div>

                                <!-- Metadata -->
                                <div style="
                                    font-size: 13px;
                                    line-height: 1.8;
                                    color: #78716c;
                                    margin-bottom: 18px;
                                ">
                                    <strong style="color: #57534e;">
                                        Published:
                                    </strong>
                                    {published_time}

                                    &nbsp;&nbsp;•&nbsp;&nbsp;

                                    <strong style="color: #57534e;">
                                        Collected:
                                    </strong>
                                    {scraped_at}
                                </div>

                                <!-- Button -->
                                <a
                                    href="{link}"
                                    style="
                                        display: inline-block;
                                        background-color: #f59e0b;
                                        color: #ffffff;
                                        text-decoration: none;
                                        font-size: 13px;
                                        font-weight: 700;
                                        padding: 11px 18px;
                                        border-radius: 7px;
                                    "
                                >
                                    Read Full Story →
                                </a>

                            </td>
                        </tr>
                    </table>

                </td>
            </tr>
            """
        )

    if cards:
        cards_html = "\n".join(cards)
    else:
        cards_html = """
        <tr>
            <td style="padding: 0 0 18px 0;">
                <table
                    role="presentation"
                    width="100%"
                    cellpadding="0"
                    cellspacing="0"
                    border="0"
                    style="
                        background-color: #fffdf8;
                        border: 1px solid #eee5d8;
                        border-radius: 14px;
                    "
                >
                    <tr>
                        <td style="
                            padding: 35px 24px;
                            text-align: center;
                            color: #78716c;
                            font-size: 14px;
                            line-height: 1.7;
                        ">
                            <div style="
                                font-size: 28px;
                                margin-bottom: 10px;
                            ">
                                ✓
                            </div>

                            <strong style="
                                display: block;
                                color: #44403c;
                                font-size: 16px;
                                margin-bottom: 5px;
                            ">
                                No new headlines
                            </strong>

                            No new articles matched the latest filter window.
                        </td>
                    </tr>
                </table>
            </td>
        </tr>
        """

    keyword_html = _build_keyword_section(keyword_matches)

    return f"""<!DOCTYPE html>
<html lang="en">

<head>
    <meta charset="UTF-8">

    <meta
        http-equiv="X-UA-Compatible"
        content="IE=edge"
    >

    <meta
        name="viewport"
        content="width=device-width, initial-scale=1.0"
    >

    <title>{escape(title)}</title>
</head>


<body style="
    margin: 0;
    padding: 0;
    background-color: #f7f1e7;
    font-family: Arial, Helvetica, sans-serif;
    color: #292524;
">

    <!-- Main Background -->
    <table
        role="presentation"
        width="100%"
        cellpadding="0"
        cellspacing="0"
        border="0"
        style="
            background-color: #f7f1e7;
            padding: 35px 15px;
        "
    >

        <tr>
            <td align="center">


                <!-- Main Container -->
                <table
                    role="presentation"
                    width="100%"
                    cellpadding="0"
                    cellspacing="0"
                    border="0"
                    style="
                        max-width: 700px;
                        background-color: #fffaf2;
                        border: 1px solid #eadfce;
                        border-radius: 18px;
                        overflow: hidden;
                    "
                >


                    <!-- ================= HEADER ================= -->

                    <tr>
                        <td style="
                            padding: 38px 36px 32px 36px;
                            background-color: #fffaf2;
                            border-bottom: 1px solid #eee4d6;
                        ">

                            <!-- Top accent -->
                            <div style="
                                width: 42px;
                                height: 4px;
                                background-color: #f59e0b;
                                border-radius: 10px;
                                margin-bottom: 22px;
                            ">
                            </div>


                            <!-- Small Label -->
                            <div style="
                                font-size: 11px;
                                font-weight: 700;
                                letter-spacing: 0.16em;
                                text-transform: uppercase;
                                color: #d97706;
                                margin-bottom: 10px;
                            ">
                                DAILY NEWS DIGEST
                            </div>


                            <!-- Title -->
                            <h1 style="
                                margin: 0;
                                font-size: 32px;
                                line-height: 1.25;
                                font-weight: 800;
                                color: #292524;
                            ">
                                {escape(title)}
                            </h1>


                            <!-- Subtitle -->
                            <p style="
                                margin: 12px 0 0 0;
                                font-size: 15px;
                                line-height: 1.7;
                                color: #78716c;
                            ">
                                {escape(subtitle)}
                            </p>


                            <!-- Article count -->
                            <table
                                role="presentation"
                                cellpadding="0"
                                cellspacing="0"
                                border="0"
                                style="margin-top: 22px;"
                            >
                                <tr>

                                    <td style="
                                        background-color: #fff1d6;
                                        border: 1px solid #f6d9a4;
                                        border-radius: 20px;
                                        padding: 7px 13px;
                                    ">

                                        <span style="
                                            font-size: 12px;
                                            font-weight: 700;
                                            color: #b45309;
                                        ">
                                            {total_articles}
                                            article(s) collected
                                        </span>

                                    </td>

                                </tr>
                            </table>

                        </td>
                    </tr>

                    {keyword_html}

                    <!-- ================= ARTICLES ================= -->

                    <tr>
                        <td style="
                            padding: 28px 24px 10px 24px;
                        ">

                            <table
                                role="presentation"
                                width="100%"
                                cellpadding="0"
                                cellspacing="0"
                                border="0"
                            >

                                {cards_html}

                            </table>

                        </td>
                    </tr>


                    <!-- ================= FOOTER ================= -->

                    <tr>
                        <td style="
                            padding: 18px 36px 32px 36px;
                            border-top: 1px solid #eee4d6;
                            text-align: center;
                        ">

                            <div style="
                                font-size: 12px;
                                line-height: 1.7;
                                color: #a8a29e;
                            ">
                                Automatically collected from your
                                news scraping pipeline.
                            </div>

                            <div style="
                                margin-top: 7px;
                                font-size: 11px;
                                color: #c0b8ae;
                            ">
                                You are receiving this digest because
                                fresh news was detected.
                            </div>

                        </td>
                    </tr>


                </table>


                <!-- Outside footer -->
                <div style="
                    max-width: 700px;
                    padding-top: 16px;
                    text-align: center;
                    font-size: 10px;
                    color: #a8a29e;
                ">
                    News Scraper • Automated Digest
                </div>


            </td>
        </tr>

    </table>

</body>

</html>
"""
