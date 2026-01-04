# ================================================================================
#                         Libraries
# ================================================================================
import os
import pandas as pd
import time
import requests
from datetime import datetime


# ================================================================================
#                         Global Variables
# ================================================================================
dt = str(datetime.now().strftime("%Y_%m_%d-%I_%M_%S_%p"))
HEADERS = {
    "Accept": "application/json",
    "Content-Type": "application/x-www-form-urlencoded",
    "Origin": "https://whiskyauction.com",
    "Referer": "https://whiskyauction.com/wac/auctionBrowser",
    "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) "
                  "AppleWebKit/537.36 (KHTML, like Gecko) "
                  "Chrome/120.0.0.0 Safari/537.36",
}


# ================================================================================
#                         Main Data Scraping Part
# ================================================================================
def get_data():
    print('==================== Getting Auction Data  ====================')
    url = "https://whiskyauction.com/wac/auctionBrowserData"
    start = 0
    length = 100

    while True:
        payload = {
            "start": start,
            "length": length,
            "currentsort": "ai.date_end",
            "currentsortdirection": "DESC",
            "currentview": "card"
        }
        print(f"Fetching items {start} → {start + length}")

        response = requests.post(url, headers=HEADERS, data=payload)
        response.raise_for_status()

        json_data = response.json()
        items = json_data.get("data", [])
        items = [item for item in items if item]

        if not items:
            print("✔ No more data. Scraping completed.")
            break

        for item in items:
            data = {
                "Id": item.get("id"),
                "Lot_number": item.get("lot_number"),
                "Title": item.get("title"),
                "Distillery": item.get("distillery_prose"),
                "Bottler": item.get("bottler_label_prose"),
                "Country": item.get("country_prose"),
                "Whisky_type": item.get("whisky_type_prose"),
                "Alcohol_strength": item.get("alcohol_strength"),
                "Content_ml": item.get("content_quantity"),
                "Distilled": item.get("distilled_date"),
                "Bottled": item.get("bottled_date"),
                "Finish": item.get("finishing_prose"),
                "Current_bid_eur": item.get("result"),
                "Number_of_bids": item.get("number_of_bids"),
                "Auction_end": item.get("date_end"),
                "Image_urls": item.get("images"),
                "Item_url": f"https://whiskyauction.com/item/{item.get('item_id')}"
            }
            df = pd.DataFrame([data])
            df.to_csv(f'Whiskyauction_Data_{dt}.csv', mode='a', header=not os.path.exists(f'Whiskyauction_Data_{dt}.csv'), encoding='utf-8-sig', index=False)
        start += length
        time.sleep(1)
    print("==========  Data scraped successfully :)  ================")


if __name__ == '__main__':
    get_data()