"""Fetch and parse HTML content from a website using requests and BeautifulSoup."""

import requests
from bs4 import BeautifulSoup


def fetch_and_parse(url: str) -> None:
    """Fetch the HTML content of *url* and print a summary of the parsed data."""
    response = requests.get(url, timeout=10)
    response.raise_for_status()

    soup = BeautifulSoup(response.text, "html.parser")

    print(f"URL: {url}")
    print(f"Status Code: {response.status_code}")
    print(f"Page Title: {soup.title.string if soup.title else 'N/A'}")

    # Print all headings found on the page
    headings = soup.find_all(["h1", "h2", "h3"])
    print(f"\nHeadings found: {len(headings)}")
    for heading in headings:
        print(f"  [{heading.name}] {heading.get_text(strip=True)}")

    # Print all links found on the page
    links = soup.find_all("a", href=True)
    print(f"\nLinks found: {len(links)}")
    for link in links[:10]:  # limit to first 10 for readability
        print(f"  {link.get_text(strip=True)[:60]} -> {link['href']}")
    if len(links) > 10:
        print(f"  ... and {len(links) - 10} more")


if __name__ == "__main__":
    fetch_and_parse("https://example.com")
