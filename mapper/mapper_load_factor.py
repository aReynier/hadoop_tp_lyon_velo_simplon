import requests
import os
from dotenv import load_dotenv

load_dotenv()


api_key = os.environ.get("API_KEY")
contract_name = os.environ.get("CONTRACT_NAME")

def get_bike_data():
    url = f"https://api.jcdecaux.com/vls/v1/stations?contract={contract_name}&apiKey={api_key}"
    response = requests.get(url)

    if response.status_code == 200:
        data = response.json()
        return data
    else:
        return None

bike_data = get_bike_data()
print(bike_data)