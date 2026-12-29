from google import genai
from google.genai import types
from uuid import uuid4



class GeminiModel:
    def __init__(self, KEY, model = "gemini-2.5-flash", reasoning = None):
        self.client = genai.Client(api_key=KEY)
        self.model = model
        self.reasoning = reasoning



    def test_connection(self, questions):

        response = self.client.models.generate_content (
            model=self.model,
            contents=questions,
            config=types.GenerateContentConfig(
                system_instruction="Answer the question minimally."
            )
        )

        response = response.text

        print(response)
        return response


    def request(self, message, parsed = None):

        response = self.client.models.generate_content (
            model=self.model,
            contents=message["input"],
            config=types.GenerateContentConfig(
                system_instruction=str(message["instructions"]),
                thinking_config=types.ThinkingConfig(thinking_level=self.reasoning)
            )
        )

        if parsed:
            return self.parse_response(response)

        return response


    def parse_response(self, response):

        parsed = {
            "id": response.response_id,
            "status": None,
            "error": None,
            "text": "",
            "refusal": None,
            "function_calls": []
        }

        if not response.candidates:
            if response.prompt_feedback and response.prompt_feedback.block_reason:
                parsed["refusal"] = response.prompt_feedback.block_reason.value
            return parsed

        finish_reason = response.candidates[0].finish_reason
        if finish_reason:
            parsed["status"] = finish_reason.value
            if finish_reason.value != "STOP":
                parsed["error"] = finish_reason.value

        parsed["text"] = response.text or ""

        for call in response.function_calls or []:
            parsed["function_calls"].append({
                "call_id": call.id or str(uuid4()),
                "name": call.name,
                "arguments": call.args or {}
            })

        return parsed



if __name__ == "__main__":

    KEY = "1111"

    test_model = GeminiModel(KEY)

    test_model.test_connection("Can you write me haiku about Ai agents?")



