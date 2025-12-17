import requests as rqst
from bs4 import BeautifulSoup

if __name__ == '__main__':
    spiderUrl = 'https://www.britannica.com/topic/LEGO'
    req = rqst.get(url= spiderUrl)
    htmlStr = req.text
    bf = BeautifulSoup(htmlStr, "lxml")
    
    for p in bf.find_all("p"):
        print(p.text)
    
    