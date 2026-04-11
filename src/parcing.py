#!/usr/bin/env python
# coding: utf-8

# In[3]:


import requests
from bs4 import BeautifulSoup as BS 
import pandas as pd
import time
from openpyxl import load_workbook
from openpyxl.styles import Alignment
import sys

sys.path.append('/home/ryaza/Desktop/parcer_pr')


digits = {
    'Zero' : 0,
    'One' : 1,
    'Two' : 2,
    'Three' : 3,
    'Four' : 4,
    'Five' : 5
}


headers = {
    "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64)"
}

session = requests.Session()
session.headers.update(headers)

def parcing(pages , max_price , headers):
    for page in range(1 , pages + 1):
        print(f"Parsing page {page}...")
        data = []
        url = f"https://books.toscrape.com/catalogue/page-{page}.html"


        try:
            response = session.get(url, timeout=10)
            response.raise_for_status()
        except requests.exceptions.RequestException:
            print("Connection error")
            continue

            
        soup = BS(response.content , "html.parser")
        products = soup.find_all("article" , class_="product_pod")


        for product in products:
            title = product.h3.a["title"]
        
            price_str = (product.find("p" , class_="price_color").text)[1:]
            price = float(price_str.replace("£" , ""))

            link = product.h3.a["href"]
            full_link = "https://books.toscrape.com/catalogue/" + link


            desc = None
            rate = 0

            if price < max_price:

                product_page = session.get(full_link, timeout=10)
                pr_soup = BS(product_page.content , "html.parser")

                desc_block = pr_soup.find("div", id="product_description")

                if desc_block:
                    desc_tag = desc_block.find_next_sibling("p")
            
                    if desc_tag:
                        desc = (desc_tag.text.strip())
                    
                        cnt = 0
                        for i in desc:
                            cnt += 1
                            if i == ".":
                                break

                        desc = desc[:cnt]

                rate_tag = pr_soup.find("p", class_="star-rating")

                if rate_tag:
                    rate_word = rate_tag["class"][1]
                    rate = digits.get(rate_word, 0)


            data.append({
                "Title" : title,
                "Price(£)" : price,
                "Rating" :f"{rate}/5",
                "Link" : full_link,
                "Description" : desc
            })

    return data

