import json
import time
from hdfs import InsecureClient
import os
from datetime import datetime
from kafka import KafkaConsumer

client = InsecureClient('http://localhost:9870', user='root')

def save_to_hdfs(data, filename):
    """Envoie le batch de données vers le Data Lake HDFS"""
    
    now = datetime.now()
    hdfs_path = f"/data-lake/raw/velo_lyon/"
    
    
    os.system(f"docker exec namenode hadoop fs -mkdir -p {hdfs_path}")
    
    
    local_tmp = f"/tmp/{filename}"
    with open(local_tmp, 'w') as f:
        json.dump(data, f)
    
    os.system(f"docker cp {local_tmp} namenode:/tmp/{filename}")
    result = os.system(f"docker exec namenode hadoop fs -put /tmp/{filename} {hdfs_path}/{filename}")
    
    if result == 0:
        print(f" SUCCESS : {filename} envoyé vers {hdfs_path}")
        os.remove(local_tmp)
        os.system(f"docker exec namenode rm /tmp/{filename}") 
    else:
        print(f" ERROR : Échec de l'envoi vers HDFS")

def run_consumer():
    consumer = KafkaConsumer(
        'velib_stations',
        bootstrap_servers=['localhost:9092'],
        auto_offset_reset='earliest',
        value_deserializer=lambda m: json.loads(m.decode('utf-8')),
        group_id='hadoop-ingestor',
        api_version=(2, 5, 0)
    )

    buffer = []
    batch_size = 5
    
    print("Consumer démarré. En attente de données pour /data-lake/...")

    for message in consumer:
        buffer.append(message.value)
        
        if len(buffer) >= 1:
            timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
            filename = f"batch_{timestamp}.json"
            
            save_to_hdfs(buffer, filename)
            buffer = []

if __name__ == "__main__":
    run_consumer()