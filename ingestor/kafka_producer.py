from kafka import KafkaProducer

producer = KafkaProducer(bootstrap_servers=['localhost:9093'],
              api_version=(3,9))

try:
    producer.send('test-topic', b'Test de connexion reussi !')
    producer.flush()
    producer.close()
    print("Message envoyé avec succès !")
except Exception as e:
    print(f"Erreur lors de l'envoi : {e}")


