from fastapi import FastAPI,Request
from service.messageService import MessageService
from kafka import KafkaProducer
import json
import os

app = FastAPI()
messageService = MessageService()
kafka_host = os.getenv('KAFKA_HOST','localhost')
kafka_port = os.getenv('KAFKA_PORT','9092')
kafka_bootstrap_servers = f"{kafka_host}:{kafka_port}"
print("Kafka server is" + kafka_bootstrap_servers)

producer = KafkaProducer(bootstrap_servers =kafka_bootstrap_servers,value_serializer = lambda v:json.dumps(v).encode('utf-8'))


@app.post("/v1/ds/message")
async def handle_message(request:Request):
    data = await request.json()
    message = data.get("message")
    result = messageService.process_message(message)
    producer.send('expense_service',result.dict())
    return result


  