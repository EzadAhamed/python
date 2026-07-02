import requests
from bs4 import BeautifulSoup

def scraper(url):
    response = requests.get(url, verify=False)

    if response.status_code == 200:
        soup = BeautifulSoup(response.text, "html.parser")

        links = soup.find_all("a")
        print("Link found on the webpage:")

        for l in links:
            text = l.text.strip()
            href = l.get("href")

            if text and href:
                print("Title:", text)
                print("Link:", href)
    else:
        print("Failed to retrieve the webpage. Status code:", response.status_code)

web = input("Enter website URL: ")
scraper(web)