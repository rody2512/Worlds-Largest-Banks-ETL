# World’s Largest Banks – ETL Project

## 📌 Project Overview

This project implements an ETL (Extract, Transform, Load) pipeline using Python to collect data about the world's 10 largest banks by market capitalization.

The pipeline extracts bank data from a Wikipedia table, transforms market capitalization values from USD into GBP, EUR, and INR using exchange rate data, and loads the processed data into CSV and SQLite database files.

This project was completed as part of the **IBM Data Engineering Foundations with SQL and Python** course on Coursera.

## 🎯 Project Objectives

- Extract data about the top 10 largest banks by market capitalization.
- Transform market capitalization values into multiple currencies.
- Store the processed data in CSV and SQLite database.
- Execute SQL queries to retrieve and analyze the transformed data.
- Implement logging to track the ETL pipeline execution.

## 🛠️ Technologies & Tools

- **Python** – ETL pipeline implementation.
- **Pandas** – Data manipulation and transformation.
- **BeautifulSoup** – Web scraping and HTML parsing.
- **Requests** – Retrieving data from web sources.
- **SQLite** – Database storage and SQL queries.
- **SQL** – Querying and analyzing the loaded data.

## 🔄 ETL Process

### 1. Extract
- Retrieve the source webpage containing the list of largest banks.
- Parse the HTML content using BeautifulSoup.
- Extract the names and market capitalization values of the top 10 banks.
- Store the extracted data in a Pandas DataFrame.

### 2. Transform
- Retrieve currency exchange rates from a CSV source.
- Convert market capitalization values from USD into:
  - GBP (British Pound)
  - EUR (Euro)
  - INR (Indian Rupee)
- Round converted values to two decimal places.

### 3. Load
- Export the transformed data into a CSV file.
- Load the data into a SQLite database.
- Create a database table named `Largest_banks`.

## 📊 SQL Queries & Analysis

The project executes SQL queries to:

- Retrieve bank names and market capitalization in GBP for London.
- Retrieve bank names and market capitalization in EUR for Berlin.
- Retrieve bank names and market capitalization in INR for New Delhi.
- Identify the top 5 banks by market capitalization in USD.

## 📂 Project Structure

```text
Worlds-Largest-Banks-ETL/
│
├── banks_project.py
├── Largest_banks_data.csv
├── Banks.db
├── code_log.txt
└── README.md
```

## ⚙️ How to Run the Project

1. Clone the repository:

```bash
git clone https://github.com/rody2512/Worlds-Largest-Banks-ETL.git
```

2. Navigate to the project directory:

```bash
cd Worlds-Largest-Banks-ETL
```

3. Install the required libraries:

```bash
pip install pandas requests beautifulsoup4
```

4. Run the Python script:

```bash
python banks_project.py
```

## 📁 Output Files

- **Largest_banks_data.csv:** Contains the transformed bank data.
- **Banks.db:** SQLite database containing the `Largest_banks` table.
- **code_log.txt:** Records the progress and execution status of the ETL pipeline.

## 📚 Key Learnings

Through this project, I gained practical experience in:

- Building an ETL pipeline using Python.
- Extracting data from web sources.
- Web scraping with BeautifulSoup.
- Data transformation using Pandas.
- Working with CSV files and SQLite databases.
- Executing SQL queries for data analysis.
- Implementing logging and basic error handling.

---

**Project Type:** Data Engineering | Python ETL

**Course:** IBM Data Engineering Foundations with SQL and Python

**Repository:** [World’s Largest Banks – ETL Project](https://github.com/rody2512/Worlds-Largest-Banks-ETL)
