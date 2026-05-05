# Datalake vélo Lyon - Hadoop

Ce projet a pour but de mettre en place un datalake avec des données de circulation de Lyon afin d'exploiter ces données.

Source de ces données:

- [L'API de JCDecaux](https://developer.jcdecaux.com/)

## Lancer Hadoop

après avoir cloné ce dépôt, lancer le conteneur:

```
docker compose up
```

Pour créer l'arborescence du datalake dans le nameNode, lancer la commande suivante:

```
bash setup_hdfs.sh
```

Créer le topic Kafka de la manière suivante:

```
docker exec -it kafka /opt/kafka/bin/kafka-topics.sh --create --topic velo_lyon_raw --bootstrap-server localhost:9092
```
