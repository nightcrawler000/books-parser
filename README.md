# 📚 Book Scraper & Data Extractor

A Python-based web scraping tool that collects structured book data from https://books.toscrape.com/.

The script parses multiple pages, extracts key information, and exports it into a formatted Excel file.

---

## 🚀 Features

* Pagination support (multiple pages scraping)
* Extracts:

  * Title
  * Price
  * Rating (converted to numeric)
  * Product link
  * Short description (first sentence)
* Price filtering via CLI
* Excel export with formatting (column width + wrapping)

---

## 📷 Example Output

<img width="1795" height="522" alt="parser_output" src="https://github.com/user-attachments/assets/e6ec8853-5be5-46c8-88eb-de6503c0e126" />

---

## 🛠 Tech Stack

* Python 3
* requests
* BeautifulSoup4
* pandas
* openpyxl

---

## 📁 Project Structure

- book-scraper/
  - src/
    - main.py
    - parsing.py
    - export.py
  - utils.py
  - requirements.txt
  - README.md
 
    

## ⚙️ CLI Arguments

* `--max_price` → filter books by price
* `--pages` → number of pages to scrape

### Example CLI usage

```bash
python main.py --max_price 50 --pages 2
```

---

## ⚙️ How to Run

### 1. Clone repository

```bash
cd Desktop #(optionally you may select path whatever you want)
git clone https://github.com/nightcrawler000/books-parser.git
cd books-parser
```

---

### 2. Install dependencies

```bash
pip install -r requirements.txt
```

---

### 3. Run script

#### Windows:

```bash
cd src
python main.py --max_price 50 --pages 3
```

or

```bash
cd src
py main.py --max_price 50 --pages 3
```

#### Linux / Mac:

```bash
cd src
python3 main.py --max_price 50 --pages 3
```

---

## 📌 Notes

* Some books may not contain descriptions → `None` is expected
* Website is static → no JavaScript required
* Output file (`products.xlsx`) will be created in the project folder

---

## ⚠️ Disclaimer

This project is for educational purposes only.
