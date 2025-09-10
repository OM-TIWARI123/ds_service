from utils.messageUtil import MessageUtil
from .llmService import LLMService

class MessageService:
    def __init__(self):
        self.messageUtli = MessageUtil()
        self.llmService = LLMService()
        
    def process_message(self,message):
        if self.messageUtli.isBankSms(message):
            return self.llmService.runLLM(message)
        else:
            return None
        
        