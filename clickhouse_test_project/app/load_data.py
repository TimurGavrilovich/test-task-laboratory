import requests
import time
from datetime import datetime
import clickhouse_connect

URL = "http://api.open-notify.org/astros.json"
MAX_RETRIES = 5
BASE_DELAY = 1

def fetch_data():
    for attempt in range(1, MAX_RETRIES + 1):
        try:
            response = requests.get(URL, timeout=5)

            if response.status_code == 200:
                return response.json()

            elif response.status_code == 429:
                delay = BASE_DELAY * (2 ** attempt)
                time.sleep(delay)

            else:
                raise Exception(f"Unexpected status: {response.status_code}")

        except requests.RequestException:
            delay = BASE_DELAY * (2 ** attempt)
            time.sleep(delay)

    raise Exception("Failed after retries")

def insert_raw(data):
    client = clickhouse_connect.get_client(host='localhost', port=8123)

    client.insert(
        table='raw_table',
        data=[(datetime.utcnow(), str(data))],
        column_names=['inserted_at', 'raw_json']
    )

if __name__ == "__main__":
    data = fetch_data()
    insert_raw(data)
