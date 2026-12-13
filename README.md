# Dawn News Digest

An hourly news monitoring bot that scrapes [Dawn News](https://www.dawn.com/latest-news), picks out the stories from the last hour, flags the ones matching your keywords, and emails you a clean HTML digest — running **24/7 on GitHub Actions**, with no server and no PC left on.

![Python](https://img.shields.io/badge/Python-3.12-blue)
![GitHub Actions](https://github.com/Mubashir1021/dawn-news-digest/actions/workflows/digest.yml/badge.svg)
![Schedule](https://img.shields.io/badge/runs-hourly%2C%2024%2F7-brightgreen)

## The digest email

![Dawn News Digest email](docs/digest-email.png)

Every hour you get one email: a keyword-alerts card at the top when a story matches, then the latest headlines with their published times and links to the full articles. The subject line names the keywords that matched, so you can spot important news from your inbox without opening the email.

## Features

- **Runs itself, 24/7** — a GitHub Actions schedule starts the bot every hour on GitHub's servers. Nothing to keep switched on, nothing to pay for.
- **Only fresh news** — stories are filtered to a configurable time window (last hour by default), so every digest is news you haven't seen.
- **Keyword alerts** — set your keywords (e.g. `cricket`, `IMF`, `Karachi`) and matching stories are highlighted at the top of the email and named in the subject line.
- **Clean HTML email** — a responsive template with story cards, published times and direct links, sent through Gmail SMTP.
- **Handles the messy parts** — retries on failed requests, skips ad slots with no timestamp, removes duplicate headlines, and sorts newest first.
- **Secrets stay secret** — credentials live in GitHub Secrets and a local `.env`, never in the code.

## How it works

```
GitHub Actions (every hour)
        │
        ▼
scrapers/dawn.py   →  fetches Dawn's latest-news page, extracts
                      headline, published time and link per story
        │
        ▼
utils/parse.py     →  keeps only stories inside the time window
        │
        ▼
utils/helper.py    →  removes duplicates, matches your keywords
        │
        ▼
Template/E-Temp.py →  renders the HTML email
        │
        ▼
utils/email_sender.py → sends it via Gmail SMTP
```

Each run starts on a fresh GitHub runner, does its work, sends the email, and the machine is deleted. The only thing that persists is the email in your inbox and the run log in the Actions tab.

## Tech stack

- **Python 3.12**
- **Requests + BeautifulSoup** — fetching and parsing
- **python-dotenv** — configuration and secrets
- **GitHub Actions** — hourly scheduling and hosting

## Project structure

```
.
├── .github/workflows/digest.yml   # hourly schedule (GitHub Actions)
├── main.py                        # entry point — runs the pipeline
├── config.py                      # settings: keywords, time window
├── scrapers/
│   └── dawn.py                    # Dawn News scraper
├── utils/
│   ├── parse.py                   # time-window filter
│   ├── helper.py                  # dedupe + keyword matching
│   ├── email_sender.py            # Gmail SMTP sender
│   └── logger.py                  # run logging
├── Template/
│   └── E-Temp.py                  # HTML email template
├── requirements.txt
└── .gitignore                     # keeps .env out of the repo
```

## Run it yourself

### On GitHub Actions (24/7)

1. Fork or clone this repo.
2. In **Settings → Secrets and variables → Actions**, add four repository secrets:

   | Secret | Value |
   |---|---|
   | `NEWS_URL_DAWN_NEWS` | `https://www.dawn.com/latest-news` |
   | `EMAIL_SENDER` | your Gmail address |
   | `EMAIL_PASSWORD` | your Gmail **app password** |
   | `EMAIL_RECEIVER` | where the digest should go |

3. Open the **Actions** tab, pick **Dawn News Digest**, and click **Run workflow** to test it now. After that it runs every hour on its own.

### Locally

```bash
git clone https://github.com/Mubashir1021/dawn-news-digest.git
cd dawn-news-digest
python -m venv venv
venv\Scripts\activate        # Windows  (macOS/Linux: source venv/bin/activate)
pip install -r requirements.txt
```

Create a `.env` file in the project root with the same four values as the secrets above, then:

```bash
python main.py
```

## Configuration

Everything you might want to change lives in `config.py`:

- **`KEYWORDS`** — the words that trigger the highlighted alerts section and the subject-line flag. Matching is case-insensitive and whole-word only. Set it to `[]` to turn alerts off.
- **`MAX_AGE_HOURS`** — how far back the digest looks. `1` means only the last hour's stories.

## Notes

- If Dawn publishes nothing inside the window (common in the early morning), no email is sent for that hour — the run log says `No new articles found`.
- Run logs are kept in the repo's **Actions** tab. The CSV files each run creates (`data/headlines.csv`, `data/sent-headlines.csv`) live only for that run and are deleted with the runner, so the repo stays small.
- GitHub may start a scheduled run a few minutes late, and it pauses the schedule after 60 days without repo activity — any small commit turns it back on.

## Built by

**Mubashir** — Python web scraping and automation. I build scrapers and monitoring bots that turn websites into clean data and scheduled email reports.
