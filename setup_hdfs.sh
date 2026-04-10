docker exec -it namenode hdfs dfs -mkdir /data-lake
docker exec -it namenode hdfs dfs -mkdir /data-lake/raw
docker exec -it namenode hdfs dfs -mkdir /data-lake/processed
docker exec -it namenode hdfs dfs -mkdir /data-lake/analytics