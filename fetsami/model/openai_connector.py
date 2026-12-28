from openai import OpenAI
from collections import deque
import json

import requests



class OpenAIModel:
    def __init__(self, KEY, model = "gpt-6-luna", max_output_tokens = 500, reasoning = None):
        self.client = OpenAI(api_key=KEY)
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


    def request(self, message, parsed = True):

        response = self.client.responses.create (
            model=self.model,
            instructions=str(message["instructions"]),
            tools=message["tools"],
            input=message["input"],
            max_output_tokens = self.output,
            reasoning={"effort": self.reasoning}
        )

        if parsed:
            return self.parse_response(response)
        
        return response


    def parse_response(self, response):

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
    KEY = "0000"

    test_model = OpenAIModel(KEY)

    test_model.test_connection("Can you write me haiku about Ai agents?")














    
