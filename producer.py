import requests
from confluent_kafka import Producer
import json
import time
import urllib3
urllib3.disable_warnings(urllib3.exceptions.InsecureRequestWarning)

url = 'https://api.coingecko.com/api/v3/simple/price'
params = {
    "ids": "bitcoin,ethereum,solana",
    "vs_currencies": "usd"
}
producer = Producer({'bootstrap.servers': 'localhost:9092'})
def deliver_message(err, msg):
        if err:
            print(f'error : {err}')
        else:
            print(f'message is send to -> topic : {msg.topic()} | partitions : {msg.partition()} | offset : {msg.offset()}')
try:
    while True:
        response_pro = requests.get(url, params=params, verify=False)

        response = response_pro.json()
        print(response)
        coins = list(response.keys())
        data = list(response.values())
        print(coins)
        print(data)
        for i in range(0, len(coins)):
            producer.produce(
                topic= 'crypto-price',
                key= coins[i],
                value= json.dumps(response[coins[i]]),
                callback= deliver_message
            )
        time.sleep(10)

except KeyboardInterrupt:
    print("program exist")

finally:
    producer.flush()
    print("Success")

