from fastapi import FastAPI,Request
from service.messageService import MessageService
app = FastAPI()
messageService = MessageService()


@app.post("v1/ds/message/")
async def handle_message(request:Request):
    data = await request.json()
    message = data.get("message")
    result = messageService.proccess_message(message)
    return result


  