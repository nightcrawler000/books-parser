# 📚 Book Scraper & Data Extractor

A Python-based web scraping tool that collects structured book data from [Books to Scrape](https://books.toscrape.com/).  
The project extracts key information across multiple pages and exports it into a formatted Excel file for analysis.

---

## 🚀 Features

- Scrapes multiple pages (pagination support)
- Extracts:
  - Book title
  - Price
  - Rating (converted to numeric format)
  - Product URL
  - Short description (first sentence)
- Filters books by maximum price
- CLI-based configuration
- Exports data to a formatted Excel file
- Automatically adjusts column width and text wrapping


---

# 📷 Example Output

<img width="1795" height="522" alt="parcer_work_expl" src="https://github.com/user-attachments/assets/e6ec8853-5be5-46c8-88eb-de6503c0e126" />


## 🛠 Tech Stack

- Python 3
- requests
- BeautifulSoup4
- pandas
- openpyxl

---

## 📁 Project Structure (recommended)
book-scraper/
│
├── main.py
├── scraper.py
├── parser.py
├── utils.py
├── requirements.txt
├── products.xlsx
└── README.md


## ⚙️ How to Run

⚙️ How to Run (Windows / Linux / Mac)
# 1. Clone repository
Windows / Linux / Mac the same:
git clone https://github.com/your-username/book-scraper.git
cd book-scraper

# 2. Install dependencies
pip install -r requirements.txt

# 3. Run script
Windows (PowerShell / CMD):
python main.py --max_price 50 --pages 3

# OR (sometimes Windows uses this):

py main.py --max_price 50 --pages 3

Linux / Mac:
python3 main.py --max_price 50 --pages 3



## 📌 Notes

This project is intended for educational purposes and demonstrates:

Web scraping techniques
Data extraction and transformation
Basic CLI tooling in Python
Exporting structured data to Excel
