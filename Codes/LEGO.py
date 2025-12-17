import requests as rqst
from bs4 import BeautifulSoup

if __name__ == '__main__':
    spiderUrl = 'https://www.britannica.com/topic/LEGO'
    requestsStr = rqst.get(url = spiderUrl)
    htmlStr = requestsStr.text
    bfStr = BeautifulSoup(htmlStr, "lxml")
    
    for p in bfStr.find_all("p"):
        print(p.text)
    