from __future__ import annotations

from .config import Config


def resolve_links(published: dict, config: Config) -> dict:
    """Збирає всі доступні посилання на епізод.

    Посилання на сам епізод: Transistor і YouTube. Для Spotify, Apple, Amazon і Deezer —
    посилання на шоу з config.platforms (окремі посилання на епізод там з'являються
    із затримкою, і їхні API не дають їх надійно отримати).
    """
    links: dict[str, str] = {}
    if published.get("transistor_url"):
        links["Transistor"] = published["transistor_url"]
    if published.get("youtube_url"):
        links["YouTube"] = published["youtube_url"]
    show_id = config.get("show", "transistor_show_id", default="")
    if show_id:
        links["RSS"] = f"https://feeds.transistor.fm/{show_id}"

    platforms = config.raw.get("platforms", {}) or {}
    for label, key in [
        ("Spotify", "spotify_show"),
        ("Apple Podcasts", "apple_show"),
        ("Amazon Music", "amazon_show"),
        ("Deezer", "deezer"),
    ]:
        if platforms.get(key):
            links[label] = platforms[key]
    return links
