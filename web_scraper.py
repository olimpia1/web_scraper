import requests
import os
import string
from bs4 import BeautifulSoup

url = "https://www.nature.com/nature/articles?sort=PubDate&year=2020&page="
main_link = 'https://www.nature.com/nature'
number_of_pages = int(input())
type_of_article = input()

for i in range(1, number_of_pages+1):
    new_dir = f'Page_{i}'
    os.mkdir(new_dir)
    os.chdir(new_dir)
    response = requests.get(url + f'{i}')
    soup = BeautifulSoup(response.text, 'html.parser')
    articles = soup.find_all('article')
    for article in articles:
        art_type = article.find('span', {"data-test": "article.type"})
        if art_type.get_text() == type_of_article:
            link_to_follow = article.find('a', {"data-track-action": "view article"}).get('href')
            link_to = main_link + link_to_follow
            next_page = requests.get(link_to)
            soup_to = BeautifulSoup(next_page.text, 'html.parser')
            article_body = soup_to.find('p', {"class": "article__teaser"})
            article_content = article_body.get_text()
            article_title = soup_to.find('h1', {"class": "c-article-magazine-title"}).get_text()
            file_title = ''.join(ch for ch in article_title if ch not in string.punctuation).replace(' ', '_').replace("’",
                                                                                                                  '')


            with open(f'{file_title}.txt', 'wb') as f:
                f.write(article_content.encode('utf-8'))
    os.chdir("..")
