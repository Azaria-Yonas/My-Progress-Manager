from openai import OpenAI
from config import OPENAI_KEY
from routes.agent import get_agent
from collections import deque
import json

import requests



class OpenAIModel:
    def __init__(self, model = "gpt-6-luna", max_output_tokens = 500, reasoning = None):
        self.client = OpenAI(api_key=OPENAI_KEY)
        self.model = model
        self.reasoning = reasoning
        self.output = max_output_tokens


    def test_connection(self, questions):


        response = self.client.responses.create (
            model=self.model,
            input= questions,
            instructions="Answer the question minimally.",
            tools=[]
        )

        response = response.output_text

        print(response)
        return response


    def ask(self, message):

        response = self.client.responses.create (
            model=self.model,
            instructions=str(message["instructions"]),
            tools=message["tools"],
            input=message["input"],
            max_output_tokens = self.output

        )

        return response


    def parsed_response(self, response):

        parsed = {
            "id": response.id, 
            "status": response.status,
            "error" : None,
            "text":response.output_text,
            "refusal": None,
            "function_calls": []
        } 

        if response.error is not None:
            parsed["error"] = response.error.message
        elif response.incomplete_details is not None:
            parsed["error"] = response.incomplete_details.reason


        for item in response.output:
            if item.type == "message":
                for content in item.content:
                    if content.type == "refusal":
                        parsed["refusal"] = content.refusal 


            elif item.type == "function_call" and item.status != "incomplete":
                parsed["function_calls"].append({
                    "call_id": item.call_id,
                    "name": item.name,
                    "arguments": json.loads(item.arguments)
                })

        return parsed 
     













if __name__ == "__main__":

    test_model = OpenAIModel()

    test_model.test_connection("Can you write me haiku about Ai agents?")














    
