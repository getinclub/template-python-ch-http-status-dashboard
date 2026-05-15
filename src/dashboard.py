def check_endpoints(urls: list[str], fetch) -> dict[str, int]:
    """Return status codes per URL using injected fetch(url)->status."""
    raise NotImplementedError

def should_alert(history: list[int]) -> bool:
    """True if last 3 statuses are all non-2xx."""
    raise NotImplementedError
