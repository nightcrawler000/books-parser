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
import sys

from export import export_file
from parcing import parcing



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


sys.path.append('/home/ryaza/Desktop/parcer_pr')



parser = argparse.ArgumentParser(description="Parser of books")


parser.add_argument("--max_price" , type=float , default=50, 
                    help="Max price")

parser.add_argument("--pages" , type=int , default=3 , 
                    help='Amount of pages to inspect')


if "ipykernel" in sys.modules:
    args = parser.parse_args(args=[])
else:
    args = parser.parse_args()

max_price = args.max_price
pages = args.pages

data = parcing(pages , max_price , headers)
export_file(data)

