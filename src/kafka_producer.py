import sys, csv, os
from kafka import KafkaProducer
from dotenv import load_dotenv
load_dotenv()

KAFKA_BOOTSTRAP = os.getenv('KAFKA_BOOTSTRAP', 'kafka:9092')
TOPIC = os.getenv('KAFKA_TOPIC', 'yt_trending')

def produce_csv_to_kafka(csv_file):
    producer = KafkaProducer(bootstrap_servers=[KAFKA_BOOTSTRAP],
                             value_serializer=lambda v: (v.encode('utf-8')))
    count = 0
    with open(csv_file, newline='', encoding='utf-8') as f:
        reader = csv.DictReader(f)
        for row in reader:
            payload = str(row)
            producer.send(TOPIC, payload)
            count += 1
    producer.flush()
    print(f"Produced {count} messages to {TOPIC} at {KAFKA_BOOTSTRAP}")
    return count

if __name__ == '__main__':
    if len(sys.argv) < 2:
        print("Usage: python kafka_producer.py clean_YYYY-MM-DD.csv")
    else:
        produce_csv_to_kafka(sys.argv[1])
