"""IBM Data Engineering final lab: largest banks ETL."""
import io
import re
import sqlite3
from datetime import datetime
from pathlib import Path

import pandas as pd
import requests
from bs4 import BeautifulSoup

BASE = Path(__file__).resolve().parent
URL = 'https://web.archive.org/web/20230908091635/https://en.wikipedia.org/wiki/List_of_largest_banks'
RATE_URL = 'https://cf-courses-data.s3.us.cloud-object-storage.appdomain.cloud/IBMSkillsNetwork-PY0221EN-Coursera/labs/v2/exchange_rate.csv'
CSV_PATH = BASE / 'Largest_banks_data.csv'
DB_PATH = BASE / 'Banks.db'
LOG_PATH = BASE / 'code_log.txt'
TABLE = 'Largest_banks'


def log_progress(message):
    with LOG_PATH.open('a', encoding='utf-8') as file:
        file.write(f'{datetime.now():%Y-%m-%d %H:%M:%S} : {message}\n')


def extract(url=URL):
    response = requests.get(url, timeout=40, headers={'User-Agent': 'Mozilla/5.0 (educational ETL project)'})
    response.raise_for_status()
    soup = BeautifulSoup(response.text, 'html.parser')
    heading = soup.find(lambda tag: tag.name in ('h2', 'h3', 'h4') and 'by market capitalization' in tag.get_text(' ', strip=True).lower())
    if heading is None:
        raise ValueError('Could not find the By market capitalization section')
    table = heading.find_next('table')
    if table is None:
        raise ValueError('Could not find the market capitalization table')
    data = []
    for row in table.select('tr'):
        cells = row.find_all(['td', 'th'], recursive=False)
        if len(cells) < 3 or cells[0].name == 'th':
            continue
        name = cells[1].get_text(' ', strip=True)
        value_text = cells[2].get_text(' ', strip=True)
        match = re.search(r'\d[\d,]*(?:\.\d+)?', value_text)
        if not match or not name:
            continue
        data.append((name, float(match.group().replace(',', ''))))
        if len(data) == 10:
            break
    if len(data) != 10:
        raise ValueError(f'Expected 10 bank records; extracted {len(data)}. Check the source table.')
    return pd.DataFrame(data, columns=['Name', 'MC_USD_Billion'])


def transform(df, rate_source=RATE_URL):
    if rate_source.startswith(('https://', 'http://')):
        response = requests.get(rate_source, timeout=40)
        response.raise_for_status()
        rates_df = pd.read_csv(io.BytesIO(response.content))
    else:
        rates_df = pd.read_csv(rate_source)
    rates_df.columns = rates_df.columns.str.strip()
    rates_df['Currency'] = rates_df['Currency'].astype(str).str.strip()
    rates = rates_df.set_index('Currency')['Rate'].astype(float).to_dict()
    result = df.copy()
    for currency in ('GBP', 'EUR', 'INR'):
        result[f'MC_{currency}_Billion'] = (result['MC_USD_Billion'] * rates[currency]).round(2)
    return result


def load_to_csv(df, path=CSV_PATH):
    df.to_csv(path, index=False)


def load_to_db(df, connection, table_name=TABLE):
    df.to_sql(table_name, connection, if_exists='replace', index=False)


def run_query(query_statement, sql_connection):
    print(f"\nSQL query: {query_statement}")
    result = pd.read_sql_query(query_statement, sql_connection)
    print(result.to_string(index=False))
    log_progress('SQL query executed successfully')
    return result


def run_queries(connection):
    for city, currency in [('London', 'GBP'), ('Berlin', 'EUR'), ('New Delhi', 'INR')]:
        print(f'\n{city} office:')
        run_query(f'SELECT Name, MC_{currency}_Billion FROM {TABLE}', connection)
    print('\nTop 5 banks:')
    run_query(f'SELECT Name, MC_USD_Billion FROM {TABLE} ORDER BY MC_USD_Billion DESC LIMIT 5', connection)


def main():
    log_progress('Preliminaries complete. Initiating ETL process')
    try:
        df = extract()
        log_progress('Data extraction complete. Initiating Transformation process')
        print('\nExtracted banks:\n', df.to_string(index=False))
        df = transform(df)
        log_progress('Data transformation complete. Initiating Loading process')
        print('\nTransformed banks:\n', df.to_string(index=False))
        load_to_csv(df)
        log_progress('Data saved to CSV file')
        with sqlite3.connect(DB_PATH) as connection:
            load_to_db(df, connection)
            log_progress('Data loaded to Database as a table. Executing queries')
            run_queries(connection)
        log_progress('Process Complete')
        print('\nCreated:', CSV_PATH.name, DB_PATH.name, LOG_PATH.name)
    except Exception as exc:
        log_progress(f'ERROR: {type(exc).__name__}: {exc}')
        raise


if __name__ == '__main__':
    main()
