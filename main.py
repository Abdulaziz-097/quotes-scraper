import csv
import json

import requests
from bs4 import BeautifulSoup
from urllib.parse import urljoin

URL = "https://quotes.toscrape.com/"
HOST = "https://quotes.toscrape.com"

def get_soup(url):
    response = requests.get(url)
    print(response.status_code)
    soup = BeautifulSoup(response.content, 'html.parser')
    return soup

def get_quotes(url):
    quotes = []
    while True:
        soup = get_soup(url)
        quotes_cards = soup.find_all('div', class_='quote')
        for quote in quotes_cards:
            title = quote.find('span', class_='text').text
            print(f"Quote: {title}")
            author = quote.find('small', class_='author').text
            print(f"Author: {author}")
            tags = quote.find_all('a', class_='tag')
            tag_list = []
            for tag in tags:
                tag_list.append(tag.text)
            tags = ', '.join(tag_list)
            print(f"Tags: {tags}")
            quotes.append(
                     {
                     'title': title,
                     'author': author,
                     'tags': tags,
                     'href': url,
                 }
             )
        next_button = soup.find('li', class_='next')
        if next_button:
            a_tag = next_button.find("a")
            href = a_tag["href"]
            url = urljoin(HOST, href)
        else:
            break
    return quotes

quotes = get_quotes(URL)
print(len(quotes))

def save_to_csv(quotes):
    with open('quotes.csv', 'w', newline='', encoding="utf-8") as f:
        writer = csv.DictWriter(f, quotes[0].keys())
        writer.writeheader()
        writer.writerows(quotes)
save_to_csv(quotes)

def save_to_json(quotes):
    with open('quotes.json', 'w', encoding="utf-8") as f:
        json.dump(quotes, f, ensure_ascii=False, indent=4)
save_to_json(quotes)