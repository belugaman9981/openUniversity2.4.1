import requests as rqst
from bs4 import BeautifulSoup

if __name__ == '__main__':
    spiderUrl = 'https://www.britannica.com/topic/LEGO'
    req = rqst.get(url= spiderUrl)
    htmlStr = req.text
    bf = BeautifulSoup(htmlStr, '1xml')
    texts = bf.find_all('div', class_='showtxt')
    print(texts)
    replaceStr = texts[0].text.replace('\xa0' * 8, '\n\n')
    print(replaceStr)