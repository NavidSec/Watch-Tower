import os
from pathlib import Path

BASE_DIR = Path(os.environ.get("WATCH_DIR", Path(__file__).resolve().parent))


def config():
    token = os.environ.get("TELEGRAM_BOT_TOKEN", "")
    return {
        'WATCH_DIR': str(BASE_DIR),
        'TELEGRAM_BOT_URL': (
            f'https://api.telegram.org/bot{token}/sendMessage' if token else ''
        ),
        'STATIC_WORDLIST': str(BASE_DIR / "ns/wordlist/final_static.txt"),
        'DYNAMIC_WORDLIST': str(BASE_DIR / "ns/wordlist/final_dynamic.txt"),
        'CDN': str(BASE_DIR / "ns/cdn.json"),
        'RESOLVERS': str(BASE_DIR / "ns/wordlist/resolvers.txt"),
    }
