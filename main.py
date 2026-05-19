import requests
from datetime import datetime

current_month = datetime.now().month

stock_symbol = input("Stock Symbol: ")
api_key = input("Enter API Key: ")

url = f"https://www.alphavantage.co/query?function=TIME_SERIES_DAILY&symbol={stock_symbol}&apikey=9ZTJBPGXPN38IX38"

result = requests.get(url)
data = result.json()


for month in range(1,current_month) : 
    for day in range(1,30) : 

        if day < 10 : 
            date = f"2026-0{month}-0{day}"
        else: 
            date = f"2026-0{month}-{day}"

        print(f"{data["Time Series (Daily)"][date]["2. high"]}")
        
        try: 
            pass
        except: 
            print("DOES NOT EXIST")