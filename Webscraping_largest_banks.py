import requests
import pandas as pd
from bs4 import BeautifulSoup
import sqlite3
import numpy as np
from datetime import datetime

url = 'https://en.wikipedia.org/wiki/List_of_largest_banks'

exchange_rate = 'https://cf-courses-data.s3.us.cloud-object-storage.appdomain.cloud/IBMSkillsNetwork-PY0221EN-Coursera/labs/v2/exchange_rate.csv'


csv_path = r"./Largest_banks_data.csv"
table_name = 'Largest_banks'
sql_connection = sqlite3.connect('Banks.db') # Country and GDP_USD_billion
log_file = 'code_log.txt'
table_attributes = ['Name', 'MC_USD_Billion']

# the following attributes should be added properly:
# MC_GBP_Billion, MC_EUR_Billion, MC_INR_Billion


def extract(url, table_attributes):
    html_page = requests.get(url).text
    data = BeautifulSoup(html_page, 'html.parser')
    df = pd.DataFrame(columns=table_attributes)
    tables = data.find_all('tbody')
    rows = tables[0].find_all('tr')
    for row in rows:
        col = row.find_all('td')
        if len(col) != 0:
            bank_name = col[1].text.strip()
            market_cap = col[2].text.strip().replace('\n', '')
            data_dict = {'Name': bank_name,
                        'MC_USD_Billion': market_cap}
            df1 = pd.DataFrame(data_dict, index=[0])
            df = pd.concat([df, df1], ignore_index=True)
    return df



def transform(df, exchange_rate):
    if df is not None and "MC_USD_Billion" in df.columns:
        df["MC_USD_Billion"] = pd.to_numeric(df["MC_USD_Billion"].str.replace(',', ''), errors='coerce')
        currency_rates_df = pd.read_csv(exchange_rate)
        rates = dict(zip(currency_rates_df['Currency'], currency_rates_df['Rate']))
        transform_list = df["MC_USD_Billion"].tolist()  # Lista cu valorile convertite

        MC_GDP = []
        MC_EUR = []
        MC_INR = []

        MC_GDP = [np.round(x * rates['GBP'], 0) if not np.isnan(x) else x for x in transform_list]
        MC_EUR = [np.round(x * rates['EUR'], 0) if not np.isnan(x) else x for x in transform_list]
        MC_INR = [np.round(x * rates['INR'], 0) if not np.isnan(x) else x for x in transform_list]

        df["MC_GBP_Billion"] = MC_GDP
        df["MC_EUR_Billion"] = MC_EUR
        df["MC_INR_Billion"] = MC_INR

    return df


def load_to_csv(df, output_path):
    df.to_csv(output_path)


def load_to_db(df, sql_connection, table_name):
    df.to_sql(table_name, sql_connection, if_exists='replace')

def run_query(query_statement, sql_connection):
    pd.set_option('display.max_rows', None)
    pd.set_option('display.max_columns', None)
    print(query_statement)
    query_output = pd.read_sql_query(query_statement, sql_connection)
    print(query_output)

def log_progress(message):
    timestamp_format = '%Y-%h-%d-%H:%M:%S' # Year-Monthname-Day-Hour-Minute-Second
    now = datetime.now() # get current timestamp
    timestamp = now.strftime(timestamp_format)
    with open("./code_log.txt","a") as f:
        f.write(timestamp + ' : ' + message + '\n')

def main() -> None:
    log_progress('Preliminaries complete. Initiating ETL process')
    df = extract(url, table_attributes)
    log_progress('Data extraction complete. Initiating Transformation process')
    df = transform(df, exchange_rate)
    log_progress('Data transformation complete. Initiating loading process')
    load_to_csv(df, csv_path)
    log_progress('Data saved to CSV file')
    sql_connection = sqlite3.connect('World_Economies.db')
    log_progress('SQL Connection initiated.')
    load_to_db(df, sql_connection, table_name)
    log_progress('Data loaded to Database as table. Running the query')
    #query_more_than_100_billion_usd = f"SELECT * FROM {table_name} LIMIT 10"
    #print("f'SELECT * FROM {table_name}'")
    query_all_from_table = f"SELECT * FROM {table_name}"
    #print("f'SELECT AVG(MC_GBP_Billion) FROM {table_name}'")
    query_avg_market_cap_of_banks = f"SELECT AVG(MC_GBP_Billion) FROM {table_name}"
    #print("f'SELECT * FROM {table_name} LIMIT 5'")
    query_top_5_banks = f"SELECT * FROM {table_name} LIMIT 5"
    #print(df['MC_EUR_Billion'][4])
    run_query(query_all_from_table, sql_connection)
    run_query(query_avg_market_cap_of_banks, sql_connection)
    run_query(query_top_5_banks, sql_connection)
    #run_query(query_more_than_100_billion_usd, sql_connection)
    log_progress('Process Complete.')
    sql_connection.close()


if __name__ == "__main__":
    main()
