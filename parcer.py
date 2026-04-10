#!/usr/bin/env python
# coding: utf-8

# In[7]:


import requests
from bs4 import BeautifulSoup as BS 
import pandas as pd
import time
from openpyxl import load_workbook
from openpyxl.styles import Alignment
import argparse

data = []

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
session.trust_env = False  

# parser = argparse.ArgumentParser(description="Parser of books")


# parser.add_argument("--max_price" , type=float , default=50, 
#                     help="Max price")

# parser.add_argument("--pages" , type=int , default=3 , 
#                     help='Amount of pages to inspect')

# args = parser.parse_args(args=[])

# max_price = args.max_price
# pages = args.pages

max_price = 60  #delete later
pages = 1  #delete later 

for page in range(1 , pages + 1):

    url = f"https://books.toscrape.com/catalogue/page-{page}.html"

    response = session.get(url , timeout=10)
    response.raise_for_status()

            
    soup = BS(response.content , "html.parser")
    products = soup.find_all("article" , class_="product_pod")


    for product in products:
        title = product.h3.a["title"]
        
        price_str = (product.find("p" , class_="price_color").text)[1:]
        price = float(price_str.replace("£" , ""))

        link = product.h3.a["href"]
        full_link = "https://books.toscrape.com/catalogue/" + link


        desc = None
        rate = None

        if price < max_price:

            product_page = session.get(full_link, timeout=10)
            pr_soup = BS(product_page.content , "html.parser")

            desc_block = pr_soup.find("div", id="product_description")
            rate_block = pr_soup.find("p" , class_="star-rating")["class"]

        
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

            if rate_block:
                rate_word = rate_block[1]
                rate = digits.get(rate_word , 0)


        data.append({
            "Title" : title,
            "Price(£)" : price,
            "Rating" :f"{rate}/5",
            "Link" : full_link,
            "Description" : desc
        })


print("Saving file...")


df = pd.DataFrame(data)
df.to_excel("products.xlsx" , index=False)

wb = load_workbook('products.xlsx')
ws = wb.active

ws.column_dimensions['A'].width = 42 # label
ws.column_dimensions['B'].width = 9 # price
ws.column_dimensions['C'].width = 10 #rating
ws.column_dimensions['D'].width = 50 #link
ws.column_dimensions['E'].width = 85 #description

for row in ws.iter_rows(min_col=4, max_col=5):
    for cell in row:
        cell.alignment = Alignment(wrap_text=True)

for row in ws.iter_rows():
    ws.row_dimensions[row[0].row].height = None

wb.save("products.xlsx")

print("Saved!")

