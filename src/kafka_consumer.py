import json, os, time
from kafka import KafkaConsumer
import psycopg2
from dotenv import load_dotenv

load_dotenv()

KAFKA_BOOTSTRAP = os.getenv('KAFKA_BOOTSTRAP','kafka:9092')
TOPIC = os.getenv('KAFKA_TOPIC','yt_trending')
PG_CONN = {
  'host': 'postgres',
  'port': 5432,
  'dbname': os.getenv('POSTGRES_DB','yt_pipeline'),
  'user': os.getenv('POSTGRES_USER','postgres'),
  'password': os.getenv('POSTGRES_PASSWORD','Postgres123'),
}

def consume_and_insert():
    consumer = KafkaConsumer(
        TOPIC,
        bootstrap_servers=[KAFKA_BOOTSTRAP],
        auto_offset_reset='earliest',
        enable_auto_commit=True,
        value_deserializer=lambda v: v.decode('utf-8')
    )
    conn = psycopg2.connect(**PG_CONN)
    cur = conn.cursor()
    for message in consumer:
        payload = message.value
        # attempt to parse if payload is JSON-like string; fallback to raw string
        try:
            data = json.loads(payload.replace(\"'\", '\"'))
        except Exception:
            data = {'payload': payload}
        # simple upsert — adapt fields to your table
        if 'video_id' in data:
            cur.execute("""
                INSERT INTO youtube_videos (video_id, title, view_count, load_date)
                VALUES (%s, %s, %s, CURRENT_DATE)
                ON CONFLICT (video_id) DO UPDATE SET
                  title = EXCLUDED.title,
                  view_count = EXCLUDED.view_count;
            """, (data.get('video_id'), data.get('title'), int(data.get('views') or 0)))
            conn.commit()
        else:
            # store raw payload into a simple log table if you want (optional)
            pass
