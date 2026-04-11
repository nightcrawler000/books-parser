#!/usr/bin/env python
# coding: utf-8

# In[1]:


import requests
from bs4 import BeautifulSoup as BS 
import pandas as pd
import time
from openpyxl import load_workbook
from openpyxl.styles import Alignment


def export_file(data , filename="products.xlsx"):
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

    wb.save(filename)

    print("Saved!")

