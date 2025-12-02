import os
import pathlib

import requests

def main():
    url = os.environ["OUTLOOK_ICS_URL"]
    resp = requests.get(url, timeout=30)
    resp.raise_for_status()
    text = resp.text

    # Normalize the problematic TZID strings
    text = text.replace("TZID:Eastern Standard Time", "TZID:US Eastern Standard Time")
    text = text.replace("TZID=Eastern Standard Time", "TZID=US Eastern Standard Time")

    # Optional, in case Outlook ever sets this:
    text = text.replace("X-WR-TIMEZONE:Eastern Standard Time",
                        "X-WR-TIMEZONE:US Eastern Standard Time")

    out_dir = pathlib.Path("public")
    out_dir.mkdir(exist_ok=True)
    (out_dir / "calendar.ics").write_text(text, encoding="utf-8")

if __name__ == "__main__":
    main()
