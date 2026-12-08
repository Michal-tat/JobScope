docker compose up -d
docker compose exec spark /opt/spark/bin/spark-submit --conf spark.log.level=WARN --conf spark.jars.ivy=/tmp/.ivy --packages org.postgresql:postgresql:42.7.4 /app/src/transform.py