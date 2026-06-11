from confluent_kafka import Consumer
import json
from database import insertRecordsIntoCryptoTable, connectionSetup

consumer = Consumer({
    'bootstrap.servers': 'localhost:9092',
    'group.id': 'crypto-price-group',
    'auto.offset.reset': 'earliest'
})

consumer.subscribe(['crypto-price'])

try:
    maxD = {}
    while True:
        msg = consumer.poll(timeout=0.1)
        if msg is None:
            continue
        if msg.error():
            print(f"{msg.error()}")
            continue

        coin = msg.key().decode('utf-8')
        price = json.loads(msg.value().decode('utf-8'))['usd']

        cursor, connection = connectionSetup()
        query, data = insertRecordsIntoCryptoTable(coin, price)
        cursor.execute(query, data)
        connection.commit()
        cursor.close()
        connection.close()

        if coin not in maxD or price > maxD[coin]:
            maxD[coin] = price

        print(f"topic: {msg.topic()} | partition: {msg.partition()} | offset: {msg.offset()} | {coin}: ${price}")

except KeyboardInterrupt:
    print("Stopping consumer...")

finally:
    print("\nMax prices seen:")
    print(maxD)
    consumer.close()