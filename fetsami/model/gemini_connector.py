from google import genai
from google.genai import types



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

        return response



if __name__ == "__main__":

    KEY = "1111"

    test_model = GeminiModel(KEY)

    test_model.test_connection("Can you write me haiku about Ai agents?")



