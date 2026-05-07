import requests
import os
import time
import json
from dotenv import load_dotenv
from kafka import KafkaProducer

def get_input():
    load_dotenv()
    api_key = os.environ.get("API_KEY")
    contract_name = os.environ.get("CONTRACT_NAME")

    url = f"https://api.jcdecaux.com/vls/v1/stations?contract={contract_name}&apiKey={api_key}"
    try:
        response = requests.get(url, timeout=10)
        if response.status_code == 200:
            return response.json()
    except Exception as e:
        print(f"Erreur API : {e}")
    return None

def run_producer():
    
    producer = KafkaProducer(
        bootstrap_servers=['localhost:9092'],
        
        value_serializer=lambda v: json.dumps(v).encode('utf-8'),
        api_version=(2, 5, 0)
    )

    print("Démarrage de l'ingestion JCDecaux...")

    while True:
        data = get_input()
        print(data)
        
        if data:
            producer.send('velib_stations', value=data)
            producer.flush()
            print(f"[{time.strftime('%H:%M:%S')}] Données envoyées vers Kafka")
        else:
            print("Échec de la récupération des données")

        time.sleep(60)

if __name__ == "__main__":
    run_producer()

