import requests
from bs4 import BeautifulSoup


def get_page(index):
    page = requests.get(
        'https://litguide.press.jhu.edu/cgi-bin/view.cgi', params={"eid": index})
    soup = BeautifulSoup(page.content, features="html.parser")

    mainEl = soup.find('main')
    divs = mainEl.find_all('div')

    for div in divs:
        if div.has_attr('class') and div['class'][0] == 'content':
            with open(f'entries/entry{index}.html', 'w',  encoding='utf-8', errors='ignore') as f:
                f.write(str(div))


for i in range(1, 319):
    get_page(i)
