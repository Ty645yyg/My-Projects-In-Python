"""Parse and build URLs with Python's standard library."""

from urllib.parse import parse_qs, urlencode, urlparse, urlunparse


def describe_url(url):
    """Return the main components of a URL."""
    parsed = urlparse(url)
    return {
        "scheme": parsed.scheme,
        "host": parsed.netloc,
        "path": parsed.path,
        "query": parse_qs(parsed.query),
        "fragment": parsed.fragment,
    }


def build_search_url(base_url, query, page=1):
    """Build a URL with safely encoded query parameters."""
    parsed = urlparse(base_url)
    params = {"q": query, "page": page}
    return urlunparse(parsed._replace(query=urlencode(params)))


if __name__ == "__main__":
    sample = "https://example.com/search?q=python&page=2#results"
    print(describe_url(sample))
    print(build_search_url("https://example.com/search", "Python basics", 1))
