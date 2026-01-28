import requests
import csv
from bs4 import BeautifulSoup
from urllib.parse import urljoin

START_URL = "https://en.wikipedia.org/wiki/Main_Page"  # 🔴 CHANGE THIS
TIMEOUT = 10

def check_links():
    response = requests.get(START_URL, timeout=TIMEOUT)
    soup = BeautifulSoup(response.text, "html.parser")

    visited = set()
    broken = []

    for tag in soup.find_all("a", href=True):
        link = urljoin(START_URL, tag["href"])

        if link in visited or link.startswith("mailto:"):
            continue

        visited.add(link)
        try:
            r = requests.head(link, allow_redirects=True, timeout=TIMEOUT)
            if r.status_code >= 400:
                broken.append([link, r.status_code])
        except:
            broken.append([link, "ERROR"])

    return broken


if __name__ == "__main__":
    results = check_links()

    with open("broken_links.csv", "w", newline="") as f:
        writer = csv.writer(f)
        writer.writerow(["URL", "Status"])
        writer.writerows(results)

    print("Broken links found:", len(results))
