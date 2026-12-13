from datetime import datetime, timedelta

from config import MAX_AGE_HOURS


def filter_last_hour(rows):
    cutoff = datetime.now().astimezone() - timedelta(hours=MAX_AGE_HOURS)
    filtered_rows = []

    for row in rows:
        if row == 'N/A':
            continue
        try:
            # Parses: 2026-08-05T13:14:15+05:00
            published_time = datetime.fromisoformat(row[1])

            if published_time >= cutoff:
                filtered_rows.append(row)

        except ValueError:
            continue

    print(f"Filtered rows: {len(filtered_rows)}")
    return filtered_rows
